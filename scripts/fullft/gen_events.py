#!/usr/bin/env python3
"""Events file of a task's GENERATED demos (plan v24 cards 47T / 47R; 12-07, Opus). CPU, read-only on the demos.

The writer is the one of the training line the card copies (card 47T: swapT_arprop_h2 = rule A, i.e. the defaults of
fullft.events.EventRule: delta 0.015 m, min_path 0.03 m, no provisional write; the line's history.lag 4 is applied by
the trainer, not here. Card 47R: ranking_v3a = the timely writer, delta 0.012 / min_path 0.015 / provisional 0.002).
Episode keys are "<task>/<hdf5 stem>"; the generated demos are linked as gen_<seed>.hdf5 by task_gen_5090.sh step 4
(the same ids as the dense cache dense_<task>_g<N>_v1), so the keys match that cache.

Check (a sanity check of the file, set 12-07 before the file exists; not a registered verdict): the same writer is run
on the task's official demos (events_stats.demo_files) and the per-demo event counts are compared:
  every generated demo yields at least one event; >= 95 % of them have a count within [official min - 2,
  official max + 2]; the generated median is within 2 of the official median.
Writes outputs/fullft/events/events_<task>_<tag>.json {"rule", "episodes"} and outputs/fullft/GEN_EVENTS_<task>_<tag>.json
(counts, check, pass). --relay puts the events file on the relay as diag/<task>_<tag> (only when the check passes).
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/gen_events.py --task swap_T --writer A --tag g400 --relay
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import statistics
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src"))
from fastwam.fullft.events import EventRule, detect  # noqa: E402

F = Path("/workspace/FastWAM-memory2/outputs/fullft")
WRITERS = {"A": dict(), "v3c": dict(delta=0.012, min_path=0.015, provisional=0.002)}


def check(gen_counts, off_counts):
    if not gen_counts or not off_counts:
        return {"pass": False, "why": "no generated or no official demos"}
    lo, hi, med = min(off_counts) - 2, max(off_counts) + 2, statistics.median(off_counts)
    inside = sum(lo <= n <= hi for n in gen_counts) / len(gen_counts)
    gmed = statistics.median(gen_counts)
    c = {"every_demo_has_events": min(gen_counts) >= 1, "share_within_official_range_pm2": round(inside, 4),
         "official": {"n": len(off_counts), "min": min(off_counts), "median": med, "max": max(off_counts)},
         "generated": {"n": len(gen_counts), "min": min(gen_counts), "median": gmed, "max": max(gen_counts)},
         "median_within_2": abs(gmed - med) <= 2}
    c["pass"] = bool(c["every_demo_has_events"] and inside >= 0.95 and c["median_within_2"])
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", required=True)
    ap.add_argument("--writer", choices=sorted(WRITERS), required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--data", default="", help="folder of gen_<seed>.hdf5 (default outputs/fullft/gen_<task>/links/data)")
    ap.add_argument("--expect", type=int, default=0, help="number of generated demos expected (0 = no check)")
    ap.add_argument("--relay", action="store_true")
    args = ap.parse_args()
    spec = importlib.util.spec_from_file_location("events_stats", REPO / "scripts/fullft/events_stats.py")
    es = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(es)
    rule = EventRule(**WRITERS[args.writer])
    data = Path(args.data) if args.data else F / f"gen_{args.task}" / "links" / "data"
    files = sorted(data.glob("gen_*.hdf5"))
    events, counts = {}, []
    for p in files:
        grip, pos = es.read_demo(p)
        ev = detect(grip, pos, rule)
        events[f"{args.task}/{p.stem}"] = ev
        counts.append(len(ev))
    off = [len(detect(*es.read_demo(p), rule)) for p in es.demo_files(args.task)]
    c = check(counts, off)
    if args.expect and len(files) != args.expect:
        c["pass"], c["why"] = False, f"{len(files)} generated demos, expected {args.expect}"
    out = {"task": args.task, "writer": args.writer, "rule": str(rule), "data": str(data), "check": c}
    (F / "events").mkdir(parents=True, exist_ok=True)
    (F / f"GEN_EVENTS_{args.task}_{args.tag}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))
    if not c["pass"]:
        print(f"GEN EVENTS {args.task} {args.tag}: CHECK FAIL (nothing written or uploaded)")
        return 1
    path = F / f"events/events_{args.task}_{args.tag}.json"
    path.write_text(json.dumps({"rule": str(rule), "episodes": events}) + "\n")
    print(f"GEN EVENTS {args.task} {args.tag}: PASS, {len(events)} demos -> {path}")
    if args.relay:
        hf = "/opt/hf-tools/bin/python" if Path("/opt/hf-tools/bin/python").exists() else sys.executable
        rc = subprocess.run([hf, str(REPO / "scripts/memory_v2/migrate/relay.py"), "put", str(path),
                             "--prefix", f"diag/{args.task}_{args.tag}"]).returncode
        print(f"relay put exit code {rc}")
        return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
