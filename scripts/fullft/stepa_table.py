"""Plan v21 6.7 'learns fast' step A table (12-06 22:4x, Opus). Read-only, CPU, descriptive (not a verdict, no
registered reading). It gathers what is already on the A40 so the table can be filled by hand afterwards:

1) inventory: every closed_loop/<folder>/<label>/on/<task> with episodes on the official seed-42 bank (scenes 1-100 =
   deed_verdict.seeds(task)) for the seven RMBench tasks below and labels ending _e5 / _e10 / _e20 / _e30 / _e45 /
   _e60 / _e90, with or without a test-time suffix (card 18's _off / _freeze1 / _addmove, _x16 ...): finished scenes
   among 1-100 (and among 1-50) and successes. Every folder is listed as it is (r2 = noise-salted second pass,
   diagnostic folders included); which row goes into the table is decided afterwards and written next to it.
2) stages, for the 10- and 20-epoch labels found in 1):
   swap_blocks / put_back_block: the furthest stage and the memory decision (closed_loop_stages.analyse_swap /
   analyse_put_back, the same reading as b4_stages.py: swap = the second move after s1, other block = right;
   put_back = the choice after the centre, True = its original mat);
   rearrange_blocks: rearr_split.classify classes (the same reading as v20_verdict.rearr_classes).
Writes outputs/fullft/STEPA_TABLE.json.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/stepa_table.py
"""
from __future__ import annotations

import importlib.util
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = Path("/workspace/FastWAM-memory2")
O = R / "outputs/memory_v2/closed_loop"
F = R / "outputs/fullft"
TASKS = ["swap_blocks", "put_back_block", "cover_blocks", "rearrange_blocks", "battery_try", "blocks_ranking_try",
         "swap_T"]
EPOCH = re.compile(r"_e(5|10|20|30|45|60|90)(_[A-Za-z0-9]+)*$")   # test-time variants too (_off, _freeze1, _x16 ...)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    dv = module("deed_verdict", HERE / "deed_verdict.py")
    cls = module("closed_loop_stages", R / "scripts/memory_v2/closed_loop_stages.py")
    split = module("rearr_split", HERE / "rearr_split.py")
    inv, stages = {}, {}
    for task in TASKS:
        bank = [int(x) for x in (dv.seeds(task) or [])]
        if not bank:
            print(f"{task}: no seed-42 bank here, skipped")
            continue
        want = set(bank)
        for root in sorted(O.glob(f"*/*/on/{task}")):
            folder, label = root.parts[-4], root.parts[-3]
            if not EPOCH.search(label):
                continue
            first50 = set(bank[:50])
            done, ok, done50, ok50, eps = 0, 0, 0, 0, []
            for d in root.glob("seed_*"):
                if not d.name[5:].isdigit() or int(d.name[5:]) not in want:
                    continue
                res = d / "result.json"
                if not res.exists():
                    continue
                done += 1
                s = int(bool(json.loads(res.read_text()).get("success")))
                ok += s
                if int(d.name[5:]) in first50:
                    done50 += 1
                    ok50 += s
                eps.append((d, s))
            if not done:
                continue
            k = f"{task}|{label}|{folder}"
            inv[k] = {"scenes_1_100": done, "success": ok, "scenes_1_50": done50, "success_1_50": ok50}
            if not re.search(r"_e(10|20)$", label) or task not in ("swap_blocks", "put_back_block", "rearrange_blocks"):
                continue
            furthest, choice, classes = Counter(), Counter(), Counter()
            for d, s in eps:
                act = d / "executed_actions.jsonl"
                if not act.exists():
                    furthest["no log"] += 1
                    continue
                if task == "rearrange_blocks":
                    rows = [json.loads(x) for x in act.read_text().splitlines() if x.strip()]
                    if rows:
                        c, _ = split.classify(rows, bool(s))
                        classes[c] += 1
                    continue
                snaps, counters = cls.read_rows(act)
                if not snaps:
                    furthest["no log"] += 1
                    continue
                r = cls.analyse_swap(snaps, counters) if task == "swap_blocks" else cls.analyse_put_back(snaps, counters)
                furthest[r["furthest"]] += 1
                choice[str(r.get("second_move" if task == "swap_blocks" else "choice_correct"))] += 1
            stages[k] = ({"episodes": len(eps), "success": ok, "classes": dict(classes.most_common())}
                         if task == "rearrange_blocks" else
                         {"episodes": len(eps), "success": ok, "furthest": dict(furthest.most_common()),
                          "memory_decision": dict(choice.most_common())})
            print(f"stages {k}: {stages[k]}")
    for k in sorted(inv):
        print(f"{k}: {inv[k]['success']}/{inv[k]['scenes_1_100']}")
    out = {"note": "plan v21 6.7 step A, descriptive; scenes = official seed-42 bank 1-100, mode on",
           "inventory": inv, "stages": stages}
    (F / "STEPA_TABLE.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(f"STEPA TABLE: {len(inv)} rows, {len(stages)} stage rows -> outputs/fullft/STEPA_TABLE.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
