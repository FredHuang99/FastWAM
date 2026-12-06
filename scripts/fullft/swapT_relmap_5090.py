#!/usr/bin/env python3
"""Plan v24 diagnostic 22, 5090 part (12-07, Opus; written before diagnostic 22 is computed). CPU, read-only on the demos.
Diagnostic 5(d)'s linear map (11-27, swapT_diag5_5090.py part d), fitted once on ALL 50 swap_T demos instead of
leave-one-out, so the A40 can apply it to closed-loop episodes (the A40 has no raw demos): per arm A, the release pose
of A (end-effector position + quaternion at A's first gripper opening after its grasp) from the OTHER arm's end-effector
pose (robot base frame, the hdf5's poses = the getter the closed loop logs as ee_after) at its own grasp (first gripper
close). Same inputs, sign alignment (to the first demo's release quaternion of arm A), intercept and ridge (1e-6) as
5(d); the leave-one-out errors of 5(d) are recomputed beside it as a check (they must match SWAPT_DIAG5D.json).
Writes outputs/fullft/SWAPT_RELEASE_MAP.json; --relay puts it on the relay as diag/swapT_map.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/swapT_relmap_5090.py --relay
"""
from __future__ import annotations

import importlib.util
import json
import math
import statistics
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("swapT_diag5_5090", HERE / "swapT_diag5_5090.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)
F = d5.F


def main():
    import h5py
    import numpy as np
    from fastwam.memory_s1.data import read_episode
    root = next((p for p in d5.DEMO_ROOTS if p.is_dir() and any(p.glob("*.hdf5"))), None)
    if root is None:
        print("RELMAP: no swap_T demo hdf5 folder")
        return 2
    rows = []
    for path in sorted(root.glob("*.hdf5")):
        states = np.asarray(read_episode(path)[0], float)
        with h5py.File(path, "r") as f:
            keys = next((p for p in (("state/left_ee_poses", "state/right_ee_poses"),
                                     ("endpose/left_endpose", "endpose/right_endpose")) if all(k in f for k in p)), None)
            if keys is None:
                continue
            ee = [np.asarray(f[k], float) for k in keys]
        n = min(len(states), len(ee[0]), len(ee[1]))
        ev = [d5.gripper_events(states[:n, 6]), d5.gripper_events(states[:n, 13])]
        if any(c is None or r is None for c, r in ev):
            continue
        rows.append({"demo": path.stem, "ev": ev, "ee": [ee[0][:n], ee[1][:n]], "keys": list(keys)})
    out = {"run": "plan v24 diagnostic 22: diagnostic 5(d)'s release map fitted on all demos", "demos": len(rows),
           "root": str(root), "ee_keys": rows[0]["keys"] if rows else None, "ridge": 1e-6,
           "x": "other arm's end-effector [x, y, z, qw, qx, qy, qz] at its first gripper close (quaternion sign-aligned "
                "to ref), plus 1", "arms": {}}
    for a, name in ((0, "left"), (1, "right")):
        b = 1 - a
        Y_pos = np.asarray([r["ee"][a][r["ev"][a][1], :3] for r in rows])
        Y_q = np.asarray([r["ee"][a][r["ev"][a][1], 3:7] for r in rows])
        ref = Y_q[0].copy()
        Y_q = np.asarray([q if float(np.dot(q, ref)) >= 0 else -q for q in Y_q])
        X = []
        for r in rows:
            p = np.asarray(r["ee"][b][r["ev"][b][0], :7], float)
            q = p[3:7] if float(np.dot(p[3:7], ref)) >= 0 else -p[3:7]
            X.append(np.concatenate([p[:3], q]))
        X = np.asarray(X)
        Xa = np.hstack([X, np.ones((len(X), 1))])
        A = Xa.T @ Xa + 1e-6 * np.eye(Xa.shape[1])
        W_pos = np.linalg.solve(A, Xa.T @ Y_pos)
        W_q = np.linalg.solve(A, Xa.T @ Y_q)
        pp, pq = d5.lstsq_loo(X, Y_pos), d5.lstsq_loo(X, Y_q)
        pe = [100 * float(np.linalg.norm(p - y)) for p, y in zip(pp, Y_pos)]
        ae = [math.degrees(2 * math.acos(min(1.0, abs(float(np.dot(p / (np.linalg.norm(p) or 1.0), y))))))
              for p, y in zip(pq, Y_q)]
        out["arms"][name] = {"releasing_arm": name, "from_arm": ("left", "right")[b], "ref_quat": ref.tolist(),
                             "W_pos": W_pos.tolist(), "W_quat": W_q.tolist(),
                             "loo_check": {"position_cm_mean": round(statistics.mean(pe), 2),
                                           "angle_deg_median": round(statistics.median(ae), 1),
                                           "angle_deg_mean": round(statistics.mean(ae), 1)}}
        print(f"  {name}: loo {out['arms'][name]['loo_check']}")
    path = F / "SWAPT_RELEASE_MAP.json"
    path.write_text(json.dumps(out, indent=1) + "\n")
    print(f"RELMAP -> {path}")
    if "--relay" in sys.argv:
        hf = "/opt/hf-tools/bin/python" if Path("/opt/hf-tools/bin/python").exists() else sys.executable
        return subprocess.run([hf, str(HERE.parent / "memory_v2/migrate/relay.py"), "put", str(path),
                               "--prefix", "diag/swapT_map"]).returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
