"""12-27 14:3x (Opus): per-episode lines of one closed-loop run on the observe_and_pickup seed-42 bank, in bank order.

Read-only. On the A40 it prints the reference for the .36 box's first closed-loop episodes (rmb_x8.sh smoke runs
obs_s1600 e10, execute 8, seed-42 bank scenes 1-N): v21/obs_s1600_e10 is that model's registered A40 run (89/100,
scripts/fullft/fs1600_verdict.py REF_COUNT). Descriptive only: the two machines render with different denoisers
(SAPIEN's bundled OIDN 2.0.1 on the A40, OIDN 2.3.3 on the 5090), so per-scene agreement is not expected to be exact.

  PYTHONPATH=src /opt/mwam/bin/python scripts/rmbench_x8/x8smoke_ref.py [--folder v21] [--label obs_s1600_e10] [--n 10]
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "fullft"
O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
TASK = "observe_and_pickup"


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", default="v21")
    ap.add_argument("--label", default="obs_s1600_e10")
    ap.add_argument("--n", type=int, default=10)
    a = ap.parse_args()
    order = _module("deed_verdict", "deed_verdict.py").seeds(TASK)
    if not order:
        raise SystemExit(f"no seed-42 bank order for {TASK} on this machine (deed_verdict.seeds returned {order!r})")
    print(f"{a.folder}/{a.label}, {TASK}, seed-42 bank scenes 1-{a.n} (bank has {len(order)})")
    k = n = 0
    for i, seed in enumerate(order[:a.n], 1):
        f = O / a.folder / a.label / "on" / TASK / f"seed_{seed}" / "result.json"
        if not f.exists():
            print(f"  scene {i:3d} seed {seed}: no result")
            continue
        r = json.loads(f.read_text())
        n += 1
        k += int(bool(r.get("success")))
        print(f"  scene {i:3d} seed {seed}: success {int(bool(r.get('success')))} targets {r.get('executed_targets')} "
              f"termination {r.get('termination')} decisions {r.get('decisions')} "
              f"policy_s {float(r.get('policy_seconds_mean') or 0):.2f} sim_s {r.get('simulator_seconds')} "
              f"wall_s {float(r.get('wall_seconds') or 0):.0f}")
    print(f"finished {n}, successes {k}")


if __name__ == "__main__":
    main()
