#!/usr/bin/env python3
"""Plan v23 check 32 (12-01, Opus; written before the seed-0 bank exists). The evaluation-seed-0 bank (official rule:
st_seed = 100000 x (1 + 0) = 100,000; the first 100 expert-feasible seeds; closed_loop/scenes_seed0_n100_<task>) must
not share a scene seed with: the official 50 demos of the task (seed.txt of the RMBench demo folder), any other scene
bank of this machine (seed 42 4.3M+, development banks 0.8M+ / 1.8-2.1M, ...), or any scene we generated (find-same
10M / 20M / 30M+, press_button 31M+: every generated seed is >= 10,000,000 by construction of the generators).
Rule (plan v23 prompt, part 4, item 3): overlapping seeds are dropped and the bank refilled further on; more than 10
overlapping -> stop and ask the user (exit 4). This script only reports and decides; it never edits a bank.
  python3 scripts/fullft/check32.py bank rearrange_blocks swap_T observe_and_pickup   (A40) -> outputs/fullft/CHECK32.json
      exit 0 = no overlap with anything checked here; 3 = 1-10 overlapping seeds (report; refill by hand); 4 = > 10
  python3 scripts/fullft/check32.py official [tasks...]   (5090: the official demos' seeds, read from seed.txt)
      -> outputs/fullft/CHECK32_OFFICIAL.json (per task: count, min, max, any >= 100,000)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

R = Path("/workspace/FastWAM-memory2")
O = R / "outputs/memory_v2"
F = R / "outputs/fullft"
NINE = ["put_back_block", "swap_blocks", "rearrange_blocks", "press_button", "blocks_ranking_try", "cover_blocks",
        "battery_try", "swap_T", "observe_and_pickup"]
GENERATED_FROM = 10_000_000


def official_seed_file(task):
    for base in (Path("/workspace/FastWAM/resources/RMBench/data/demo_clean"), O / "press/demo_clean",
                 Path("/workspace/FastWAM-memory2/resources/RMBench/data/demo_clean")):
        p = base / task / "aloha_agilex" / "seed.txt"
        if p.exists():
            return p
    return None


def official_seeds(task):
    p = official_seed_file(task)
    if p is None:
        return None, None
    return [int(x) for x in p.read_text().split() if x.strip().lstrip("-").isdigit()], str(p)


def bank_seeds(folder, task):
    rows = []
    folder = Path(folder)
    for f in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        try:
            v = json.loads(f.read_text())
        except Exception:                                                   # noqa: BLE001
            continue
        rows += (v.get("scenes") if isinstance(v, dict) else v) or []
    return sorted({int(s["seed"]) for s in rows if isinstance(s, dict) and s.get("task") == task and "seed" in s})


def bank(tasks, outname="CHECK32.json"):
    out, worst = {"run": "plan v23 check 32: the seed-0 bank against every other seed we know of", "tasks": {}}, 0
    for t in tasks:
        b = O / "closed_loop" / f"scenes_seed0_n100_{t}"
        s0 = bank_seeds(b, t)
        row = {"bank": str(b), "seeds": len(s0), "min": s0[0] if s0 else None, "max": s0[-1] if s0 else None}
        over = {}
        off, src = official_seeds(t)
        row["official_source"] = src or "seed.txt not on this machine (checked on the 5090: CHECK32_OFFICIAL.json)"
        if off is not None:
            over["official_demos"] = sorted(set(s0) & set(off))
            row["official"] = {"count": len(off), "max": max(off) if off else None}
        for other in sorted((O / "closed_loop").glob(f"scenes_*_{t}")):
            if other.resolve() == b.resolve():
                continue
            x = sorted(set(s0) & set(bank_seeds(other, t)))
            if x:
                over[other.name] = x
        over["generated (>= 10,000,000)"] = [s for s in s0 if s >= GENERATED_FROM]
        n = len({s for v in over.values() for s in v})
        row["overlap"] = {k: v for k, v in over.items() if v}
        row["overlapping_seeds"] = n
        row["first_seed_is_100000_or_more"] = bool(s0) and s0[0] >= 100_000
        out["tasks"][t] = row
        worst = max(worst, n)
        if len(s0) < 100:
            out.setdefault("incomplete", []).append(t)
    out["verdict"] = ("INCOMPLETE BANK" if out.get("incomplete") else "NO OVERLAP" if worst == 0 else
                      f"OVERLAP {worst} (<= 10: drop and refill)" if worst <= 10 else f"OVERLAP {worst} (> 10: ask the user)")
    (F / outname).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out)[:3000])
    print(f"CHECK 32: {out['verdict']}")
    return 1 if out.get("incomplete") else 0 if worst == 0 else 3 if worst <= 10 else 4


def official(tasks):
    out = {"run": "plan v23 check 32 (official demos' seeds, read on this machine)", "tasks": {}}
    for t in tasks or NINE:
        off, src = official_seeds(t)
        out["tasks"][t] = ({"source": None} if off is None else
                           {"source": src, "count": len(off), "min": min(off), "max": max(off),
                            "any_at_or_above_100000": any(s >= 100_000 for s in off)})
    (F / "CHECK32_OFFICIAL.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "bank":
        args = [a for a in sys.argv[2:] if not a.startswith("--out=")]
        outs = [a[6:] for a in sys.argv[2:] if a.startswith("--out=")]
        OUTNAME = outs[0] if outs else "CHECK32.json"       # 12-07 (plan v24 check 43): a second report file
        sys.exit(bank(args, OUTNAME))
    if cmd == "official":
        sys.exit(official(sys.argv[2:]))
    print(__doc__)
    sys.exit(2)
