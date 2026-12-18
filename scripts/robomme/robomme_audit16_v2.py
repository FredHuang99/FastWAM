"""Audit v2 (12-19, Opus) of H-21 / H-22 on RoboMME's official training HDF5. The readings are registered in
scripts/robomme/AUDIT16_V2_REGISTERED.md (FableAnswer v34 sections 1.11 and 2.3; the user's 12-19 decisions 1-4) in the
same commit as this file, before it ran. This script implements them and nothing else. CPU only, read-only. The first
version (robomme_audit16.py -> AUDIT16.json) is kept as it is; both versions are reported side by side.
Runs inside RoboMME's own image (h5py + numpy + PIL), with robomme_audit16.py and robomme_events_v4.py next to it.
  uv run --no-sync python /tools2/robomme_audit16_v2.py --data /data --out /out --part precheck|body|b3
    precheck  B3 only, episodes 0-4 of the five B3 tasks (the 25 episodes of the v1 strips): each window must equal the
              registered expectation (box tasks rows 0-31; PickHighlight from row 10 to a row in 90-110); writes
              AUDIT16_V2_PRECHECK.json; exit 3 if any differs (the caller stops)
    body      all 16 tasks, no images: A1, A3, the B readings under the three candidate event rules (v4.1 adj60 /
              cum60 / cum40), the registered choice among them -> AUDIT16_V2.json
    b3        the five B3 tasks, all episodes: windows, the six anchors' coverage, the registered anchor choice
              -> AUDIT16_V2_B3.json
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
a1 = _module("robomme_audit16", "robomme_audit16.py")          # v1's loader, goal parsing and A1 helpers, unchanged

TASKS = a1.TASKS
COUNTING4 = a1.COUNTING4
B3_TASKS = a1.B3_TASKS
BOX_TASKS = ["VideoUnmask", "ButtonUnmask", "VideoUnmaskSwap", "ButtonUnmaskSwap"]
ANCHORS = a1.ANCHORS
CANDS = v4.V41_CANDIDATES                                       # adj60 (status quo: v4 + 3a + 3b), cum60, cum40
STATUS_QUO = "adj60"
THR = 40                       # excess pixels (256 x 256 frames; scaled by area if the frames differ)
MIN_RUN = 5                    # a window = the first run of >= MIN_RUN rows whose excess >= THR
BOX_BASE = (36, 44)            # box tasks: baseline = median score of rows 36..43 (the box is back from row 32)
PH_BASE = (0, 3)               # PickHighlight: baseline = median score of rows 0..2 (as v1)
WIDTH_HOOK = 0.03              # MoveCube: width just before the demonstration's first release < 3 cm -> hook
PATH_TOL = 0.03                # PatternLock: every executed row within 3 cm (xy) of the record's polyline
ROUTE_RE = re.compile(r"move to the nearest (left|right) target by circling around the stick (counterclockwise|clockwise)")
CAP = 64                       # the record size on RoboMME (the user's 12-19 decision 2)


# ---------------------------------------------------------------- readings (the five fixed, the rest as v1)
def first_run(exc, thr, min_run):
    start, n = None, 0
    for i, v in enumerate(exc >= thr):
        if v:
            start = i if start is None else start
            n += 1
        else:
            if start is not None and n >= min_run:
                return (start, i - 1)
            start, n = None, 0
    if start is not None and n >= min_run:
        return (start, len(exc) - 1)
    return None


def b3_window(task, score, frame_px):
    sc = np.asarray(score, dtype=np.float64)
    thr = THR * frame_px / (256 * 256)
    lo, hi = BOX_BASE if task in BOX_TASKS else PH_BASE
    if len(sc) < hi:
        return None, None, thr
    base = float(np.median(sc[lo:hi]))
    exc = sc - base
    return first_run(exc, thr, MIN_RUN), exc, thr


def width_before(width, frame):
    return float(width[max(0, int(frame) - 1)])


def movecube(ev, width):
    sh = [e for e in ev if e["phase"] == "shown"]
    gs = v4.grasps(sh)
    if not gs:
        return "push", None
    rel = [e for e in v4.releases(sh) if e["frame"] > gs[0]["frame"]]
    w = width_before(width, rel[0]["frame"]) if rel else float(gs[0].get("width", width[gs[0]["frame"]]))
    return ("hook" if w < WIDTH_HOOK else "pick"), w


def path_cut(seg, length):
    """the prefix of the polyline seg whose path length is <= length"""
    if len(seg) < 2:
        return seg
    path = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(seg, axis=0), axis=1))]
    k = int(np.searchsorted(path, length, side="right"))
    return seg[:max(2, k)]


def last5_dir(seg):
    if len(seg) < 2:
        return None
    path = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(seg, axis=0), axis=1))]
    start = int(np.searchsorted(path, max(0.0, path[-1] - 0.05)))
    d = seg[-1] - seg[start]
    ax = 0 if abs(d[0]) >= abs(d[1]) else 1
    return (ax, int(np.sign(d[ax])))


def insertpeg(ev, xyz, shown):
    sg, dg = v4.grasps(ev, "shown"), v4.grasps(ev, "done")
    if not sg or not dg:
        return None, None, None, None
    dist = float(np.linalg.norm(np.asarray(sg[0]["xyz"][:2]) - np.asarray(dg[0]["xyz"][:2])))
    dseg = xyz[dg[0]["frame"]:]
    length = float(np.sum(np.linalg.norm(np.diff(dseg, axis=0), axis=1))) if len(dseg) > 1 else 0.0
    last_shown = int(np.where(shown)[0][-1]) if shown.any() else sg[0]["frame"]
    sseg = path_cut(xyz[sg[0]["frame"]:last_shown + 1], length)
    return dist, last5_dir(sseg), last5_dir(dseg), length


def seg_dist(p, a, b):
    ab = b - a
    t = 0.0 if float(ab @ ab) < 1e-12 else float(np.clip((p - a) @ ab / (ab @ ab), 0.0, 1.0))
    return float(np.linalg.norm(p - (a + t * ab)))


def patternlock(ev, xyz, shown):
    done_rows = np.where(~shown)[0]
    if not len(done_rows):
        return {"ok": False, "why": "no executed row"}
    hs = [e for e in ev if e["family"] == "horizontal" and e["phase"] == "shown"]
    hd = [e for e in ev if e["family"] == "horizontal" and e["phase"] == "done"]
    if not hs and not hd:
        return {"ok": False, "no_events": True, "max_dev": None}
    pts = [xyz[done_rows[0], :2]] + [np.asarray(e["xyz"][:2]) for e in sorted(hs, key=lambda e: e["frame"])]
    end = [e for e in ev if e["kind"] == "demo_end"]
    if end:
        pts.append(np.asarray(end[0]["xyz"][:2]))
    pts = np.asarray(pts, dtype=np.float64)
    if len(pts) == 1:
        pts = np.vstack([pts, pts])
    dev = 0.0
    for r in done_rows:
        p = xyz[r, :2]
        dev = max(dev, min(seg_dist(p, pts[i], pts[i + 1]) for i in range(len(pts) - 1)))
    return {"ok": bool(dev <= PATH_TOL), "no_events": False, "max_dev": round(dev, 4), "shown_turns": len(hs)}


def runs_of(subgoals, rows):
    out, cur = [], None
    for r in rows:
        m = ROUTE_RE.search(subgoals[r].lower()) if subgoals[r] else None
        key = (m.group(1), m.group(2)) if m else None
        if key is None:
            cur = None
            continue
        if cur is not None and cur["truth"] == key and cur["rows"][1] == r - 1 and cur["text"] == subgoals[r]:
            cur["rows"][1] = r
        else:
            cur = {"truth": key, "rows": [r, r], "text": subgoals[r]}
            out.append(cur)
    return out


def routestick(ev, xyz, shown, subgoals, flip=False):
    """Per demonstration segment (the rows of one 'move to the nearest <side> target by circling around the stick
    <dir>' subgoal; the text gives the segment boundaries and the truth only, never the reading). The record's
    positions are its events' xyz at their frames, plus the start (the first executed row's position, which the policy
    knows when it starts; the execution replays the demonstration from the same start) at the first demonstration row;
    the path in between is read by linear interpolation in time. Segment k: start = the read position at its first row
    (the previous segment's end), end = the read position at its last row (the 'demo_end' event for the last segment).
    direction = RoboMME's own checker (RouteStick.direction_fail) applied to the record: the mean cross product
    chord x (event - start) over the record's events inside the segment, > 0 = 'clockwise' (the path bulges to the left
    of the chord); no event inside -> unreadable. side = RoboMME's _stick_side: 'left' if the end's y exceeds the
    start's. All segments right -> readable. flip = the opposite direction words (reported only; see the registration)."""
    sh_rows = np.where(shown)[0]
    dn_rows = np.where(~shown)[0]
    if not len(sh_rows) or not len(dn_rows):
        return {"ok": False, "why": "a phase is missing"}
    ss, ds = runs_of(subgoals, sh_rows), runs_of(subgoals, dn_rows)
    truths = [s["truth"] for s in ds]
    hs = [e for e in ev if e["family"] == "horizontal" and e["phase"] == "shown"]
    hd = [e for e in ev if e["family"] == "horizontal" and e["phase"] == "done"]
    if not hs and not hd:
        return {"ok": False, "no_events": True, "segments": len(ds)}
    if not ss or [s["truth"] for s in ss] != truths:
        return {"ok": False, "why": "demonstration and execution segments differ", "segments": len(ds),
                "shown_segments": len(ss)}
    known = [(int(sh_rows[0]), xyz[dn_rows[0], :2])]
    known += [(int(e["frame"]), np.asarray(e["xyz"][:2], dtype=np.float64)) for e in ev
              if e["phase"] == "shown" and e.get("xyz") is not None and int(e["frame"]) > int(sh_rows[0])]
    known.sort(key=lambda x: x[0])
    fr = np.array([k[0] for k in known], dtype=np.float64)
    px = np.array([k[1][0] for k in known])
    py = np.array([k[1][1] for k in known])

    def at(f):
        return np.array([np.interp(f, fr, px), np.interp(f, fr, py)])
    right = 0
    for s in ss:
        lo, hi = s["rows"]
        a, b = at(lo), at(hi)
        chord = b - a
        inside = [np.asarray(e["xyz"][:2]) for e in ev
                  if e["phase"] == "shown" and e["family"] == "horizontal" and lo <= e["frame"] <= hi]
        cross = [float(chord[0] * (p[1] - a[1]) - chord[1] * (p[0] - a[0])) for p in inside]
        m = float(np.mean(cross)) if cross else 0.0
        d_read = None if m == 0.0 else (("clockwise" if m > 0 else "counterclockwise") if not flip
                                        else ("counterclockwise" if m > 0 else "clockwise"))
        s_read = None if b[1] == a[1] else ("left" if b[1] > a[1] else "right")
        if d_read == s["truth"][1] and s_read == s["truth"][0]:
            right += 1
    return {"ok": right == len(ss), "no_events": False, "segments": len(ss), "segments_right": right}


