#!/usr/bin/env python3
"""H-39 step one, scene check (12-17, Opus; registered table scripts/fullft/H39_RMBENCH_ALIGN_REGISTERED.txt, committed
before this). Zero compute, A40, CPU, read-only. Does our evaluation-seed-0 scene bank hold the SAME scenes as the
official Mem-0 checkpoint's released RMBench evaluation?
  official: scripts/fullft/h39_official_mem0_seeds.json -- the scene seeds of the official Mem-0 evaluation, read
            12-17 from its per-task logs (five tasks have logs: observe_and_pickup, put_back_block, rearrange_blocks,
            swap_T, swap_blocks); their rule is st_seed = 100000 * (1 + 0), the first 100 expert-feasible seeds
  ours:     outputs/memory_v2/closed_loop/scenes_seed0_n100_<task>/*.json (official_scenes.py, evaluation seed 0; the
            d19 / d24 / H-03 (a) evaluations ran on these), scenes ordered by ordinal
Reading (descriptive, not a verdict): per task, "IDENTICAL" when our 100 seeds equal the official 100 in order;
otherwise the first differing position and both seeds there. Every other bank folder of the task (scenes_*_<task>)
is listed with its count and first / last seed (the seed-42 banks should start at 4,300,000).
  python3 scripts/fullft/h39_seedcheck.py -> outputs/fullft/H39_SEEDS.json
"""
from __future__ import annotations

import json
import time
from pathlib import Path

R = Path("/workspace/FastWAM-memory2")
O = R / "outputs/memory_v2/closed_loop"
F = R / "outputs/fullft"
NINE = ["put_back_block", "swap_blocks", "rearrange_blocks", "press_button", "blocks_ranking_try", "cover_blocks",
        "battery_try", "swap_T", "observe_and_pickup"]


def bank(folder: Path, task: str):
    rows = []
    for f in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        if f.name.endswith((".contract.json", ".error.json")):
            continue
        try:
            v = json.loads(f.read_text())
        except Exception:                                                   # noqa: BLE001
            continue
        rows += [r for r in ((v.get("scenes") if isinstance(v, dict) else v) or [])
                 if isinstance(r, dict) and r.get("task") == task and "seed" in r]
    rows.sort(key=lambda r: (int(r.get("ordinal", 0)), int(r["seed"])))
    seen, out = set(), []
    for r in rows:
        if int(r["seed"]) not in seen:
            seen.add(int(r["seed"]))
            out.append(int(r["seed"]))
    instr = sorted({r.get("instruction", "") for r in rows})
    return out, instr


def main():
    official = json.loads((R / "scripts/fullft/h39_official_mem0_seeds.json").read_text())["seeds"]
    out = {"run": "H-39 step one: our evaluation-seed-0 banks against the official Mem-0 evaluation's scene seeds",
           "at": time.strftime("%F %T"), "tasks": {}}
    for t in NINE:
        ours, instr = bank(O / f"scenes_seed0_n100_{t}", t)
        row = {"ours_seed0": {"count": len(ours), "first": ours[0] if ours else None, "last": ours[-1] if ours else None,
                              "instructions": len(instr)}}
        if t in official:
            off = official[t]
            first_diff = next((i for i, (a, b) in enumerate(zip(ours, off)) if a != b), None)
            if first_diff is None and len(ours) >= len(off):
                row["vs_official"] = "IDENTICAL"
            else:
                i = first_diff if first_diff is not None else min(len(ours), len(off))
                row["vs_official"] = "DIFFERENT"
                row["first_difference"] = {"position": i, "ours": ours[i] if i < len(ours) else None,
                                           "official": off[i] if i < len(off) else None}
                row["shared_seeds"] = len(set(ours) & set(off))
        else:
            row["vs_official"] = "no official log for this task"
        others = {}
        for b in sorted(O.glob(f"scenes_*_{t}")):
            s, _ = bank(b, t)
            if s and b.name != f"scenes_seed0_n100_{t}":
                others[b.name] = {"count": len(s), "first": s[0], "last": s[-1]}
        row["other_banks"] = others
        out["tasks"][t] = row
        print(f"[h39] {t:20s} ours {len(ours):3d} seeds {row['ours_seed0']['first']}..{row['ours_seed0']['last']}  "
              f"{row['vs_official']}" + (f" at {row['first_difference']}" if "first_difference" in row else ""), flush=True)
        for name, v in others.items():
            print(f"[h39]   other bank {name}: {v['count']} seeds {v['first']}..{v['last']}", flush=True)
    F.mkdir(parents=True, exist_ok=True)
    (F / "H39_SEEDS.json").write_text(json.dumps(out, indent=1))
    print(f"[h39] -> {F / 'H39_SEEDS.json'}", flush=True)


if __name__ == "__main__":
    main()
