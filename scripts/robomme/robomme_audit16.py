"""H-21 (A1, A3) and H-22 (B1-B4) zero-training audit on RoboMME's official training HDF5 (12-17, Opus). The readings
are registered in scripts/robomme/H21_H22_AUDIT_REGISTERED.md (commit 3c48cbc, before any RoboMME data was read); this
script implements them and nothing else. CPU only, read-only. Runs inside RoboMME's own image (h5py + numpy), with
robomme_events_v4.py and robomme_events.py copied next to it.
  uv run --no-sync python /tools/robomme_audit16.py --data /data --out /out [--tasks ...] [--strips 5]
Writes <out>/AUDIT16.json (per task: A1 / A3 / B rows, per difficulty, chance levels, bands; B3 anchor coverage and
the selected rule) and <out>/audit_strips/<Task>_ep<k>.png (B3: five episodes per task, for a human look).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import h5py
import numpy as np

HERE = Path(__file__).resolve().parent


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


v4 = _module("robomme_events_v4", "robomme_events_v4.py")

TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
         "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]
COUNTING4 = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube"]
B3_TASKS = ["VideoUnmask", "ButtonUnmask", "PickHighlight", "VideoUnmaskSwap", "ButtonUnmaskSwap"]
NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
       "once": 1, "twice": 2}
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
       "ninth": 9, "tenth": 10}
ANCHORS = ["first_row", "row16", "row32", "row48", "first_own_event+8", "latest_event+8_at_each_grasp"]


def step_key(k: str):
    parts = k.split("_")
    return int(parts[1]), int(parts[2][3:]) if len(parts) > 2 and parts[2].startswith("dup") else 0


def as_str(raw) -> str:
    if isinstance(raw, np.ndarray):
        raw = raw.reshape(-1)[0] if raw.size else ""
    if isinstance(raw, (bytes, np.bytes_)):
        return raw.decode("utf-8", errors="replace")
    return str(raw)


def flag(group, key) -> bool:
    if group is None or key not in group:
        return False
    v = group[key][()]
    if isinstance(v, (bytes, str, np.bytes_)):
        return False
    return bool(np.reshape(np.asarray(v), -1)[0])


def vec(group, key, n):
    if group is None or key not in group:
        return None
    v = group[key][()]
    if isinstance(v, (bytes, str, np.bytes_)) or (isinstance(v, np.ndarray) and v.dtype.kind in "OSU"):
        return None
    v = np.asarray(v, dtype=np.float64).reshape(-1)
    return v if v.size == n else None


def pixel_score(img: np.ndarray, white: bool) -> int:
    img = np.asarray(img)
    if white:
        return int(np.all(img > 220, axis=-1).sum())
    r, g, b = img[..., 0].astype(np.int16), img[..., 1].astype(np.int16), img[..., 2].astype(np.int16)
    red = (r > 150) & (g < 90) & (b < 90)
    green = (g > 150) & (r < 90) & (b < 90)
    blue = (b > 150) & (r < 90) & (g < 90)
    return int((red | green | blue).sum())


def load_episode(ep, with_images: bool, white: bool):
    keys = sorted((k for k in ep.keys() if k.startswith("timestep_")), key=step_key)
    shown, xyz, width, cmd, valid, subgoal, score, frames = [], [], [], [], [], [], [], []
    for k in keys:
        ts = ep[k]
        obs, act, info = ts.get("obs"), ts.get("action"), ts.get("info")
        e = vec(obs, "eef_state", 6)
        g = vec(obs, "gripper_state", 2)
        if e is None or g is None:
            continue
        shown.append(flag(info, "is_video_demo"))
        xyz.append(e[:3])
        width.append(float(g[:2].sum()))
        ja = vec(act, "joint_action", 8)
        cmd.append(float(ja[7]) if ja is not None else np.nan)
        valid.append(ja is not None)
        sg = ""
        if info is not None:
            for key in ("simple_subgoal", "grounded_subgoal"):
                if key in info:
                    sg = as_str(info[key][()])
                    break
        subgoal.append(sg)
        if with_images and obs is not None and "front_rgb" in obs:
            img = obs["front_rgb"][()]
            score.append(pixel_score(img, white))
            frames.append(img)
    goal, difficulty, seed = "", "", None
    if "setup" in ep:
        s = ep["setup"]
        if "task_goal" in s:
            gl = s["task_goal"][()]
            goal = as_str(gl[0] if isinstance(gl, np.ndarray) and gl.size else gl)
        if "difficulty" in s:
            difficulty = as_str(s["difficulty"][()])
        if "seed" in s:
            try:
                seed = int(np.reshape(np.asarray(s["seed"][()]), -1)[0])
            except Exception:                                               # noqa: BLE001
                seed = None
    return {"shown": np.array(shown, bool), "xyz": np.array(xyz, np.float64), "width": np.array(width, np.float64),
            "cmd": np.array(cmd, np.float64), "valid": np.array(valid, bool), "subgoal": subgoal, "goal": goal,
            "difficulty": difficulty or "unknown", "seed": seed, "score": np.array(score, np.int64), "frames": frames}


# ---------------------------------------------------------------- goal parsing
def count_after(goal: str, pattern: str):
    m = re.search(pattern, goal)
    return NUM.get(m.group(1)) if m else None


def goal_N(task: str, goal: str):
    g = goal.lower()
    if task == "PickXtimes":
        n = count_after(g, r"action (\w+) times")
        return n if n is not None else 1
    if task == "SwingXtimes":
        n = count_after(g, r"motion (\w+) times")
        return n if n is not None else 1
    if task == "VideoRepick":
        if "twice" in g:
            return 2
        n = count_after(g, r"(\w+) times")
        return n if n is not None else 1
    if task == "BinFill":
        return sum(NUM.get(w, 0) for w in re.findall(r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s+\w+\s+cubes?\b", g))
    return None


def goal_ordinal(goal: str):
    m = re.search(r"\b(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)\b\s+target", goal.lower())
    return ORD.get(m.group(1)) if m else None


def goal_before(goal: str) -> bool:
    return "before the button" in goal.lower()


# ---------------------------------------------------------------- readings
def nearest_is(cands, truth_xyz, k_index):
    if not cands or truth_xyz is None or k_index is None or not (0 <= k_index < len(cands)):
        return False, None
    t = np.asarray(truth_xyz[:2])
    d = [float(np.linalg.norm(np.asarray(c["xyz"][:2]) - t)) for c in cands]
    return int(np.argmin(d)) == k_index, d[k_index]


def command_events(cmd, valid, rows):
    """A1: close / open of the gripper command in force (fullft/robomme_events.gripper_in_force's reading)."""
    out, last = [], 1.0
    prev = None
    for i in rows:
        state = last >= 0.5
        if prev is not None and state != prev:
            out.append({"frame": int(i), "kind": "open" if state else "close"})
        prev = state
        if bool(valid[i]) and np.isfinite(cmd[i]):
            last = (float(cmd[i]) + 1.0) / 2.0
    return out


def pair_rate(a, b, tol=3):
    used, pairs = set(), 0
    for e in a:
        best = None
        for j, f in enumerate(b):
            if j in used or f["kind"] != e["kind"]:
                continue
            if abs(f["frame"] - e["frame"]) <= tol and (best is None or abs(f["frame"] - e["frame"]) < abs(b[best]["frame"] - e["frame"])):
                best = j
        if best is not None:
            used.add(best)
            pairs += 1
    return pairs


def manner_from_shown(events):
    sh = [e for e in events if e["phase"] == "shown"]
    if not v4.grasps(sh):
        return "push"
    return "pick" if v4.releases(sh) else "hook"


def manner_truth(subgoals, shown):
    text = " ".join(s.lower() for s, sh in zip(subgoals, shown) if not sh)
    if "peg" in text:
        return "hook"
    if "push" in text:
        return "push"
    return "pick"


def insert_direction(events, xyz, phase):
    gs = v4.grasps(events, phase)
    if not gs:
        return None
    g = gs[0]
    rel = [e for e in v4.releases(events, phase) if e["frame"] > g["frame"]]
    end = rel[0]["frame"] if rel else (len(xyz) - 1)
    seg = xyz[g["frame"]:end + 1]
    if len(seg) < 2:
        return None
    path = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(seg, axis=0), axis=1))]
    start = int(np.searchsorted(path, max(0.0, path[-1] - 0.05)))
    d = seg[-1] - seg[start]
    ax = 0 if abs(d[0]) >= abs(d[1]) else 1
    return (ax, int(np.sign(d[ax])))