def reading(task, E, ev):
    """the B reading of one episode under one event list (v2: five fixed readings, the rest as v1)"""
    n = len(E["width"])
    N = a1.goal_N(task, E["goal"])
    if task == "PickXtimes":
        return {"route": "B1", "truth": N, "read": len(v4.grasps(ev, "done"))}
    if task == "SwingXtimes":
        gs = v4.grasps(ev, "done")
        R = None
        if gs:
            rel = [e for e in v4.releases(ev, "done") if e["frame"] > gs[0]["frame"]]
            end = rel[0]["frame"] if rel else n
            R = sum(1 for e in ev if e["kind"] == "reverse" and e["phase"] == "done" and gs[0]["frame"] < e["frame"] < end)
        return {"route": "B1", "truth": N, "read": (int(np.floor((R + 1) / 2 + 0.5)) if R is not None else None)}
    if task == "BinFill":
        return {"route": "B1", "truth": N, "read": len(v4.releases(ev, "done"))}
    if task == "VideoRepick":
        sg, dg = v4.grasps(ev, "shown"), v4.grasps(ev, "done")
        dist = float(np.linalg.norm(np.asarray(sg[0]["xyz"][:2]) - np.asarray(dg[0]["xyz"][:2]))) if sg and dg else None
        return {"route": "B2", "ok": dist is not None and dist <= 0.03, "distance": dist}
    if task in ("VideoPlaceOrder", "VideoPlaceButton"):
        cands = v4.releases(ev, "shown")
        drel = v4.releases(ev, "done")
        truth = drel[0]["xyz"] if drel else None
        if task == "VideoPlaceOrder":
            k = a1.goal_ordinal(E["goal"])
            kidx = (k - 1) if k else None
        else:
            presses = v4.button_presses_closed(ev, "shown")                    # v2 fix 4
            kidx = None
            if presses:
                pf = presses[0]["frame"]
                before = [i for i, c in enumerate(cands) if c["frame"] < pf]
                after = [i for i, c in enumerate(cands) if c["frame"] > pf]
                kidx = (before[-1] if before else None) if a1.goal_before(E["goal"]) else (after[0] if after else None)
        ok, dk = a1.nearest_is(cands, truth, kidx)
        return {"route": "B2", "ok": bool(ok), "distance_k": dk, "candidates": len(cands), "k_index": kidx}
    if task == "MoveCube":
        read, w = movecube(ev, E["width"])                                  # v2 fix 3
        return {"route": "B2", "ok": read == a1.manner_truth(E["subgoal"], E["shown"]), "read": read,
                "truth": a1.manner_truth(E["subgoal"], E["shown"]), "width": None if w is None else round(w, 4)}
    if task == "InsertPeg":
        dist, ds, dd, length = insertpeg(ev, E["xyz"], E["shown"])          # v2 fix 5
        pos = dist is not None and dist <= 0.03
        dirok = ds is not None and ds == dd
        return {"route": "B2", "ok": bool(pos and dirok), "position_ok": bool(pos), "direction_ok": bool(dirok),
                "distance": dist}
    if task == "PatternLock":
        return {"route": "B2", **patternlock(ev, E["xyz"], E["shown"])}  # v2 fix 2
    if task == "RouteStick":
        r = routestick(ev, E["xyz"], E["shown"], E["subgoal"])
        r["ok_flipped"] = routestick(ev, E["xyz"], E["shown"], E["subgoal"], flip=True)["ok"]
        return {"route": "B2", **r}
    return None


