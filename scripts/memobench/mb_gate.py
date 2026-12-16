#!/usr/bin/env python3
"""H-10 MEMOBench feasibility gate (12-16, Opus; paper skeleton v1.3). Registered before any MEMOBench file was opened.

Registered reading (verbatim, paper skeleton H-10):
  "三条都过才往下走：(1) 给出帧数、每轮步数、每臂卡时的实数；(2) 示范回放成功率 ≥ 95%；(3) 2 轮的模型物体类 ≥ 50%，时间类 > 0"
How each item is read (fixed now, before any number):
  (1) MB_INVENTORY.json is complete: every one of the 30 demo files is matched to its task folder, the step count is
      positive, and the frames / updates per frame-epoch / card-hours per arm are written. Afterwards the card-hours are
      replaced by the MEASURED speed of the body-record arm's first epoch (its train log), reported beside the estimate.
  (2) MB_REPLAY.json over all demos (not the subset): rate >= 0.95.
  (3) The body-record arm's frame-epoch-2 export, evaluated with MEMOBench's own protocol on its 30 tasks (50 episodes
      per task, the benchmark's success check): object-category success >= 0.50 AND temporal-category success > 0
      (at least one temporal episode succeeds). File: MB_EVAL_<label>.json {"by_category": {cat: [successes, n]}}.
  All three pass -> GO (both arms continue to 5 epochs). Any fails -> STOP both arms, report (switch back to Fable).
  Item (3) missing -> WAIT.
  python3 scripts/memobench/mb_gate.py [--eval-label mb_arprop_e2]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

OUT = Path("/workspace/FastWAM-memory2/outputs/fullft")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(OUT))
    ap.add_argument("--eval-label", default="mb_arprop_e2")
    args = ap.parse_args()
    d = Path(args.dir)
    res = {"reading": "三条都过才往下走：(1) 给出帧数、每轮步数、每臂卡时的实数；(2) 示范回放成功率 ≥ 95%；"
                      "(3) 2 轮的模型物体类 ≥ 50%，时间类 > 0"}
    inv = d / "MB_INVENTORY.json"
    if inv.exists():
        v = json.loads(inv.read_text())
        ok = v["files"] == 30 and not v["unmatched_task_dirs"] and v["total_steps"] > 0
        res["1"] = {"pass": ok, "files": v["files"], "total_steps": v["total_steps"], "derived": v["derived"]}
    else:
        res["1"] = {"pass": None}
    rep = d / "MB_REPLAY.json"
    if rep.exists():
        v = json.loads(rep.read_text())
        res["2"] = {"pass": bool(v["pass"]), "rate": v["rate"], "demos": v["demos"], "subset": v["subset"]}
    else:
        res["2"] = {"pass": None}
    ev = d / f"MB_EVAL_{args.eval_label}.json"
    if ev.exists():
        v = json.loads(ev.read_text())["by_category"]
        obj, tem = v.get("object", [0, 0]), v.get("temporal", [0, 0])
        o = obj[0] / obj[1] if obj[1] else 0.0
        res["3"] = {"pass": o >= 0.5 and tem[0] > 0 and obj[1] > 0 and tem[1] > 0, "object": obj, "temporal": tem}
    else:
        res["3"] = {"pass": None}
    flags = [res[k]["pass"] for k in ("1", "2", "3")]
    res["verdict"] = "STOP" if any(f is False for f in flags) else ("GO" if all(flags) else "WAIT")
    (d / "MB_GATE.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    print("MB GATE:", json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
