"""A2 (12-19, Opus; registered in H21_H22_AUDIT_REGISTERED.md, table A; FableAnswer v34 7.5): does the evaluation
environment hand the policy the same conditioning demonstration as the training data? Runs inside RoboMME's own image on
a GPU (rendering), no policy: for the nine tasks with a demonstration, training episodes 0-9 (the reference: the official
training HDF5's rows, A2_REF.json from robomme_checks_1219.py a2ref), build the environment the way the evaluation does
(BenchmarkEnvBuilder(task, "train", "ee_pose"), make_env_for_episode(k)), reset, and compare the reset's lists with the
reference rows:
  - rows: the reset's list length L (the demonstration + the environment's own first step) against the reference's
    demonstration rows; the row offset that best matches the end-effector paths (mean xyz distance over the overlap,
    offsets -3..+3);
  - events (rule v4.1, adj60, phase "shown"): kinds in the same order, positions <= 1 cm (registered line);
  - the reset's last element against the reference's first executed rows (where the executed segment starts).
12-19 04:5x: an exact reference (a2ref --exact: the rows unrounded) is used when present; at the first difference the
kinds and frames of both sides are printed; "pairs within 2 rows" (A1's pairing) is descriptive, not the line; an
environment error keeps its traceback in A2.json.
Writes A2.json and prints one line per episode and a summary. Pass (registered): every episode's event kinds and order
equal and every event position <= 1 cm; the row offset is reported either way.
  uv run --no-sync python /mwam/scripts/robomme/robomme_a2.py --ref /mwam/scripts/robomme/a2_ref.json --out /out/A2.json
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def _v4():
    for p in (HERE / "robomme_events_v4.py", HERE.parents[1] / "src/fastwam/fullft/robomme_events_v4.py"):
        if p.exists():
            spec = importlib.util.spec_from_file_location("robomme_events_v4", p)
            m = importlib.util.module_from_spec(spec)
            sys.modules["robomme_events_v4"] = m
            spec.loader.exec_module(m)
            return m
    raise SystemExit("robomme_events_v4.py not found")


v4 = _v4()


def nth(x, i, ndim):
    if isinstance(x, (list, tuple)):
        return np.asarray(x[i])
    a = np.asarray(x)
    return a[i] if a.ndim == ndim + 1 else a


def lists(obs):
    x = obs["eef_state_list"]
    n = len(x) if isinstance(x, (list, tuple)) else (np.asarray(x).shape[0] if np.asarray(x).ndim == 2 else 1)
    eef = np.array([np.asarray(nth(obs["eef_state_list"], i, 1), np.float64).reshape(-1)[:3] for i in range(n)])
    grip = np.array([float(np.asarray(nth(obs["gripper_state_list"], i, 1), np.float64).reshape(-1)[:2].sum()) for i in range(n)])
    return eef, grip


def unpack(z):
    """robomme_checks_1219.py a2ref --exact: float64 rows [n, 4] (x y z width), zlib + base64."""
    import base64
    import zlib
    return np.frombuffer(zlib.decompress(base64.b64decode(z)), np.float64).reshape(-1, 4)


def pairs_within(ea, eb, rows):
    """A1's pairing, descriptive: events of the same kind <= `rows` frames apart, each used once, in order; returns
    'paired / eval / ref'."""
    used, n = set(), 0
    for x in ea:
        for j, y in enumerate(eb):
            if j not in used and y["kind"] == x["kind"] and abs(int(y["frame"]) - int(x["frame"])) <= rows:
                used.add(j)
                n += 1
                break
    return f"{n}/{len(ea)}/{len(eb)}"


def best_offset(a, b, span=3):
    """offset o minimising the mean distance between a[i] and b[i + o] over the overlap"""
    best = None
    for o in range(-span, span + 1):
        lo, hi = max(0, -o), min(len(a), len(b) - o)
        if hi - lo < 5:
            continue
        d = float(np.mean(np.linalg.norm(a[lo:hi] - b[lo + o:hi + o], axis=1)))
        if best is None or d < best[1]:
            best = (o, d)
    return best


def compare_events(ea, eb):
    ka = [e["kind"] for e in ea]
    kb = [e["kind"] for e in eb]
    same = ka == kb
    dist = [float(np.linalg.norm(np.asarray(x["xyz"]) - np.asarray(y["xyz"]))) for x, y in zip(ea, eb)] if same else []
    return same, (max(dist) if dist else (0.0 if same else None)), ka, kb


TASKS16 = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
           "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
           "InsertPeg", "PatternLock", "RouteStick"]


def smoke16(out):
    """8-GPU 5090 acceptance item 1 (FableAnswer 2.6, read before the run): every one of the 16 tasks renders --
    3 training episodes each: reset (the demonstration is generated and rendered for the nine tasks with one), the
    front camera's image is not blank (mean > 5, std > 1), then 10 steps holding the current end-effector pose without a
    simulator error. Pass = 48 / 48."""
    from robomme.env_record_wrapper import BenchmarkEnvBuilder
    rows = []
    for task in TASKS16:
        builder = BenchmarkEnvBuilder(env_id=task, dataset="train", action_space="ee_pose", max_steps=20)
        for k in range(3):
            row = {"task": task, "episode": k}
            t0 = time.time()
            try:
                env = builder.make_env_for_episode(k)
                try:
                    obs, info = env.reset()
                    img = np.asarray(nth(obs["front_rgb_list"], -1, 3), np.float64)
                    eef = np.asarray(nth(obs["eef_state_list"], -1, 1), np.float64).reshape(-1)[:6]
                    row.update(list_len=len(obs["front_rgb_list"]) if isinstance(obs["front_rgb_list"], (list, tuple)) else 1,
                               image_mean=round(float(img.mean()), 1), image_std=round(float(img.std()), 1))
                    hold = np.concatenate([eef, [1.0]]).astype(np.float32)
                    status = "ok"
                    for _ in range(10):
                        obs, r, term, trunc, info = env.step(hold)
                        if info is not None and info.get("status") == "error":
                            status = "error: " + str(info.get("error_message", ""))[:200]
                            break
                        if bool(term) or bool(trunc):
                            break
                    row["status"] = status
                finally:
                    env.close()
                row["passed"] = bool(row["status"] == "ok" and row["image_mean"] > 5 and row["image_std"] > 1)
            except Exception as exc:                                     # noqa: BLE001
                row.update(error=f"{type(exc).__name__}: {exc}"[:300], passed=False)
            row["seconds"] = round(time.time() - t0, 1)
            rows.append(row)
            print(f"[smoke16] {task:17s} ep {k}: list {row.get('list_len')} image {row.get('image_mean')}/{row.get('image_std')} "
                  f"{row.get('status', row.get('error'))} ({row['seconds']} s) -> {'PASS' if row['passed'] else 'FAIL'}", flush=True)
    passed = sum(r["passed"] for r in rows)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps({"what": "8x5090 acceptance item 1", "at": time.strftime("%F %T"), "passed": passed,
                                     "episodes": len(rows), "pass": passed == len(rows), "rows": rows}, indent=0))
    print(f"[smoke16] {passed}/{len(rows)} pass -> {out}", flush=True)
    return 0 if passed == len(rows) else 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tasks", default="")
    ap.add_argument("--smoke16", action="store_true", help="acceptance item 1 instead of A2")
    a = ap.parse_args()
    if a.smoke16:
        return smoke16(a.out)
    from robomme.env_record_wrapper import BenchmarkEnvBuilder
    ref = json.loads(Path(a.ref).read_text())["tasks"]
    rule = v4.V41_CANDIDATES["adj60"]
    rows, t0 = [], time.time()
    for task, eps in ref.items():
        if a.tasks and task not in a.tasks.split(","):
            continue
        builder = BenchmarkEnvBuilder(env_id=task, dataset="train", action_space="ee_pose", max_steps=50)
        for e in eps:
            k = int(e["episode"].split("_")[1])
            row = {"task": task, "episode": k, "ref_seed": e["seed"], "ref_difficulty": e["difficulty"]}
            try:
                env = builder.make_env_for_episode(k)
                try:
                    obs, info = env.reset()
                    goal = info.get("task_goal")
                    row["goal_same"] = (goal[0] if isinstance(goal, (list, tuple)) else str(goal)) == e["goal"]
                    xyz, width = lists(obs)
                finally:
                    env.close()
                R = unpack(e["shown_z"]) if "shown_z" in e else np.asarray(e["shown"], np.float64)
                rx, rw = R[:, :3], R[:, 3]
                row.update(eval_rows=int(len(xyz)), ref_shown_rows=int(len(R)))
                o = best_offset(rx, xyz)
                row["row_offset"], row["offset_mean_m"] = (o[0], round(o[1], 5)) if o else (None, None)
                ev_eval = v4.detect_v4(width[:-1], xyz[:-1], np.ones(len(xyz) - 1, bool), rule) if len(xyz) > 1 else []
                ev_ref = v4.detect_v4(rw, rx, np.ones(len(R), bool), rule)
                same, dmax, ka, kb = compare_events(ev_eval, ev_ref)
                row.update(events_same=bool(same), event_max_m=None if dmax is None else round(dmax, 4),
                           events_eval=len(ka), events_ref=len(kb), passed=bool(same and dmax is not None and dmax <= 0.01))
                D5 = unpack(e["done_first5_z"]) if "done_first5_z" in e else np.asarray(e["done_first5"], np.float64)
                if len(D5):
                    dl = [float(np.linalg.norm(xyz[-1] - D5[j, :3])) for j in range(len(D5))]
                    row["last_vs_first_done_m"] = [round(x, 4) for x in dl]
                row["ref_exact"] = "shown_z" in e
                row["pairs_within2"] = pairs_within(ev_eval, ev_ref, 2)      # descriptive (A1's pairing), not the line
                if not same:
                    row["kinds_eval"], row["kinds_ref"] = ka[:40], kb[:40]
                    i = next((j for j in range(min(len(ka), len(kb))) if ka[j] != kb[j]), min(len(ka), len(kb)))
                    row["first_diff"] = {"index": i,
                                         "eval": [(x["kind"], int(x["frame"])) for x in ev_eval[max(0, i - 2):i + 3]],
                                         "ref": [(x["kind"], int(x["frame"])) for x in ev_ref[max(0, i - 2):i + 3]]}
            except Exception as exc:                                     # noqa: BLE001
                import traceback
                row.update(error=f"{type(exc).__name__}: {exc}"[:300], passed=False,
                           traceback=traceback.format_exc()[-1500:])
            rows.append(row)
            print(f"[a2] {task:17s} ep {k}: rows eval {row.get('eval_rows')} ref {row.get('ref_shown_rows')} offset "
                  f"{row.get('row_offset')} ({row.get('offset_mean_m')} m); events {row.get('events_eval')}/{row.get('events_ref')} "
                  f"same {row.get('events_same')} max {row.get('event_max_m')} m; pairs within 2 rows {row.get('pairs_within2')} "
                  f"-> {'PASS' if row.get('passed') else 'FAIL'}"
                  f"{' first diff ' + str(row['first_diff']) if row.get('first_diff') else ''}"
                  f"{' ' + row['error'] if row.get('error') else ''}", flush=True)
    passed = sum(bool(r.get("passed")) for r in rows)
    summary = {"what": "A2 (H21_H22 A; FableAnswer 7.5)", "at": time.strftime("%F %T"), "episodes": len(rows),
               "passed": passed, "pass": passed == len(rows) and len(rows) > 0,
               "row_offsets": sorted({r.get("row_offset") for r in rows if r.get("row_offset") is not None}),
               "seconds": round(time.time() - t0, 1), "rows": rows}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(summary, indent=0))
    print(f"[a2] {passed}/{len(rows)} episodes pass; row offsets {summary['row_offsets']} -> {a.out}", flush=True)
    return 0 if summary["pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