def load_episode_npz(convert: Path, rec: dict) -> dict:
    """12-19 fast path (the h5 reading took 1-5 h per task in the first version): the same rows from the H100's
    --keep-video conversion of the same HDF5 (robomme_convert.py: every timestep kept, in order; eef_state /
    gripper_state / joint_action as written; the subgoal texts as runs in the episode json). The body run with
    --source npz checks itself against the first version: every episode's v4 event count must equal AUDIT16.json's."""
    z = np.load(convert / rec["file"])
    meta = json.loads((convert / rec["file"]).with_suffix(".json").read_text())
    n = int(z["eef_state"].shape[0])
    ja = np.asarray(z["joint_action"], np.float64)
    sub = [""] * n
    for a_, b_, t_ in meta.get("simple_subgoal_runs") or meta.get("grounded_subgoal_runs") or []:
        for i in range(int(a_), int(b_) + 1):
            if 0 <= i < n:
                sub[i] = t_
    return {"shown": np.asarray(z["is_video_demo"], bool), "xyz": np.asarray(z["eef_state"], np.float64)[:, :3],
            "width": np.asarray(z["gripper_state"], np.float64)[:, :2].sum(axis=1), "cmd": ja[:, 7],
            "valid": np.isfinite(ja).all(axis=1), "subgoal": sub, "goal": meta.get("goal", ""),
            "difficulty": meta.get("difficulty") or "unknown", "seed": meta.get("seed"), "score": np.zeros(0), "frames": []}


