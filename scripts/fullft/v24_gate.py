#!/usr/bin/env python3
"""Plan v24 decision tree (v24b part 5 section 4) as go tests for the new H200 (12-07, Opus; written before any of the
results it reads exists). Exit 0 = open, 1 = closed. Parses the A40 JSONs with json (never grep), through
v22_gate.a40_json (local file on the A40, else the results-a40 branch, refreshed at most every 10 minutes).

  g400_20   press_g400_20 (tonight-doc 1.1; decision tree row 1): on the same 100 official scenes press_g400 e10
            succeeds in at least 10 more scenes than press_g400 e5 (V22_DESC_C40E10VSE5.json, both arms finished 100)
  rank_g200 card 47R (v24 upper 4.2; v24b decision tree): open unless card 46's ranking reads CO-TRAINING HELPS
            RANKING with >= 98 (V23_C46.json "ranking"); 96-97, UNCERTAIN (its extension runs meanwhile) and NO HELP open
            it; closed while card 46 has no ranking verdict (WAIT)
  c49       card 49 on the H100 (v24 upper 4.3; v24b decision tree, diagnostic 22): open when the A40's DIAG22.json says
            card49_condition true (the angle read from the record through diagnostic 5(d)'s map: median < 3 deg and
            below the models' own) and has at least 50 measured blocks
  python3 scripts/fullft/v24_gate.py <gate> [--why]
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("v22_gate", HERE / "v22_gate.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def g400_20():
    j = g.a40_json("V22_DESC_C40E10VSE5.json")
    if not j:
        return False, "V22_DESC_C40E10VSE5.json not there"
    row = (j.get("items") or {}).get("v23:press_g400_e10") or {}
    c = row.get("against_reference") or {}
    if row.get("finished", 0) < 100 or c.get("scenes", 0) < 100:
        return False, f"not complete: e10 finished {row.get('finished')}, paired scenes {c.get('scenes')}"
    gain = c["new"] - c["ref"]
    return gain >= 10, f"press_g400 e10 {c['new']} vs e5 {c['ref']} on {c['scenes']} scenes (gain {gain}; line 10)"


def rank_g200():
    j = g.a40_json("V23_C46.json")
    if not j:
        return False, "V23_C46.json not there"
    rk = j.get("ranking") or j.get("blocks_ranking_try") or {}
    word = str(rk.get("verdict") or "")
    main = rk.get("main") or {}
    if not word or word.startswith("WAIT") or not main.get("scenes"):
        return False, f"card 46 ranking has no verdict yet ({word or 'none'})"
    succ = main.get("new")
    fin = g.final(word)
    ok = not (fin == "CO-TRAINING HELPS RANKING" and succ is not None and succ >= 98)
    return ok, f"card 46 ranking: {word}; success {succ} (closed only for HELPS with >= 98)"


def c49():
    j = g.a40_json("DIAG22.json")
    if not j:
        return False, "DIAG22.json not there"
    a = ((j.get("summary") or {}).get("all_blocks") or {})
    if a.get("measured", 0) < 50:
        return False, f"diagnostic 22 not complete ({j.get('verdict')})"
    return bool(j.get("card49_condition")), (f"diagnostic 22: yi median {(a.get('yi_record_map') or {}).get('median')} "
                                              f"deg, jia (yaw) {(a.get('jia_yaw') or {}).get('median')} deg")


def j47t_s18():
    """12-10 (Opus; new H200 fallback swapT_g400_s18): open only when card 47T's MAIN reads COVERAGE HELPS SWAP-T
    (final word, after the pre-set extension if it ran); closed while WAIT / UNCERTAIN / NOT COVERAGE-LIMITED."""
    j = g.a40_json("V24_C47T.json")
    if not j:
        return False, "V24_C47T.json not there"
    word = str((j.get("main") or {}).get("verdict") or "")
    return g.final(word) == "COVERAGE HELPS SWAP-T", f"card 47T MAIN: {word or 'none'}"


def c44_s18():
    """12-10 (Opus; new H200 fallback ar_joint4_s18 = card 44's registered seed extension): open only when
    V23_C44.json's seed_extension says DUE for at least one MAIN task (plan v21 5.5 item 6 via v21_verdict)."""
    j = g.a40_json("V23_C44.json")
    if not j:
        return False, "V23_C44.json not there"
    se = j.get("seed_extension") or {}
    due = [k for k, v in se.items() if str(v).startswith("DUE")]
    return bool(due), f"card 44 seed extension: {se or 'none'}"


GATES = {"g400_20": g400_20, "rank_g200": rank_g200, "c49": c49, "j47t_s18": j47t_s18, "c44_s18": c44_s18}

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name not in GATES:
        print(__doc__)
        sys.exit(2)
    ok, why = GATES[name]()
    if "--why" in sys.argv:
        print(f"v24_gate {name}: {'OPEN' if ok else 'closed'} ({why})")
    sys.exit(0 if ok else 1)
