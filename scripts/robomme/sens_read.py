#!/usr/bin/env python3
"""RoboMME sensitivity reading (12-24, Opus): H24_ROBOMME16_REGISTERED.md section 4 (Decision v2 item 11 / H-30 / E-48).

Each item changes one input of the chosen dagger model (e4) at evaluation (MWAM_SENS, robomme_policy.py) on the test
set, seed 42; it is compared with the unmodified model on the same 50 episodes per task, both run on the 8-GPU 5090
(user 12-24 13:14: within one experiment, one machine).  Reading (registration, verbatim): "每项在'预期掉分'的任务上
平均掉 ≥ 15 分，在'预期不动'的任务上平均变化在 ±5 分以内，记'读的是这一路'"; otherwise described only.
Points = success rate x 100 per task (an episode that errored counts as a failure, as everywhere on RoboMME); the
group mean is the plain mean of the per-task changes.

Input: the 5090 snapshot's RUNS_8X.tsv (label, episodes, requested, success, errors; results_push.sh).
Usage: python3 scripts/robomme/sens_read.py RUNS_8X.tsv [--out SENS_READ.json]
"""
import argparse
import csv
import json
import sys

ITEMS = {   # item: (expected to drop, expected not to move)   -- registration section 4, task names as in RoboMME
    "no_shown": (["VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube", "InsertPeg", "PatternLock", "RouteStick"],
                 ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "ButtonUnmask", "PickHighlight"]),
    "no_done": (["PickXtimes", "SwingXtimes"], ["VideoUnmask", "ButtonUnmask", "PickHighlight"]),
    "anchor48": (["VideoUnmask", "ButtonUnmask"],
                 ["PickHighlight", "BinFill", "PickXtimes", "SwingXtimes", "StopCube", "MoveCube", "InsertPeg",
                  "PatternLock", "RouteStick"]),
    "anchor0": (["PickHighlight"],
                ["VideoUnmask", "ButtonUnmask", "BinFill", "PickXtimes", "SwingXtimes", "StopCube", "MoveCube",
                 "InsertPeg", "PatternLock", "RouteStick"]),
    "no_newkinds": (["SwingXtimes", "PatternLock", "RouteStick"], ["PickXtimes", "VideoPlaceOrder"]),
}
TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
         "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]
BASE = "x8_robomme16_dagger_chosen_{t}_test_s42"
SENS = "x8_robomme16_dagger_e4_{t}_test_s42_sens_{i}"
EPISODES = 50


def points(r):
    """Success rate x 100 of a complete run, else None."""
    if r is None or int(r["episodes"] or 0) < EPISODES:
        return None
    return 100.0 * int(r["success"]) / int(r["episodes"])


def read(rows):
    R = {r["label"]: r for r in rows}
    out = {"rule": "registration section 4: drop group mean change <= -15 points and stay group mean change within "
                   "+-5 points -> reads this input; else described only", "items": {}}
    for item, (drop, stay) in ITEMS.items():
        per, missing = {}, []
        for t in TASKS:
            b, s = points(R.get(BASE.format(t=t))), points(R.get(SENS.format(t=t, i=item)))
            if b is None or s is None:
                missing.append(t)
                continue
            per[t] = {"base": b, "sens": s, "change": s - b}
        need = set(drop) | set(stay)
        done = need.issubset(per)
        md = sum(per[t]["change"] for t in drop) / len(drop) if all(t in per for t in drop) else None
        ms = sum(per[t]["change"] for t in stay) / len(stay) if all(t in per for t in stay) else None
        if done:
            verdict = "READS THIS INPUT" if (md <= -15 and abs(ms) <= 5) else "described only"
        else:
            verdict = "incomplete"
        out["items"][item] = {"verdict": verdict, "drop_tasks": drop, "stay_tasks": stay, "drop_mean_change": md,
                              "stay_mean_change": ms, "per_task": per,
                              "missing": [t for t in missing if t in need],
                              "missing_other": [t for t in missing if t not in need]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tsv")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.tsv), delimiter="\t"))
    res = read(rows)
    for item, v in res["items"].items():
        f = lambda x: "  -  " if x is None else f"{x:+6.1f}"
        print(f"{item:12s} drop group {f(v['drop_mean_change'])}  stay group {f(v['stay_mean_change'])}  -> "
              f"{v['verdict']}" + (f"  (missing: {', '.join(v['missing'])})" if v["missing"] else ""))
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