def ok_of(b):
    return bool(b["ok"]) if "ok" in b else (b.get("read") is not None and b.get("read") == b.get("truth"))


def deletion_counts(ev):
    """the record's size after the registered deletion order: none, top, + executed turns, + executed bottoms"""
    n0 = len(ev)
    top = sum(1 for e in ev if e["kind"] == "top")
    dturn = sum(1 for e in ev if e["phase"] == "done" and e["family"] == "horizontal")
    dbot = sum(1 for e in ev if e["phase"] == "done" and e["kind"] == "bottom")
    return [n0, n0 - top, n0 - top - dturn, n0 - top - dturn - dbot]


# ---------------------------------------------------------------- per task
def episodes_of(task, data, convert):
    """(name, loader) per episode, in episode order: the HDF5 (as the first version) or the conversion (--source npz)"""
    if convert:
        root = Path(convert) / task
        recs = [r for r in json.loads((root / "RECORDS.json").read_text()) if r["task"] == task]
        recs.sort(key=lambda r: int(r["episode_id"].split("_")[-1]))
        for r in recs:
            yield "episode_" + str(int(r["episode_id"].split("_")[-1])), (lambda r=r: load_episode_npz(root, r))
        return
    with h5py.File(Path(data) / f"record_dataset_{task}.h5", "r") as f:
        names = sorted((k for k in f.keys() if k.startswith("episode_")), key=lambda k: int(k.split("_")[1]))
        for name in names:
            yield name, (lambda name=name: a1.load_episode(f[name], False, False))