def turn_seq(events, phase):
    return [e for e in events if e["family"] == "horizontal" and e["phase"] == phase]


def run_task(args):
    task, data, strips_out, n_strips = args
    path = Path(data) / f"record_dataset_{task}.h5"
    t0 = time.time()
    if not path.exists():
        return task, {"error": f"missing {path}"}
    with_images = task in B3_TASKS
    white = task == "PickHighlight"
    rows, a1 = [], {"pairs": 0, "width_events": 0, "command_events": 0}
    with h5py.File(path, "r") as f:
        names = sorted((k for k in f.keys() if k.startswith("episode_")), key=lambda k: int(k.split("_")[1]))
        for idx, name in enumerate(names):
            E = load_episode(f[name], with_images, white)
            n = len(E["width"])
            if n == 0:
                continue
            ev = v4.detect_v4(E["width"], E["xyz"], E["shown"])
            done_rows = [i for i in range(n) if not E["shown"][i]]
            row = {"episode": name, "difficulty": E["difficulty"], "seed": E["seed"], "goal": E["goal"],
                   "rows": n, "shown_rows": int(E["shown"].sum()), "events": len(ev),
                   "events_by_kind": dict(Counter(f"{e['phase']}:{e['kind']}" for e in ev))}
            # A1 (counting tasks, done phase)
            if task in COUNTING4:
                wev = [{"frame": e["frame"], "kind": e["kind"]} for e in ev if e["family"] == "gripper" and e["phase"] == "done"]
                cev = command_events(E["cmd"], E["valid"], done_rows)
                p = pair_rate(wev, cev)
                a1["pairs"] += p
                a1["width_events"] += len(wev)
                a1["command_events"] += len(cev)
            # B readings
            N = goal_N(task, E["goal"])
            if task == "PickXtimes":
                row["B"] = {"route": "B1", "truth": N, "read": len(v4.grasps(ev, "done"))}
            elif task == "SwingXtimes":
                gs = v4.grasps(ev, "done")
                R = None
                if gs:
                    rel = [e for e in v4.releases(ev, "done") if e["frame"] > gs[0]["frame"]]
                    end = rel[0]["frame"] if rel else n
                    R = sum(1 for e in ev if e["kind"] == "reverse" and e["phase"] == "done" and gs[0]["frame"] < e["frame"] < end)
                row["B"] = {"route": "B1", "truth": N, "read": (int(np.floor((R + 1) / 2 + 0.5)) if R is not None else None), "reverses": R}
            elif task == "BinFill":
                row["B"] = {"route": "B1", "truth": N, "read": len(v4.releases(ev, "done"))}
            elif task == "VideoRepick":
                sg, dg = v4.grasps(ev, "shown"), v4.grasps(ev, "done")
                dist = float(np.linalg.norm(np.asarray(sg[0]["xyz"][:2]) - np.asarray(dg[0]["xyz"][:2]))) if sg and dg else None
                row["B"] = {"route": "B2", "ok": dist is not None and dist <= 0.03, "distance": dist}
                row["B1count"] = {"truth": N, "read": len(dg)}
            elif task in ("VideoPlaceOrder", "VideoPlaceButton"):
                cands = v4.releases(ev, "shown")
                drel = v4.releases(ev, "done")
                truth = drel[0]["xyz"] if drel else None
                if task == "VideoPlaceOrder":
                    k = goal_ordinal(E["goal"])
                    kidx = (k - 1) if k else None
                else:
                    presses = v4.button_presses(ev, "shown")
                    kidx = None
                    if presses:
                        pf = presses[0]["frame"]
                        before = [i for i, c in enumerate(cands) if c["frame"] < pf]
                        after = [i for i, c in enumerate(cands) if c["frame"] > pf]
                        kidx = (before[-1] if before else None) if goal_before(E["goal"]) else (after[0] if after else None)
                ok, dk = nearest_is(cands, truth, kidx)
                row["B"] = {"route": "B2", "ok": bool(ok), "backup_ok": dk is not None and dk <= 0.03, "distance_k": dk,
                            "candidates": len(cands), "k_index": kidx}
            elif task == "MoveCube":
                read, truth = manner_from_shown(ev), manner_truth(E["subgoal"], E["shown"])
                row["B"] = {"route": "B2", "ok": read == truth, "read": read, "truth": truth}
            elif task == "InsertPeg":
                sg, dg = v4.grasps(ev, "shown"), v4.grasps(ev, "done")
                dist = float(np.linalg.norm(np.asarray(sg[0]["xyz"][:2]) - np.asarray(dg[0]["xyz"][:2]))) if sg and dg else None
                ds, dd = insert_direction(ev, E["xyz"], "shown"), insert_direction(ev, E["xyz"], "done")
                row["B"] = {"route": "B2", "ok": dist is not None and dist <= 0.03 and ds is not None and ds == dd,
                            "distance": dist, "dir_shown": ds, "dir_done": dd}
            elif task in ("PatternLock", "RouteStick"):
                a, b = turn_seq(ev, "shown"), turn_seq(ev, "done")
                same = len(a) == len(b) and all(x["kind"] == y["kind"] for x, y in zip(a, b))
                close = same and all(float(np.linalg.norm(np.asarray(x["xyz"][:2]) - np.asarray(y["xyz"][:2]))) <= 0.03
                                     for x, y in zip(a, b))
                row["B"] = {"route": "B2", "ok": bool(close), "same_kinds": bool(same), "shown_turns": len(a), "done_turns": len(b)}
            if with_images and len(E["score"]):
                sc = E["score"]
                base = float(np.median(sc[:3]))
                exc = sc - base
                best, cur, start = (None, 0), 0, None
                for i, v in enumerate(exc >= 40):
                    if v:
                        start = i if start is None else start
                        cur += 1
                        if cur > best[1]:
                            best = ((start, i), cur)
                    else:
                        cur, start = 0, None
                win = best[0]
                own = [e for e in ev if e["phase"] == "done"]
                anchors = {"first_row": [0], "row16": [16], "row32": [32], "row48": [48],
                           "first_own_event+8": [own[0]["frame"] + 8] if own else [],
                           "latest_event+8_at_each_grasp": []}
                for g in v4.grasps(ev, "done"):
                    prior = [e["frame"] for e in ev if e["frame"] < g["frame"]]
                    if prior:
                        anchors["latest_event+8_at_each_grasp"].append(max(prior) + 8)
                cover = {}
                for name_, rows_ in anchors.items():
                    cover[name_] = bool(win is not None and rows_ and all(win[0] <= r <= win[1] for r in rows_))
                row["B3"] = {"window": list(win) if win else None, "excess_max": int(exc.max()), "covered": cover}
                if idx < n_strips and strips_out:
                    try:
                        from PIL import Image
                        picks = [0, 16, 32, 48] + ([win[0], (win[0] + win[1]) // 2] if win else [])
                        picks = [p for p in picks if p < len(E["frames"])]
                        strip = np.concatenate([np.asarray(E["frames"][p]) for p in picks], axis=1)
                        Path(strips_out).mkdir(parents=True, exist_ok=True)
                        Image.fromarray(strip.astype(np.uint8)).save(Path(strips_out) / f"{task}_ep{idx}_rows{'-'.join(map(str, picks))}.png")
                    except Exception as exc_:                                # noqa: BLE001
                        row["strip_error"] = str(exc_)[:200]
            rows.append(row)
    return task, summarize(task, rows, a1, time.time() - t0)


def band(x):
    if x is None:
        return None
    return "body-readable" if x >= 0.90 else ("partly readable" if x >= 0.50 else "not readable")


def summarize(task, rows, a1, seconds):
    out = {"episodes": len(rows), "seconds": round(seconds, 1)}
    counts = np.array([r["events"] for r in rows]) if rows else np.array([0])
    out["A3"] = {"events_p50": float(np.percentile(counts, 50)), "events_p99": float(np.percentile(counts, 99)),
                 "events_max": int(counts.max()), "enough": bool(np.percentile(counts, 99) <= 32)}
    if task in COUNTING4:
        tot = a1["width_events"] + a1["command_events"]
        out["A1"] = {**a1, "agreement": round(2 * a1["pairs"] / tot, 4) if tot else None,
                     "pass": bool(tot and 2 * a1["pairs"] / tot >= 0.99)}
    brows = [r for r in rows if "B" in r]
    if brows:
        def ok(r):
            b = r["B"]
            return bool(b["ok"]) if "ok" in b else (b.get("read") is not None and b.get("read") == b.get("truth"))
        share = sum(ok(r) for r in brows) / len(brows)
        by_diff = defaultdict(list)
        for r in brows:
            by_diff[r["difficulty"]].append(ok(r))
        out["B"] = {"route": brows[0]["B"]["route"], "readable_share": round(share, 4), "band": band(share),
                    "by_difficulty": {k: {"n": len(v), "share": round(sum(v) / len(v), 4)} for k, v in sorted(by_diff.items())}}
        if brows[0]["B"]["route"] == "B1":
            truths = Counter(r["B"]["truth"] for r in brows)
            out["B"]["chance"] = round(truths.most_common(1)[0][1] / len(brows), 4)
            out["B"]["truth_values"] = dict(sorted((str(k), v) for k, v in truths.items()))
        elif task in ("VideoPlaceOrder", "VideoPlaceButton"):
            cs = [1.0 / r["B"]["candidates"] for r in brows if r["B"]["candidates"]]
            out["B"]["chance"] = round(float(np.mean(cs)), 4) if cs else None
            out["B"]["backup_share"] = round(sum(bool(r["B"]["backup_ok"]) for r in brows) / len(brows), 4)
        elif task == "MoveCube":
            truths = Counter(r["B"]["truth"] for r in brows)
            out["B"]["chance"] = round(truths.most_common(1)[0][1] / len(brows), 4)
            out["B"]["confusion"] = dict(Counter(f"{r['B']['truth']}->{r['B']['read']}" for r in brows))
        else:
            out["B"]["chance"] = None
        dists = [r["B"].get("distance") for r in brows if r["B"].get("distance") is not None]
        if dists:
            out["B"]["distance_p50"] = round(float(np.percentile(dists, 50)), 4)
            out["B"]["distance_p95"] = round(float(np.percentile(dists, 95)), 4)
        if task == "VideoRepick":
            c = [r["B1count"]["read"] == r["B1count"]["truth"] for r in brows]
            out["B1_count_VideoRepick"] = {"share": round(sum(c) / len(c), 4)}
    b3 = [r for r in rows if "B3" in r]
    if b3:
        out["B3"] = {"episodes_with_window": sum(r["B3"]["window"] is not None for r in b3),
                     "window_rows_median": [float(np.median([r["B3"]["window"][j] for r in b3 if r["B3"]["window"]])) if any(r["B3"]["window"] for r in b3) else None for j in (0, 1)],
                     "coverage": {a: round(sum(r["B3"]["covered"][a] for r in b3) / len(b3), 4) for a in ANCHORS}}
    out["rows"] = rows
    return out


def select_anchor(result):
    tasks = [t for t in ("VideoUnmask", "ButtonUnmask", "PickHighlight") if "B3" in result.get(t, {})]
    if not tasks:
        return None
    cov = {a: [result[t]["B3"]["coverage"][a] for t in tasks] for a in ANCHORS}
    for a in ANCHORS:
        if all(c >= 0.95 for c in cov[a]):
            return {"rule": a, "how": "first rule >= 95 % on all three", "coverage": dict(zip(tasks, cov[a]))}
    a = max(ANCHORS, key=lambda x: (min(cov[x]), -ANCHORS.index(x)))
    return {"rule": a, "how": "no rule >= 95 % on all three: the best worst-case coverage",
            "coverage": dict(zip(tasks, cov[a])), "not_covered": [t for t, c in zip(tasks, cov[a]) if c < 0.95]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tasks", default=",".join(TASKS))
    ap.add_argument("--strips", type=int, default=5)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tasks = [t for t in a.tasks.split(",") if t]
    result = {}
    with ProcessPoolExecutor(max_workers=len(tasks)) as pool:
        for task, s in pool.map(run_task, [(t, a.data, str(out / "audit_strips"), a.strips) for t in tasks]):
            result[task] = s
            b = s.get("B", {})
            print(f"[audit16] {task:17s} eps {s.get('episodes', 0):4d} A3 p99 {s.get('A3', {}).get('events_p99')} "
                  f"A1 {s.get('A1', {}).get('agreement')}  B {b.get('readable_share')} ({b.get('band')}, chance {b.get('chance')})"
                  f"{'  B3 ' + json.dumps(s['B3']['coverage']) if 'B3' in s else ''} {s.get('error', '')}", flush=True)
    a1 = [result[t]["A1"] for t in COUNTING4 if "A1" in result.get(t, {})]
    tot = sum(x["width_events"] + x["command_events"] for x in a1)
    summary = {"what": "H-21 A1 / A3 and H-22 B1-B4 (registered 3c48cbc)", "at": time.strftime("%F %T"),
               "A1_all_counting": {"agreement": round(2 * sum(x["pairs"] for x in a1) / tot, 4) if tot else None,
                                   "pass": bool(tot and 2 * sum(x["pairs"] for x in a1) / tot >= 0.99)},
               "A3_enough_all": all(result[t].get("A3", {}).get("enough", False) for t in result),
               "B3_anchor": select_anchor(result),
               "bands": {t: result[t].get("B", {}).get("band") for t in result},
               "body_readable_tasks": [t for t in result if result[t].get("B", {}).get("band") == "body-readable"],
               "tasks": result}
    (out / "AUDIT16.json").write_text(json.dumps(summary, indent=1, default=str))
    print(f"[audit16] A1 {summary['A1_all_counting']}  A3 enough {summary['A3_enough_all']}  anchor {summary['B3_anchor']}", flush=True)
    print(f"[audit16] body-readable: {summary['body_readable_tasks']} -> {out / 'AUDIT16.json'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
