#!/usr/bin/env python3
"""W-05 (registered scripts/fullft/W05_SELECTION_RULE_REGISTERED.txt, 9f967c9): new candidates, chosen on seed 42 only,
reported on seed 0. Plain JSON, CPU.

  w05_report.py report        every candidate: seed-42 count (its own evaluation folder), seed-0 count (closed_loop/w05s0),
                              the current cell's two numbers, the choice by the registered rule -> outputs/fullft/W05_REPORT.json
  w05_report.py gate-e3 RUN   exit 0 only if RUN_e3 beats RUN_e5 on seed 42 (100 finished each); else 3 (rule 6)
Paths can be redirected for tests with W05_ROOT.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("W05_ROOT", "/workspace/FastWAM-memory2"))
O = ROOT / "outputs/memory_v2/closed_loop"
F = ROOT / "outputs/fullft"
NINE = ["put_back_block", "swap_blocks", "battery_try", "cover_blocks", "rearrange_blocks", "blocks_ranking_try",
        "swap_T", "observe_and_pickup", "press_button"]
# current cells (seed 42, seed 0) -- H39_STEP1_RESULT.md, DIAG_V24_D24.json, H-03 (a); the seed-0 numbers of swap_blocks /
# swap_T / observe_and_pickup are H-39 step two's when outputs/fullft/H39_STEP2.json exists
CURRENT = {"press_button": {"model": "press_g400_s18_e10", "s42": 51, "s0": 51},
           "observe_and_pickup": {"model": "obs_s1600_e10", "s42": 89, "s0": 92}}
ROW2 = {"model": "joint9_e30", "s42": [100, 100, 89, 93, 94, 100, 97, 12, 5], "s0": [100, 100, 94, 95, 99, 99, 95, 20, 0]}
# candidate -> (task or 'nine', seed-42 folder, seed-42 label)
CANDIDATES = {"press_g1600_e5": ("press_button", "v25", "press_g1600_e5"),
              "press_g1600_e3": ("press_button", "v25", "press_g1600_e3"),
              "obs_s1600_s18_e10": ("observe_and_pickup", "v25", "obs_s1600_s18_e10"),
              "joint9g_s17_e5": ("nine", "h12", "joint9g_s17_e5")}


def rows(folder, label, task):
    out = {}
    root = O / folder / label / "on" / task
    for f in (root.glob("seed_*/result.json") if root.exists() else []):
        try:
            out[int(f.parent.name[5:])] = int(bool(json.loads(f.read_text()).get("success")))
        except (ValueError, json.JSONDecodeError):
            continue
    return out


def count(folder, label, task):
    r = rows(folder, label, task)
    return {"success": sum(r.values()), "finished": len(r)}


def current():
    cur = json.loads(json.dumps(CURRENT))
    row2 = json.loads(json.dumps(ROW2))
    step2 = F / "H39_STEP2.json"
    if step2.exists():
        new2 = json.loads(step2.read_text())["rows"]["2"]["new"]
        if all(v is not None for v in new2):
            row2["s0"] = new2
        for c in json.loads(step2.read_text())["cells"]:
            if c["task"] == "observe_and_pickup" and "3" in c["rows"] and c["new_on_official_list"]["scenes"]:
                cur["observe_and_pickup"]["s0"] = c["new_on_official_list"]["success"]
    return cur, row2


def cmd_report():
    cur, row2 = current()
    out = {"run": "W-05 report (registered 9f967c9): chosen on seed 42, reported on seed 0", "candidates": {}}
    for name, (task, folder, label) in CANDIDATES.items():
        if task == "nine":
            s42 = {t: count(folder, label, t) for t in NINE}
            s0 = {t: count("w05s0", label + "_s0", t) for t in NINE}
            done42 = all(v["finished"] == 100 for v in s42.values())
            done0 = all(v["finished"] == 100 for v in s0.values())
            avg42 = round(sum(v["success"] for v in s42.values()) / 9, 2) if done42 else None
            avg0 = round(sum(v["success"] for v in s0.values()) / 9, 2) if done0 else None
            out["candidates"][name] = {
                "kind": "new row (nine tasks, one model, generated scenes)", "seed42": s42, "seed0": s0,
                "avg_seed42": avg42, "avg_seed0": avg0,
                "row2_joint9_e30": {"avg_seed42": round(sum(row2["s42"]) / 9, 2), "avg_seed0": round(sum(row2["s0"]) / 9, 2)},
                "other_lines": {"85.22": "self-reported one-model line", "86.67": "self-reported one-model line"},
                "choice": "report only (registered H-12 reading); its seed-0 row goes to the table, seed 42 to the appendix"}
            print(f"[w05] {name}: seed 42 avg {avg42}, seed 0 avg {avg0} (row 2: {out['candidates'][name]['row2_joint9_e30']})",
                  flush=True)
            continue
        s42 = count(folder, label, task)
        s0 = count("w05s0", label + "_s0", task)
        c = cur[task]
        if s42["finished"] < 100:
            choice = "pending (seed 42 not finished)"
        elif s42["success"] > c["s42"]:
            choice = f"ENTERS: replaces {c['model']} (seed 42 {s42['success']} > {c['s42']}); report its seed-0 number"
        else:
            choice = f"KEEP {c['model']} (seed 42 {s42['success']} <= {c['s42']}; a tie keeps the current model)"
        out["candidates"][name] = {"task": task, "seed42": s42, "seed0": s0, "current": c, "choice": choice}
        print(f"[w05] {name}: seed 42 {s42}, seed 0 {s0}; current {c}; {choice}", flush=True)
    # one choice per cell: the most seed-42 successes among the candidates that beat the current model; a tie between
    # candidates goes to the MAIN export (listed first in CANDIDATES), as rule 6
    out["cell_choice"] = {}
    for task in ("press_button", "observe_and_pickup"):
        best = None
        for name, (t, _, _) in CANDIDATES.items():
            c = out["candidates"].get(name)
            if t != task or not c or not c["choice"].startswith("ENTERS"):
                continue
            if best is None or c["seed42"]["success"] > out["candidates"][best]["seed42"]["success"]:
                best = name
        out["cell_choice"][task] = best or f"keep {cur[task]['model']}"
    print(f"[w05] cell choice: {out['cell_choice']}", flush=True)
    F.mkdir(parents=True, exist_ok=True)
    (F / "W05_REPORT.json").write_text(json.dumps(out, indent=1))


def cmd_gate_e3(run):
    task, folder, _ = CANDIDATES[f"{run}_e5"]
    e5, e3 = count(folder, f"{run}_e5", task), count(folder, f"{run}_e3", task)
    print(f"[w05] gate {run}: e3 {e3} vs e5 {e5} on seed 42", flush=True)
    if e3["finished"] == 100 and e5["finished"] == 100 and e3["success"] > e5["success"]:
        sys.exit(0)
    sys.exit(3)


if __name__ == "__main__":
    if sys.argv[1] == "report":
        cmd_report()
    elif sys.argv[1] == "gate-e3":
        cmd_gate_e3(sys.argv[2])
    else:
        raise SystemExit(__doc__)
