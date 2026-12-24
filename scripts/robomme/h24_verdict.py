#!/usr/bin/env python3
"""H-24 RoboMME test-set reading (12-24, Opus): H24_ROBOMME16_REGISTERED.md sections 1-3, committed 12-19 before any
test episode ran.  Rows: X (robomme16_x e60000), Y0 (robomme16_y0 e60000), † (robomme16_dagger at the H-33 choice).
All rows from ONE machine (section 1; user 12-24 13:14 / D-1224-1: the A40, or the 8-GPU 5090 if the A40 still has no
cards on 12-26).  Every row: 16 tasks x 50 test episodes x seeds 7 / 42 / 0, paired per (task, episode, seed).

  D(A - B) = mean over all paired outcomes (success 1 / failure 0; an errored episode is a failure) of A - B;
  95 % interval: paired bootstrap over (task, episode) units, resampled within each task, the three seeds of a unit kept
  together, 10,000 resamples, percentile interval, seed 20261219.
  X -> Y0 (H-26):  Y0 - X >= 15 points and the interval excludes 0.
  Y0 -> † (H-33):  † - Y0 >= 10 points and the interval excludes 0 ("对 71.3 只描述").
  Main row (section 2): † mean >= 71.3 / 48.6-71.3 / < 48.6 decides how the paper writes RoboMME.

Sources (exactly one):
  --a40 DIR     A40 digests DIR/ROBOMME_D_<run>_<task>_test_s<seed>.json (rows: task, episode, success)
  --x8 TSV      the 5090 snapshot's EPISODES_8X.tsv (label, episode, success) with labels x8_<run>_<task>_test_s<seed>
Usage: python3 scripts/robomme/h24_verdict.py --a40 snap/fullft [--out H24_VERDICT.json]
"""
import argparse
import csv
import glob
import json
import os
import sys

import numpy as np

TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
         "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]
SEEDS = (7, 42, 0)
EPISODES = 50
ROWS = {"X": "robomme16_x_e60000", "Y0": "robomme16_y0_e60000", "D": "robomme16_dagger_chosen"}
BANDS = ((71.3, "≥ 71.3: highest average among memory WAMs (†) ..."), (48.6, "48.6–71.3: X → Y0 → Y ..."),
         (-1, "< 48.6: RoboMME written as characterization + boundary"))


def load_a40(d):
    out = {}
    for key, run in ROWS.items():
        for t in TASKS:
            for s in SEEDS:
                f = os.path.join(d, f"ROBOMME_D_{run}_{t}_test_s{s}.json")
                if not os.path.exists(f):
                    continue
                for r in json.load(open(f)).get("rows", []):
                    out[(key, t, s, int(r["episode"]))] = 1 if r.get("success") else 0
    return out


def load_x8(tsv):
    out = {}
    lab = {f"x8_{run}_{t}_test_s{s}": (key, t, s) for key, run in ROWS.items() for t in TASKS for s in SEEDS}
    for r in csv.DictReader(open(tsv), delimiter="\t"):
        k = lab.get(r["label"])
        if k:
            out[k + (int(r["episode"]),)] = 1 if str(r["success"]).lower() in ("1", "true") else 0
    return out


def matrix(out, key):
    """(16, 50, 3) outcomes of one row, or None with the count present."""
    m = np.full((len(TASKS), EPISODES, len(SEEDS)), -1, dtype=np.int8)
    for i, t in enumerate(TASKS):
        for j in range(EPISODES):
            for k, s in enumerate(SEEDS):
                v = out.get((key, t, s, j))
                if v is not None:
                    m[i, j, k] = v
    n = int((m >= 0).sum())
    return (m if n == m.size else None), n


def paired(a, b, n_boot=10000, seed=20261219):
    diff = (a - b).astype(np.float64)                   # (task, episode, seed)
    d = float(diff.mean())
    rng = np.random.default_rng(seed)
    unit = diff.mean(axis=2)                            # seeds of a unit kept together
    T, E = unit.shape
    idx = rng.integers(0, E, size=(n_boot, T, E))       # resampled within each task
    boots = np.take_along_axis(np.broadcast_to(unit, (n_boot, T, E)), idx, axis=2).mean(axis=(1, 2))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return 100 * d, 100 * float(lo), 100 * float(hi)


def read(out):
    res = {"rule": "H24_ROBOMME16_REGISTERED.md sections 1-3", "rows": {}, "ladder": {}}
    M = {}
    for key in ROWS:
        m, n = matrix(out, key)
        res["rows"][key] = {"run": ROWS[key], "outcomes": n, "complete": m is not None,
                            "mean": None if m is None else 100 * float(m.mean())}
        M[key] = m
    for name, (a, b, need) in {"X->Y0 (H-26)": ("Y0", "X", 15.0), "Y0->dagger (H-33)": ("D", "Y0", 10.0)}.items():
        if M[a] is None or M[b] is None:
            res["ladder"][name] = {"verdict": "incomplete"}
            continue
        d, lo, hi = paired(M[a], M[b])
        ok = d >= need and (lo > 0 or hi < 0)
        res["ladder"][name] = {"D_points": d, "ci95": [lo, hi], "need": need,
                               "verdict": "PASS" if ok else "not met (described)"}
    m = res["rows"]["D"]["mean"]
    res["main_row_band"] = None if m is None else next(txt for th, txt in BANDS if m >= th)
    return res


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--a40")
    g.add_argument("--x8")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    out = load_a40(a.a40) if a.a40 else load_x8(a.x8)
    res = read(out)
    res["source"] = f"A40 digests {a.a40}" if a.a40 else f"8-GPU 5090 {a.x8}"
    for k, v in res["rows"].items():
        print(f"{k:3s} {v['run']:26s} outcomes {v['outcomes']:4d}/2400  mean " +
              ("  -  " if v["mean"] is None else f"{v['mean']:.1f}"))
    for k, v in res["ladder"].items():
        print(f"{k:18s} " + (v["verdict"] if "D_points" not in v else
              f"D {v['D_points']:+.1f} [{v['ci95'][0]:+.1f}, {v['ci95'][1]:+.1f}] need >= {v['need']:.0f} -> {v['verdict']}"))
    print("main row band:", res["main_row_band"])
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
