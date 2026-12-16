#!/usr/bin/env python3
"""12-17 (Opus): why four official observe_and_pickup scenes (100013, 100058, 100083, 100099) ended in ERROR.json in
H-39 step two (all three cells, A40). Read-only: copies each ERROR.json (and the last lines of any log in the seed
folder) -> outputs/fullft/H39B_ERRORS.json, which the results snapshot carries. Registered rule 4 already fixes how the
cells are scored (over the 96 scenes that ran, never re-run); this only says why, for the user and the paper note."""
import json
from pathlib import Path

O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
SEEDS = [100013, 100058, 100083, 100099]
LABELS = ["obs_s1600_e10_s0off", "obs_arprop_e30_s0off", "joint9_e30_s0off"]
out = {"what": "H-39 step two: ERROR.json of the official observe_and_pickup scenes that could not run", "cells": {}}
for lab in LABELS:
    for root in sorted(O.glob(f"*/{lab}/on/observe_and_pickup")):
        cell = {}
        for s in SEEDS:
            d = root / f"seed_{s}"
            row = {"exists": d.exists(), "files": sorted(p.name for p in d.iterdir())[:30] if d.exists() else []}
            e = d / "ERROR.json"
            if e.is_file():
                txt = e.read_text(errors="replace")
                try:
                    row["error"] = json.loads(txt)
                except json.JSONDecodeError:
                    row["error_text"] = txt[-3000:]
            for lg in sorted(d.glob("*.log"))[:3] if d.exists() else []:
                row.setdefault("log_tails", {})[lg.name] = lg.read_text(errors="replace").splitlines()[-25:]
            cell[str(s)] = row
        out["cells"][str(root.relative_to(O))] = cell
Path("/workspace/FastWAM-memory2/outputs/fullft/H39B_ERRORS.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out)[:6000])
