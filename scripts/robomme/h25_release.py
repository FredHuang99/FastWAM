"""H-25 release check of the official-data model Y0 (robomme16_y0 e48000, the 16-task validation set, A40 '-val-b'
runs, 50 episodes per task, seed 7). 12-21 19:5x (Opus). The three registered conditions are unchanged (skeleton H-25;
FableAnswer v34 2.5); this file writes down HOW each is read, before the comparison for condition 3 is computed (one
task's digest had been looked at: PickXtimes, record lengths 10-22). D-1221-1 (user 12-21 11:07, "按失败算"): an
episode ended by an IK failure mid-episode counts as a failure, not as an error episode.

  1 every one of the 16 tasks ran through (50 rows each) and error episodes are < 2 % of all rows; an error episode is
    a row with status "error" whose error text is not an IK failure ("IK failed" in the text) -- i.e. pipeline or
    environment errors only;
  2 at least 4 tasks reach success >= 20 % (>= 10 of 50);
  3 "the record lengths in the closed-loop logs match the training set", read as: (a) no closed-loop record is longer
    than the training cap (history.event_max 64); and (b) for every task with >= 3 successful episodes, the median
    record length at the end of the successful episodes (the digest's last_len) is at most that task's largest
    record in the training set (events per training episode, robomme16_y0's readiness report, 100 episodes per task,
    the same rule v41_cum40) and at least 1. A successful episode does what a demonstration does, so a pipeline that
    counted events differently online would show there first. Tasks with fewer than 3 successes are only reported.
    Failed episodes run longer and may hold more events; their lengths are reported, not judged.
RELEASE = 1 and 2 and 3. Otherwise NOT RELEASED -> the Fable switch (FableQueue), as registered.

  python scripts/robomme/h25_release.py --digests DIR --out FILE.json
  (DIR holds ROBOMME_D_robomme16_y0_e48000_<Task>_val_b.json, as the A40 snapshot carries them)
"""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
         "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]
# robomme16_y0's readiness report (new H200, 12-19; snap/logs/ready_report_robomme16_y0.txt): events per training
# episode, max over the 100 episodes of each task
TRAIN_MAX = {"BinFill": 44, "PickXtimes": 44, "SwingXtimes": 23, "StopCube": 4, "VideoUnmask": 16,
             "VideoUnmaskSwap": 18, "ButtonUnmask": 18, "ButtonUnmaskSwap": 27, "PickHighlight": 31, "VideoRepick": 37,
             "VideoPlaceButton": 47, "VideoPlaceOrder": 61, "MoveCube": 21, "InsertPeg": 24, "PatternLock": 13,
             "RouteStick": 43}
CAP = 64


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--digests", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    D = Path(a.digests)
    per, missing = {}, []
    rows_all = err_all = 0
    over_cap = 0
    for t in TASKS:
        f = D / f"ROBOMME_D_robomme16_y0_e48000_{t}_val_b.json"
        if not f.is_file():
            missing.append(t)
            continue
        d = json.loads(f.read_text())
        rows, recs = d["rows"], {r["episode"]: r for r in d["records"]}
        ik = sum(1 for r in rows if r["status"] == "error" and "IK failed" in (r.get("error") or ""))
        err = sum(1 for r in rows if r["status"] == "error" and "IK failed" not in (r.get("error") or ""))
        succ = [r for r in rows if r["success"]]
        rows_all += len(rows); err_all += err
        lens_s = [recs[r["episode"]]["last_len"] for r in succ if r["episode"] in recs]
        lens_f = [recs[r["episode"]]["last_len"] for r in rows if not r["success"] and r["episode"] in recs]
        mx = max((x["max_len"] for x in d["records"]), default=0)
        over_cap += sum(1 for x in d["records"] if x["max_len"] > CAP)
        c3 = None
        if len(lens_s) >= 3:
            m = statistics.median(lens_s)
            c3 = 1 <= m <= TRAIN_MAX[t]
        per[t] = {"rows": len(rows), "success": len(succ), "errors_pipeline": err, "ik_failures_counted_as_fail": ik,
                  "record_last_len_success": {"n": len(lens_s), "median": statistics.median(lens_s) if lens_s else None,
                                              "max": max(lens_s) if lens_s else None},
                  "record_last_len_failed": {"n": len(lens_f), "median": statistics.median(lens_f) if lens_f else None,
                                             "max": max(lens_f) if lens_f else None},
                  "record_max_len": mx, "train_max": TRAIN_MAX[t], "c3_task": c3}
    c1 = not missing and all(per[t]["rows"] == 50 for t in TASKS) and err_all < 0.02 * rows_all
    c2_tasks = [t for t in per if per[t]["success"] >= 10]
    c2 = len(c2_tasks) >= 4
    judged = [t for t in per if per[t]["c3_task"] is not None]
    c3 = (not missing) and over_cap == 0 and all(per[t]["c3_task"] for t in judged)
    out = {"run": "H-25 release check (robomme16_y0 e48000, validation, A40 -val-b)", "missing": missing,
           "condition_1": {"pass": c1, "rows": rows_all, "pipeline_errors": err_all,
                           "share": round(err_all / rows_all, 4) if rows_all else None},
           "condition_2": {"pass": c2, "tasks_at_least_20pct": c2_tasks},
           "condition_3": {"pass": c3, "records_over_cap": over_cap, "judged_tasks": judged,
                           "failing_tasks": [t for t in judged if not per[t]["c3_task"]]},
           "per_task": per}
    out["verdict"] = "WAIT" if missing else ("RELEASED" if c1 and c2 and c3 else "NOT RELEASED")
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    print(out["verdict"], json.dumps({k: out[k] for k in ("missing", "condition_1", "condition_2", "condition_3")}))


if __name__ == "__main__":
    main()
