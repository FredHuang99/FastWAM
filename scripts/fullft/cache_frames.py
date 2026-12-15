#!/usr/bin/env python3
"""12-15 (Opus; paper skeleton H-11 card-hour table): episodes and frames per dense cache root, task and split (the
trainer's updates = frame_epochs x train frames / (micro x accumulation), train.py). Read-only, zero GPU.
  python3 scripts/fullft/cache_frames.py   -> outputs/fullft/CACHE_FRAMES.json
"""
import glob
import json
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parents[2]
GLOBS = ["/workspace/FastWAM-memory2/outputs/memory_v2/press/*/RECORDS.json", "/workspace/FastWAM/outputs/*/RECORDS.json",
         "/workspace/FastWAM-memory2/outputs/memory_v2/*/RECORDS.json", "/workspace/FastWAM-memory2/outputs/*/RECORDS.json"]


def main():
    out = {}
    for g in GLOBS:
        for f in sorted(glob.glob(g)):
            try:
                rows = json.loads(Path(f).read_text())
            except Exception as e:                                   # noqa: BLE001
                out[str(Path(f).parent)] = {"error": type(e).__name__}
                continue
            t = defaultdict(lambda: defaultdict(lambda: [0, 0]))
            for r in rows:
                c = t[r.get("task", "?")][r.get("split", "?")]
                c[0] += 1
                c[1] += int(r.get("length", 0))
            out[str(Path(f).parent)] = {task: {sp: {"episodes": v[0], "frames": v[1]} for sp, v in d.items()}
                                        for task, d in t.items()}
    (R / "outputs/fullft/CACHE_FRAMES.json").write_text(json.dumps(out, indent=1) + "\n")
    for root, d in out.items():
        print(root, json.dumps({k: v.get("train", v) for k, v in d.items()} if isinstance(d, dict) else d)[:300])


if __name__ == "__main__":
    main()
