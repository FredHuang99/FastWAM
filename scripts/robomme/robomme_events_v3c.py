"""RoboMME R2 (plan v23 card 43): the record arm's events files and check 30 (12-02, Opus). CPU, read-only on the dense
root. Reads <root>/RECORDS.json and each <root>/cache/<Task>_episode_<k>/encodings.pt (robomme_encode.py keys
actions_raw [L, 7] (ee_pose + gripper -1 / +1), action_valid [L], proprio_raw [L, 8] (x y z roll pitch yaw + 2 widths),
joint_action [L, 8]); the events are fastwam.fullft.robomme_events.episode_events (the reading shared with the closed
loop: the gripper command in force = the last executed action's gripper column; height = end-effector z; arm 1 a
dummy) with the timely writer of the RMBench final candidate (V3C: delta 0.012, min_path 0.015, provisional 0.002).
Writes
  <out>/events_<Task>_v3c.json   {"rule", "episodes": {episode_id: [{"frame", "arm", "kind", "confirmed"}]}} (the format
                                 fullft.data.load_events reads; episode ids as RECORDS.json)
  <report>                       check 30 (robomme_events.check30: closes = N + c in >= 95 % of the demos per task,
                                 the table N -> counts), events per demo, the write latency (confirmed - frame), how often
                                 the ee_pose gripper column and joint_action's gripper agree in sign, and the 11-23 rule-A
                                 files' close counts beside (root/events/events_<Task>.json, if present).
Prints ROBOMME EVENTS V3C PASS when every task matches (check 30), FAIL otherwise; exit 0 / 1. --relay puts the files
and the report on the relay as diag/robomme_v3c.
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_events_v3c.py --root outputs/memory_v2/press/dense_robomme_v1
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src"))
from fastwam.fullft.robomme_events import V3C, check30, episode_events  # noqa: E402

KEYS = ("actions_raw", "action_valid", "proprio_raw", "joint_action")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True)
    ap.add_argument("--tasks", nargs="+", default=["PickXtimes", "BinFill"])
    ap.add_argument("--out", default=str(REPO / "outputs/fullft/events"))
    ap.add_argument("--report", default=str(REPO / "outputs/fullft/ROBOMME_EVENTS_V3C.json"))
    ap.add_argument("--relay", action="store_true")
    args = ap.parse_args(argv)
    root, out = Path(args.root), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    records = [r for r in json.loads((root / "RECORDS.json").read_text()) if r["task"] in args.tasks]
    events, latency, agree, per_demo = {}, Counter(), Counter(), {}
    for r in records:
        f = root / "cache" / r["episode_id"].replace("/", "_") / "encodings.pt"
        e = torch.load(f, map_location="cpu", weights_only=True, mmap=True)
        a, valid = e["actions_raw"].numpy().astype(np.float64), e["action_valid"].numpy().astype(bool)
        xyz = e["proprio_raw"].numpy().astype(np.float64)[:, :3]
        ev = episode_events(a[:, -1], valid, xyz, V3C)
        events[r["episode_id"]] = ev
        per_demo[r["episode_id"]] = len(ev)
        for x in ev:
            latency[int(x["confirmed"]) - int(x["frame"])] += 1
        ja = e["joint_action"].numpy().astype(np.float64)[:, -1]
        ok = valid & np.isfinite(a[:, -1]) & np.isfinite(ja)
        agree["same_sign"] += int((np.sign(a[ok, -1]) == np.sign(ja[ok])).sum())
        agree["rows"] += int(ok.sum())
    rule = str(V3C)
    for task in args.tasks:
        eps = {k: v for k, v in events.items() if k.startswith(task + "/")}
        (out / f"events_{task}_v3c.json").write_text(json.dumps({"rule": rule, "episodes": eps}) + "\n")
    c30 = check30(records, events)
    rule_a = {}
    for task in args.tasks:
        p = root / "events" / f"events_{task}.json"
        if p.exists():
            old = json.loads(p.read_text())
            old = old.get("episodes", old)
            rule_a[task] = {"close_minus_N": dict(sorted(Counter(
                sum(1 for x in old.get(r["episode_id"], []) if x["kind"] == "close" and int(x["arm"]) == 0) - int(r["N"])
                for r in records if r["task"] == task).items()))}
    counts = list(per_demo.values())
    report = {"run": "RoboMME R2 record-arm events (timely writer) and check 30", "rule": rule,
              "reading": "gripper command in force (last executed action's gripper column), end-effector z, arm 0 only",
              "demos": len(records), "events_per_demo": {"min": min(counts), "median": statistics.median(counts),
                                                         "max": max(counts)} if counts else {},
              "latency_confirmed_minus_frame": dict(sorted(latency.items())),
              "gripper_ee_pose_vs_joint_action_same_sign": f"{agree['same_sign']} / {agree['rows']}",
              "check30": c30, "rule_A_files_11_23": rule_a,
              "pass": bool(c30) and all(v["matches"] for v in c30.values())}
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text(json.dumps(report, indent=1) + "\n")
    for task, v in c30.items():
        print(f"[rv3c] {task}: {v['demos']} demos; closes - N {v['close_minus_N']} -> offset {v['offset']} "
              f"({v['share_at_offset']:.0%}); matches {v['matches']}")
        for n, kinds in v["by_N"].items():
            print(f"         N {n}: " + "; ".join(f"{k} {d}" for k, d in kinds.items()))
    print(f"[rv3c] events per demo {report['events_per_demo']}; latency {report['latency_confirmed_minus_frame']}; "
          f"gripper columns agree {report['gripper_ee_pose_vs_joint_action_same_sign']}; rule A {rule_a}")
    if args.relay:
        hf = "/opt/hf-tools/bin/python" if Path("/opt/hf-tools/bin/python").exists() else sys.executable
        files = [str(out / f"events_{t}_v3c.json") for t in args.tasks] + [args.report]
        rc = subprocess.call([hf, str(REPO / "scripts/memory_v2/migrate/relay.py"), "put", *files,
                              "--prefix", "diag/robomme_v3c"])
        print(f"[rv3c] relay put exit code {rc}")
    print("ROBOMME EVENTS V3C " + ("PASS" if report["pass"] else "FAIL"))
    return 0 if report["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
