"""v7 item 9 (12-28, Opus; writing chat's request project_docs/claude/MemWAM_Fig1_OpusRequest_v7_20261226.md, user 12-28
13:42 "v7我同意你去执行"): the two cells the pause table lacks -- the event (body-record) model of E22a, ar2_prop_e30 (three
frames + record, write rule with the 4-frame delay, put_back + swap joint training; the checkpoint E22a used), on
swap_blocks, pause 256 frames, (a) pause shown to the policy (recorded into memory, '_vis', --stress
event:pause:256:history) and (b) pause executed but not shown ('_hid2', :hidden -- the arm E22a's hidden re-run uses).
Scenes 1-50 of the seed-42 swap bank, E1's injection point, the A100 (where every other E22a cell ran).

DESCRIPTIVE ONLY, written before any of these episodes exists. Nothing is re-judged: E22a's registered verdict for swap
(INDEX MATTERS AT 256, E22A_VERDICT_HID2.json) is read at the ledger's LARGEST level (1024), so these 256 cells cannot
change it. The numbers use E22a's own arithmetic (e22_verdict.pause_cell with the hid2 suffix):
  successes /50 per arm; failure classes per arm (e5_verdict classes: pressed before s3 / stopped before s3 / ...);
  valid pairs, vis-only, hid-only, Delta, sign-test p (as E22a prints them, no state word is attached here);
  the share of the model's memory entries that fall inside the pause at the first decision after it (vis arm;
  e5b_verdict.clock_share), mean / min / max over the episodes that have it (the request expects 0 for this model).
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/e22v7_report.py   -> outputs/fullft/E22V7_CELLS.json
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    v = module("e22_verdict", "e22_verdict.py")
    v.HID = "hid2"
    seeds = v.e1.seeds_of("swap_blocks", 50)
    cell = v.pause_cell(v.LEDGER, "swap_blocks", 256, seeds)
    cell.pop("state", None)                     # descriptive: no state word
    folder, lv, lh = v.where(v.LEDGER, 256)
    shares = [x for x in (v.e5b.clock_share(folder / lv / "on" / "swap_blocks" / f"seed_{s}") for s in seeds) if x is not None]
    succ = {}
    for arm, lab in (("vis", lv), ("hid2", lh)):
        eps = {s: v.e1.episode(folder, lab, "swap_blocks", s) for s in seeds}
        succ[arm] = {"finished": sum(1 for e in eps.values() if e), "success": sum(1 for e in eps.values() if e and e["success"])}
    out = {"what": "E22a ledger (ar2_prop_e30) swap_blocks pause 256, scenes 1-50, A100; descriptive (v7 item 9)",
           "labels": {"vis": lv, "hid2": lh}, "arms": succ, "cell": cell,
           "share_in_pause_first_decision_vis": {"episodes": len(shares), "mean": (sum(shares) / len(shares)) if shares else None,
                                                  "min": min(shares) if shares else None, "max": max(shares) if shares else None}}
    print(json.dumps(out, indent=1))
    (F / "E22V7_CELLS.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
