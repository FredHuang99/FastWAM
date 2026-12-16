#!/usr/bin/env python3
"""MEMOBench data inventory (12-16, Opus; paper skeleton H-10 stage 1, feasibility gate item (1)). Read-only on the demos.

Registered reading of H-10 (paper skeleton v1.3, verbatim; written before any MEMOBench file was opened):
  "三条都过才往下走：(1) 给出帧数、每轮步数、每臂卡时的实数；(2) 示范回放成功率 ≥ 95%；(3) 2 轮的模型物体类 ≥ 50%，时间类 > 0"
This script answers the facts behind (1): per category / task / demo the number of control steps (= frames of the
dense cache, one anchor per frame), the HDF5 layout (keys, shapes, dtypes, attrs) and the image size; the updates per
frame-epoch at 64 samples per update and the card-hours per arm at the measured new-H200 speed (640-700 updates / h,
TaskPlan section 9) are derived from them (printed as a range; they are arithmetic, not a measurement).
Writes outputs/fullft/MB_INVENTORY.json.
  <env python> scripts/memobench/mb_inventory.py --data /workspace/memobench/data/MEMOBench --bddl <repo>/src/bddl
"""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path

import h5py
import numpy as np

OUT = Path("/workspace/FastWAM-memory2/outputs/fullft")


def tree(g, prefix="", out=None, depth=0):
    out = {} if out is None else out
    for k, v in g.items():
        if isinstance(v, h5py.Dataset):
            out[prefix + k] = [list(v.shape), str(v.dtype)]
        elif depth < 3:
            tree(v, prefix + k + "/", out, depth + 1)
    return out


def attrs_of(obj, cut=300):
    out = {}
    for k, v in obj.attrs.items():
        s = v.decode() if isinstance(v, bytes) else (v.tolist() if isinstance(v, np.ndarray) else v)
        s = str(s)
        out[k] = s if len(s) <= cut else s[:cut] + f"... ({len(s)} chars)"
    return out


def task_dir_of(path: Path, bddl: Path):
    """The repo task folder of an HDF5 file: <category>/<stem without _demo>; None when not found."""
    cat = path.parent.name
    stem = re.sub(r"_demo$", "", path.stem)
    for cand in (bddl / cat / stem, *bddl.glob(f"*/{stem}")):
        if (cand / "task_config.bddl").exists():
            return cand
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--bddl", required=True)
    ap.add_argument("--out", default=str(OUT / "MB_INVENTORY.json"))
    args = ap.parse_args()
    data, bddl = Path(args.data), Path(args.bddl)
    files = sorted(data.rglob("*.hdf5"))
    t0 = time.time()
    tasks, layout = [], None
    for p in files:
        with h5py.File(p, "r") as f:
            g = f["data"] if "data" in f else f
            demos = sorted([k for k in g.keys() if k.startswith("demo")], key=lambda s: int(re.sub(r"\D", "", s) or 0))
            lengths = [int(g[d]["actions"].shape[0]) for d in demos if "actions" in g[d]]
            row = {"file": str(p.relative_to(data)), "category": p.parent.name, "demos": len(demos),
                   "steps": int(sum(lengths)), "min": min(lengths) if lengths else 0,
                   "median": float(np.median(lengths)) if lengths else 0, "max": max(lengths) if lengths else 0,
                   "task_dir": None}
            td = task_dir_of(p, bddl)
            row["task_dir"] = str(td.relative_to(bddl)) if td else None
            if demos:
                a = g[demos[0]]["actions"][()]
                row["action_dim"] = int(a.shape[1])
                row["action_min"] = np.round(a.min(0), 3).tolist()
                row["action_max"] = np.round(a.max(0), 3).tolist()
            if layout is None and demos:
                layout = {"file": row["file"], "root_attrs": attrs_of(g), "demo_keys": tree(g[demos[0]]),
                          "demo_attrs": attrs_of(g[demos[0]]), "top_keys": list(f.keys())}
            tasks.append(row)
        print(f"[inv] {row['file']}: {row['demos']} demos, {row['steps']} steps, task_dir {row['task_dir']}", flush=True)
    by_cat = {}
    for r in tasks:
        c = by_cat.setdefault(r["category"], {"tasks": 0, "demos": 0, "steps": 0})
        c["tasks"] += 1
        c["demos"] += r["demos"]
        c["steps"] += r["steps"]
    total = sum(r["steps"] for r in tasks)
    upd = total / 64.0
    out = {"data": str(data), "files": len(files), "tasks": tasks, "by_category": by_cat,
           "total_demos": sum(r["demos"] for r in tasks), "total_steps": total,
           "unmatched_task_dirs": [r["file"] for r in tasks if r["task_dir"] is None],
           "derived": {"updates_per_frame_epoch_at_64": round(upd),
                       "card_hours_per_epoch_new_h200": [round(upd / 700, 1), round(upd / 640, 1)],
                       "card_hours_5_epochs_per_arm_new_h200": [round(5 * upd / 700, 1), round(5 * upd / 640, 1)],
                       "note": "arithmetic from the step count at 640-700 updates / h (TaskPlan 9), not measured"},
           "layout": layout, "seconds": round(time.time() - t0, 1)}
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    print(f"MB INVENTORY: {len(files)} files, {out['total_demos']} demos, {total} steps; by category {by_cat}; "
          f"derived {out['derived']}; unmatched {out['unmatched_task_dirs']}")


if __name__ == "__main__":
    main()
