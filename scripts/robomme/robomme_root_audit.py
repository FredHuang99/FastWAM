"""RoboMME dense root audit (12-02 19:39, Opus; read-only, described). Check 30's off demos are exactly episodes 0-5 of
both PickXtimes and BinFill (one extra lifted close each, ROBOMME_EVENTS_OFFDEMOS.json). Were those six episodes built
differently (an earlier smoke conversion kept by the resumable converter, other code, other fields)? For each task and
episode 0-11: the RECORDS.json entry (all fields), the files of its cache dir with sizes and mtimes, encodings.pt's keys
and shapes; plus the root's top-level JSON files (CACHE / IDENTITY / NORM_STATS heads) and the mtime spread of all
encodings.pt per task. Writes nothing.
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_root_audit.py --root outputs/memory_v2/press/dense_robomme_v1
"""
import argparse
import json
import statistics
import time
from pathlib import Path

import torch


def ts(p):
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(p.stat().st_mtime))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--tasks", nargs="+", default=["PickXtimes", "BinFill"])
    ap.add_argument("--first", type=int, default=12)
    a = ap.parse_args()
    root = Path(a.root)
    for f in sorted(root.glob("*.json")):
        txt = f.read_text()
        print(f"[audit] {f.name} ({len(txt)} bytes, {ts(f)}): {txt[:600]!r}")
    recs = json.loads((root / "RECORDS.json").read_text())
    print(f"[audit] RECORDS keys {sorted({k for r in recs for k in r})}")
    for task in a.tasks:
        rows = [r for r in recs if r["task"] == task]
        mt = sorted((root / "cache" / r["episode_id"].replace("/", "_") / "encodings.pt").stat().st_mtime for r in rows)
        print(f"[audit] {task}: {len(rows)} records; encodings.pt mtimes {time.strftime('%m-%d %H:%M', time.localtime(mt[0]))}"
              f" .. {time.strftime('%m-%d %H:%M', time.localtime(mt[-1]))}")
        for r in rows[:a.first]:
            d = root / "cache" / r["episode_id"].replace("/", "_")
            files = ", ".join(f"{f.name} {f.stat().st_size} {ts(f)}" for f in sorted(d.iterdir()))
            e = torch.load(d / "encodings.pt", map_location="cpu", weights_only=True, mmap=True)
            shapes = {k: tuple(v.shape) for k, v in e.items() if hasattr(v, "shape")}
            other = {k: v for k, v in e.items() if not hasattr(v, "shape")}
            print(f"  {json.dumps(r)}\n     files: {files}\n     shapes: {shapes}\n     other: {str(other)[:300]}")
        lens = [int(r.get("length", 0) or 0) for r in rows]
        if any(lens):
            print(f"[audit] {task}: length median {statistics.median(lens)}; episodes 0-5 {lens[:6]}")
    print("ROBOMME ROOT AUDIT DONE")


if __name__ == "__main__":
    main()
