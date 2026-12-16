#!/usr/bin/env python3
"""H-39 step two (registered in scripts/fullft/H39_STEP2_REGISTERED.txt, ed8957c, before any episode): re-score the
seed-0 cells of swap_blocks / swap_T / observe_and_pickup on exactly the official Mem-0 scene list. Plain JSON, no
project imports, CPU.

  h39_step2.py bank     official seeds our seed-0 bank lacks -> closed_loop/scenes_seed0_offextra_<task>/<task>.json
                        (task, seed, ordinal = 0-based position in the official list, our bank's single instruction);
                        also writes outputs/fullft/H39_STEP2_BANK.json (missing / dropped seeds per task)
  h39_step2.py officialbank   (W-05, registered 9f967c9) the official list as one bank per task:
                        closed_loop/scenes_seed0_official_<task>/<task>.json = our bank's shared scenes + the extras,
                        ordinal = 0-based position in the official list (100 scenes, checked)
  h39_step2.py report   per cell: score on our bank (old) and on the official list (new) = shared seeds' existing
                        results + the new episodes (closed_loop/h39b, label <label>off); rows 3 / 1 / 2 recomputed
                        -> outputs/fullft/H39_STEP2.json
Paths can be redirected for tests with H39_ROOT (the repository root that holds outputs/ and scripts/).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("H39_ROOT", "/workspace/FastWAM-memory2"))
O = ROOT / "outputs/memory_v2/closed_loop"
F = ROOT / "outputs/fullft"
OFFICIAL = HERE / "h39_official_mem0_seeds.json"
TASKS = ["swap_blocks", "swap_T", "observe_and_pickup"]
# (task, original folder, original label, rows it fills) -- exactly as registered
CELLS = [("swap_blocks", "d24", "joint9_e30_s0", ["3", "1", "2"]),
         ("swap_T", "d24", "swapT_g400_e10_s0", ["3"]),
         ("swap_T", "d24", "joint9_e30_s50_s0", ["1", "2"]),
         ("observe_and_pickup", "d19", "obs_s1600_e10_s0", ["3"]),
         ("observe_and_pickup", "d24", "obs_arprop_e30_s0", ["1"]),
         ("observe_and_pickup", "d24", "joint9_e30_s0", ["2"])]
# seed-0 rows before step two (H39_STEP1_RESULT.md; DIAG_V24_D24.json; H-03 (a)); order of the paper's columns
ORDER = ["put_back_block", "swap_blocks", "battery_try", "cover_blocks", "rearrange_blocks", "blocks_ranking_try",
         "swap_T", "observe_and_pickup", "press_button"]
ROWS_OLD = {"3": [100, 100, 96, 99, 99, 99, 100, 92, 51],
            "1": [100, 100, 96, 99, 99, 99, 95, 17, 28],
            "2": [100, 100, 94, 95, 99, 99, 95, 20, 0]}
OTHERS_BEST = {"put_back_block": 100, "swap_blocks": 100, "battery_try": 91, "cover_blocks": 100, "rearrange_blocks": 100,
               "blocks_ranking_try": 100, "swap_T": 100, "observe_and_pickup": 44, "press_button": 93}


def official_seeds(task):
    return [int(s) for s in json.loads(OFFICIAL.read_text())["seeds"][task]]


def bank_rows(task):
    value = json.loads((O / f"scenes_seed0_n100_{task}" / f"{task}.json").read_text())
    rows = value.get("scenes") if isinstance(value, dict) else value
    return [r for r in rows if r.get("task") == task]


def results(folder, label, task):
    """seed -> 0/1 (result.json); seeds that ended in ERROR.json without a result -> 'error'."""
    out = {}
    root = O / folder / label / "on" / task
    if root.exists():
        for d in root.glob("seed_*"):
            try:
                seed = int(d.name[5:])
            except ValueError:
                continue
            if (d / "result.json").exists():
                try:
                    out[seed] = int(bool(json.loads((d / "result.json").read_text()).get("success")))
                except json.JSONDecodeError:
                    out[seed] = "error"
            elif (d / "ERROR.json").exists():
                out[seed] = "error"
    return out


def relation(ours, best):
    d = ours - best
    return "ahead" if d > 0 else "tie" if d == 0 else "within one" if d >= -1 else "behind"


def cmd_bank():
    summary = {"run": "H-39 step two bank (registered ed8957c)", "tasks": {}}
    for task in TASKS:
        off = official_seeds(task)
        rows = bank_rows(task)
        ours = [int(r["seed"]) for r in rows]
        instr = sorted({r["instruction"] for r in rows})
        if len(instr) != 1:
            raise SystemExit(f"{task}: our bank holds {len(instr)} instruction strings, the registration expects one")
        missing = [s for s in off if s not in set(ours)]
        dropped = [s for s in ours if s not in set(off)]
        scenes = [{"task": task, "seed": s, "ordinal": off.index(s), "instruction": instr[0], "environment": "robotwin",
                   "source": "official Mem-0 evaluation log seed missing from our seed-0 bank (H-39 step two)"}
                  for s in missing]
        out = O / f"scenes_seed0_offextra_{task}"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{task}.json").write_text(json.dumps({"scenes": scenes, "complete": True}, indent=1))
        summary["tasks"][task] = {"official": len(off), "ours": len(ours), "shared": len(off) - len(missing),
                                  "missing_official_seeds": missing, "dropped_our_seeds": dropped,
                                  "instruction": instr[0]}
        print(f"[h39b] {task:20s} official {len(off)} ours {len(ours)} shared {len(off) - len(missing)}; "
              f"to run {missing}; dropped {dropped}", flush=True)
    F.mkdir(parents=True, exist_ok=True)
    (F / "H39_STEP2_BANK.json").write_text(json.dumps(summary, indent=1))


def cmd_officialbank():
    for task in TASKS:
        off = official_seeds(task)
        ours = {int(r["seed"]): r for r in bank_rows(task)}
        extra_path = O / f"scenes_seed0_offextra_{task}" / f"{task}.json"
        extra = {int(r["seed"]): r for r in json.loads(extra_path.read_text())["scenes"]}
        rows = []
        for i, seed in enumerate(off):
            src = ours.get(seed) or extra.get(seed)
            if src is None:
                raise SystemExit(f"{task}: official seed {seed} is neither in our bank nor in the extras")
            row = {k: src[k] for k in ("task", "seed", "instruction", "episode_info", "environment") if k in src}
            row["ordinal"] = i
            rows.append(row)
        if len(rows) != 100 or len({r["seed"] for r in rows}) != 100:
            raise SystemExit(f"{task}: official bank has {len(rows)} scenes")
        out = O / f"scenes_seed0_official_{task}"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{task}.json").write_text(json.dumps({"scenes": rows, "complete": True,
                                                       "source": "official Mem-0 evaluation log seeds (W-05)"}, indent=1))
        print(f"[w05] {task:20s} official bank: 100 scenes, {sum(1 for r in rows if r['seed'] in ours)} from our bank, "
              f"{sum(1 for r in rows if r['seed'] not in ours)} extras -> {out}", flush=True)


def cmd_report():
    out = {"run": "H-39 step two (registered ed8957c): seed-0 cells re-scored on the official Mem-0 scene list",
           "cells": [], "rows": {}, "notes": []}
    new_cells = {}
    for task, folder, label, rows in CELLS:
        off = official_seeds(task)
        ours = [int(r["seed"]) for r in bank_rows(task)]
        old = results(folder, label, task)
        new = results("h39b", label + "off", task)
        old_score = sum(old.get(s, 0) for s in ours if old.get(s) != "error")
        combined, problems = {}, []
        for s in off:
            v = old.get(s) if s in set(ours) else new.get(s)
            if v is None:
                problems.append({"seed": s, "what": "no result (not run yet or lost)"})
            elif v == "error":
                problems.append({"seed": s, "what": "ERROR (scene could not run)"})
            else:
                combined[s] = v
        cell = {"task": task, "label": label, "folder": folder, "rows": rows,
                "old_on_our_bank": {"success": old_score, "scenes": sum(1 for s in ours if s in old)},
                "new_on_official_list": {"success": sum(combined.values()), "scenes": len(combined)},
                "new_episodes": {str(s): new.get(s) for s in off if s not in set(ours)},
                "problems": problems}
        out["cells"].append(cell)
        for r in rows:
            new_cells[(r, task)] = (sum(combined.values()), len(combined))
        if problems:
            out["notes"].append(f"{task} {label}: {len(problems)} official scenes without a result -> registered items 4/5: "
                                "report over the scenes that ran, tell the user")
        print(f"[h39b] {task:20s} {label:22s} rows {','.join(rows)}: our bank {cell['old_on_our_bank']['success']}/"
              f"{cell['old_on_our_bank']['scenes']} -> official list {cell['new_on_official_list']['success']}/"
              f"{len(combined)}; problems {len(problems)}", flush=True)
    for r, old_row in ROWS_OLD.items():
        row = list(old_row)
        scenes = [100] * len(ORDER)
        for i, t in enumerate(ORDER):
            if (r, t) in new_cells:
                k, n = new_cells[(r, t)]
                row[i] = round(100 * k / n) if n else None
                scenes[i] = n
        complete = all(v is not None for v in row)
        avg = round(sum(row) / len(row), 2) if complete else None
        out["rows"][r] = {"old": old_row, "old_avg": round(sum(old_row) / len(old_row), 2), "new": row, "new_avg": avg,
                          "scenes_per_cell": scenes, "order": ORDER}
        print(f"[h39b] row {r}: old {old_row} = {out['rows'][r]['old_avg']} -> new {row} = {avg}", flush=True)
    r3 = out["rows"]["3"]
    flips = [{"task": t, "old": relation(o, OTHERS_BEST[t]), "new": relation(n, OTHERS_BEST[t])}
             for t, o, n in zip(ORDER, r3["old"], r3["new"]) if n is not None
             and relation(o, OTHERS_BEST[t]) != relation(n, OTHERS_BEST[t])]
    moved = (abs(r3["new_avg"] - r3["old_avg"]) if r3["new_avg"] is not None else None)
    out["fablequeue"] = {"relation_flips_row3": flips, "row3_avg_move": moved,
                         "write": bool(flips) or (moved is not None and moved >= 3)}
    if out["rows"]["1"]["new_avg"] is not None and r3["new_avg"] is not None:
        out["row3_minus_row1"] = round(r3["new_avg"] - out["rows"]["1"]["new_avg"], 2)
    F.mkdir(parents=True, exist_ok=True)
    (F / "H39_STEP2.json").write_text(json.dumps(out, indent=1))
    print(f"[h39b] FableQueue: {out['fablequeue']} -> {F / 'H39_STEP2.json'}", flush=True)


if __name__ == "__main__":
    {"bank": cmd_bank, "officialbank": cmd_officialbank, "report": cmd_report}[sys.argv[1]]()