def run_body(args):
    task, data, episodes, convert, v1 = args
    t0 = time.time()
    if not convert and not (Path(data) / f"record_dataset_{task}.h5").exists():
        return task, {"error": f"missing record_dataset_{task}.h5"}
    if convert and not (Path(convert) / task / "RECORDS.json").exists():
        return task, {"error": f"missing {task}/RECORDS.json under {convert}"}
    rows, a1s = [], {"pairs": 0, "width_events": 0, "command_events": 0}
    boundary_grip = 0
    v1_counts = {r["episode"]: r["events"] for r in (v1 or {}).get("tasks", {}).get(task, {}).get("rows", [])}
    same_as_v1, compared = 0, 0
    if True:
        for idx, (name, load) in enumerate(episodes_of(task, data, convert)):
            if episodes is not None and idx not in episodes:
                continue
            E = load()
            n = len(E["width"])
            if v1_counts:                                   # the source check: v4 events per episode as the first version
                compared += 1
                same_as_v1 += int(len(v4.detect_v4(E["width"], E["xyz"], E["shown"], v4.V4)) == v1_counts.get(name, -1))
            if n == 0:
                continue
            row = {"ep": name, "difficulty": E["difficulty"], "rows": n, "shown_rows": int(E["shown"].sum())}
            for c, rule in CANDS.items():
                ev = v4.detect_v4(E["width"], E["xyz"], E["shown"], rule)
                row[c] = {"n": deletion_counts(ev), "B": reading(task, E, ev)}
                if c == STATUS_QUO:
                    if task in COUNTING4:                                    # A1 (gripper events: the same in all three)
                        done_rows = [i for i in range(n) if not E["shown"][i]]
                        wev = [{"frame": e["frame"], "kind": e["kind"]} for e in ev if e["family"] == "gripper" and e["phase"] == "done"]
                        cev = a1.command_events(E["cmd"], E["valid"], done_rows)
                        a1s["pairs"] += a1.pair_rate(wev, cev)
                        a1s["width_events"] += len(wev)
                        a1s["command_events"] += len(cev)
                    if E["shown"].any() and (~E["shown"]).any():           # descriptive: a gripper event at the switch
                        first = int(np.argmax(~E["shown"]))
                        boundary_grip += sum(1 for e in ev if e["family"] == "gripper" and abs(e["frame"] - first) <= 2)
            for c in CANDS:
                if row[c]["B"] is None:
                    del row[c]["B"]
            rows.append(row)
    out = {"episodes": len(rows), "seconds": round(time.time() - t0, 1), "gripper_events_at_the_switch": boundary_grip,
           "source": "npz" if convert else "h5", "v4_counts_as_first_version": [same_as_v1, compared]}
    if task in COUNTING4:
        tot = a1s["width_events"] + a1s["command_events"]
        out["A1"] = {**a1s, "agreement": round(2 * a1s["pairs"] / tot, 4) if tot else None}
    for c in CANDS:
        counts = np.array([r[c]["n"] for r in rows]) if rows else np.zeros((1, 4))
        out.setdefault("A3", {})[c] = {"max": [int(x) for x in counts.max(axis=0)],
                                        "p99": [round(float(np.percentile(counts[:, j], 99)), 2) for j in range(4)],
                                        "total": int(counts[:, 0].sum())}
        brows = [r for r in rows if "B" in r[c]]
        if brows:
            share = sum(ok_of(r[c]["B"]) for r in brows) / len(brows)
            by = defaultdict(list)
            for r in brows:
                by[r["difficulty"]].append(ok_of(r[c]["B"]))
            b = {"share": round(share, 4), "band": a1.band(share),
                 "by_difficulty": {k: [sum(v), len(v)] for k, v in sorted(by.items())}}
            if task == "RouteStick":
                b["share_flipped"] = round(sum(bool(r[c]["B"].get("ok_flipped")) for r in brows) / len(brows), 4)
            if task in ("PatternLock", "RouteStick"):
                b["no_events"] = sum(bool(r[c]["B"].get("no_events")) for r in brows)
            if task == "MoveCube" and c == STATUS_QUO:
                ws = defaultdict(list)
                for r in brows:
                    if r[c]["B"]["width"] is not None:
                        ws[r[c]["B"]["truth"]].append(r[c]["B"]["width"])
                b["width_at_release"] = {k: {"n": len(v), "min": min(v), "median": float(np.median(v)), "max": max(v)}
                                         for k, v in ws.items()}
                b["confusion"] = dict(Counter(f"{r[c]['B']['truth']}->{r[c]['B']['read']}" for r in brows))
            if task == "InsertPeg":
                b["position_share"] = round(sum(r[c]["B"]["position_ok"] for r in brows) / len(brows), 4)
                b["direction_share"] = round(sum(r[c]["B"]["direction_ok"] for r in brows) / len(brows), 4)
            out.setdefault("B", {})[c] = b
    out["rows"] = rows
    return task, out


def run_b3(args):
    task, data, episodes, strips = args
    path = Path(data) / f"record_dataset_{task}.h5"
    t0 = time.time()
    rows = []
    with h5py.File(path, "r") as f:
        names = sorted((k for k in f.keys() if k.startswith("episode_")), key=lambda k: int(k.split("_")[1]))
        for idx, name in enumerate(names):
            if episodes is not None and idx not in episodes:
                continue
            E = a1.load_episode(f[name], True, task == "PickHighlight")
            if not len(E["score"]):
                continue
            px = int(np.asarray(E["frames"][0]).shape[0] * np.asarray(E["frames"][0]).shape[1])
            win, exc, thr = b3_window(task, E["score"], px)
            ev = v4.detect_v4(E["width"], E["xyz"], E["shown"], CANDS[STATUS_QUO])
            own = [e for e in ev if e["phase"] == "done"]
            anchors = {"first_row": [0], "row16": [16], "row32": [32], "row48": [48],
                       "first_own_event+8": [own[0]["frame"] + 8] if own else [],
                       "latest_event+8_at_each_grasp": []}
            for g in v4.grasps(ev, "done"):
                prior = [e["frame"] for e in ev if e["frame"] < g["frame"]]
                if prior:
                    anchors["latest_event+8_at_each_grasp"].append(max(prior) + 8)
            cover = {a: bool(win is not None and rs and all(win[0] <= r <= win[1] for r in rs)) for a, rs in anchors.items()}
            row = {"ep": name, "difficulty": E["difficulty"], "window": list(win) if win else None,
                   "excess_max": None if exc is None else int(exc.max()), "covered": cover,
                   "excess_at": {str(r): (None if exc is None or r >= len(exc) else int(exc[r])) for r in (0, 16, 32, 48)}}
            if strips and idx < 5:
                try:
                    from PIL import Image
                    picks = [0, 16, 32, 48] + ([win[0], win[1]] if win else [])
                    picks = [p for p in picks if p < len(E["frames"])]
                    img = np.concatenate([np.asarray(E["frames"][p]) for p in picks], axis=1)
                    Path(strips).mkdir(parents=True, exist_ok=True)
                    Image.fromarray(img.astype(np.uint8)).save(Path(strips) / f"{task}_ep{idx}_rows{'-'.join(map(str, picks))}.png")
                except Exception as exc_:                                 # noqa: BLE001
                    row["strip_error"] = str(exc_)[:200]
            rows.append(row)
    out = {"episodes": len(rows), "seconds": round(time.time() - t0, 1),
           "episodes_with_window": sum(r["window"] is not None for r in rows),
           "window_start": dict(Counter(r["window"][0] for r in rows if r["window"])),
           "window_end": dict(Counter(r["window"][1] for r in rows if r["window"])),
           "coverage": {a: round(sum(r["covered"][a] for r in rows) / max(1, len(rows)), 4) for a in ANCHORS}}
    if task == "PickHighlight":
        out["window_end_after_110"] = sum(1 for r in rows if r["window"] and r["window"][1] > 110)
    out["rows"] = rows
    return task, out


# ---------------------------------------------------------------- choices (registered)
def choose_rule(body):
    """AUDIT16_V2_REGISTERED.md section C: valid = every episode's record <= 64 after (at most) deleting its top events,
    and BinFill / PickXtimes / SwingXtimes each not below the status quo by more than 5 points; among the valid ones
    with PatternLock and RouteStick both >= 90 %, the fewest events in total; if none, the valid one with the highest
    mean of the two, if that mean beats the status quo's by >= 30 points; else the status quo."""
    def share(t, c):
        return body.get(t, {}).get("B", {}).get(c, {}).get("share")
    info = {}
    for c in CANDS:
        mx = max((body[t]["A3"][c]["max"][1] for t in body if "A3" in body[t]), default=0)
        counting = all((share(t, c) or 0) >= (share(t, STATUS_QUO) or 0) - 0.05 for t in ("BinFill", "PickXtimes", "SwingXtimes"))
        pl, rs = share("PatternLock", c), share("RouteStick", c)
        info[c] = {"valid": bool(mx <= CAP and counting), "max_after_top": int(mx), "counting_ok": bool(counting),
                   "PatternLock": pl, "RouteStick": rs, "mean": None if pl is None or rs is None else round((pl + rs) / 2, 4),
                   "total_events": int(sum(body[t]["A3"][c]["total"] for t in body if "A3" in body[t]))}
    valid = [c for c in CANDS if info[c]["valid"]]
    both = [c for c in valid if (info[c]["PatternLock"] or 0) >= 0.90 and (info[c]["RouteStick"] or 0) >= 0.90]
    if both:
        pick, how = min(both, key=lambda c: (info[c]["total_events"], list(CANDS).index(c))), "both >= 90 %: the fewest events"
    else:
        best = max(valid, key=lambda c: (info[c]["mean"] or 0, -list(CANDS).index(c))) if valid else STATUS_QUO
        if best != STATUS_QUO and (info[best]["mean"] or 0) >= (info[STATUS_QUO]["mean"] or 0) + 0.30:
            pick, how = best, "none >= 90 % on both: the highest mean, >= 30 points above the status quo"
        else:
            pick, how = STATUS_QUO, "no candidate qualifies: no change (v4 + 3a + 3b)"
    return {"rule": pick, "how": how, "candidates": info}


def select_anchor(b3):
    tasks = [t for t in ("VideoUnmask", "ButtonUnmask", "PickHighlight") if t in b3]
    cov = {a: [b3[t]["coverage"][a] for t in tasks] for a in ANCHORS}
    for a in ANCHORS:
        if all(c >= 0.95 for c in cov[a]):
            return {"rule": a, "how": "first rule >= 95 % on all three", "coverage": dict(zip(tasks, cov[a]))}
    a = max(ANCHORS, key=lambda x: (min(cov[x]), -ANCHORS.index(x)))
    return {"rule": a, "how": "no rule >= 95 % on all three: the best worst-case coverage",
            "coverage": dict(zip(tasks, cov[a])), "not_covered": [t for t, c in zip(tasks, cov[a]) if c < 0.95]}


def precheck_ok(task, win):
    if win is None:
        return False
    if task in BOX_TASKS:
        return tuple(win) == (0, 31)
    return win[0] == 10 and 90 <= win[1] <= 110


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--part", required=True, choices=["precheck", "body", "b3"])
    ap.add_argument("--tasks", default="")
    ap.add_argument("--source", default="h5", choices=["h5", "npz"], help="body only: npz = the conversion (fast path)")
    ap.add_argument("--convert", default="", help="--source npz: the conversion root (V/convert_v4)")
    ap.add_argument("--v1", default="", help="AUDIT16.json of the first version (the source check)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = {"what": "RoboMME audit v2 (AUDIT16_V2_REGISTERED.md)", "at": time.strftime("%F %T"), "part": a.part}
    if a.part == "precheck":
        res = {}
        with ProcessPoolExecutor(max_workers=len(B3_TASKS)) as pool:
            for t, s in pool.map(run_b3, [(t, a.data, set(range(5)), str(out / "strips_v2")) for t in B3_TASKS]):
                res[t] = s
        checks = {t: [{"ep": r["ep"], "window": r["window"], "ok": precheck_ok(t, r["window"]),
                       "excess_at": r["excess_at"]} for r in res[t]["rows"]] for t in res}
        bad = [(t, c["ep"], c["window"]) for t in checks for c in checks[t] if not c["ok"]]
        (out / "AUDIT16_V2_PRECHECK.json").write_text(json.dumps({**stamp, "ok": not bad, "differs": bad, "checks": checks}, separators=(",", ":")))
        for t in checks:
            print(f"[audit16v2] precheck {t:17s} " + " ".join(f"{c['ep'].split('_')[1]}:{c['window']}{'' if c['ok'] else '!'}" for c in checks[t]), flush=True)
        print(f"[audit16v2] precheck {'OK' if not bad else 'DIFFERS: ' + str(bad)}", flush=True)
        return 0 if not bad else 3
    if a.part == "body":
        tasks = [t for t in (a.tasks.split(",") if a.tasks else TASKS) if t]
        body = {}
        v1 = json.loads(Path(a.v1).read_text()) if a.v1 else None
        conv = a.convert if a.source == "npz" else ""
        if a.source == "npz" and not (conv and v1):
            raise SystemExit("--source npz needs --convert and --v1 (the source check)")
        with ProcessPoolExecutor(max_workers=len(tasks)) as pool:
            for t, s in pool.map(run_body, [(t, a.data, None, conv, v1) for t in tasks]):
                body[t] = s
                b = s.get("B", {})
                print(f"[audit16v2] {t:17s} eps {s.get('episodes', 0):4d} A1 {s.get('A1', {}).get('agreement')} "
                      + " ".join(f"{c} {b[c]['share']}" for c in b) + "  max/p99 " +
                      " ".join(f"{c} {s['A3'][c]['max'][0]}/{s['A3'][c]['p99'][0]}" for c in s.get("A3", {})) + f" {s.get('error', '')}", flush=True)
        a1all = [body[t]["A1"] for t in COUNTING4 if "A1" in body.get(t, {})]
        tot = sum(x["width_events"] + x["command_events"] for x in a1all)
        choice = choose_rule(body)
        c = choice["rule"]
        checks = {t: body[t].get("v4_counts_as_first_version") for t in body}
        equivalent = all(x and x[0] == x[1] and x[1] > 0 for x in checks.values()) if v1 else None
        bands = {t: body[t].get("B", {}).get(c, {}).get("band") for t in body}
        summary = {**stamp, "source": a.source, "source_check_v4_counts": checks, "source_equivalent": equivalent,
                   "A1_all_counting": {"agreement": round(2 * sum(x["pairs"] for x in a1all) / tot, 4) if tot else None,
                                                "pass": bool(tot and 2 * sum(x["pairs"] for x in a1all) / tot >= 0.99)},
                   "event_rule": choice, "bands": bands,
                   "body_readable_tasks": [t for t in bands if bands[t] == "body-readable"],
                   "A3_max_after_top": {t: body[t]["A3"][c]["max"][1] for t in body if "A3" in body[t]},
                   "tasks": body}
        name = "AUDIT16_V2.json" if a.source == "h5" else "AUDIT16_V2_NPZ.json"
        (out / name).write_text(json.dumps(summary, separators=(",", ":"), default=str))
        if v1:
            print(f"[audit16v2] source {a.source}: v4 event counts equal to the first version in "
                  f"{sum(x[0] for x in checks.values() if x)}/{sum(x[1] for x in checks.values() if x)} episodes -> "
                  f"{'EQUIVALENT' if equivalent else 'NOT EQUIVALENT (this run is not used)'}", flush=True)
        print(f"[audit16v2] A1 {summary['A1_all_counting']}  event rule {c} ({choice['how']})", flush=True)
        print(f"[audit16v2] body-readable ({c}): {summary['body_readable_tasks']} -> {out / name}", flush=True)
        return 0
    b3 = {}
    with ProcessPoolExecutor(max_workers=len(B3_TASKS)) as pool:
        for t, s in pool.map(run_b3, [(t, a.data, None, None) for t in B3_TASKS]):
            b3[t] = s
            print(f"[audit16v2] B3 {t:17s} eps {s['episodes']} windows {s['episodes_with_window']} coverage {json.dumps(s['coverage'])}", flush=True)
    anchor = select_anchor(b3)
    (out / "AUDIT16_V2_B3.json").write_text(json.dumps({**stamp, "anchor": anchor, "tasks": b3}, separators=(",", ":")))
    print(f"[audit16v2] anchor {anchor}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
