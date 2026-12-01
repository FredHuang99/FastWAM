"""12-01 (Opus): card 31 (press_cd, countdown) check before the switch to Fable. Read-only, CPU.

Question: in the closed loop, does the countdown the model reads match the simulator? Card 31 read NOT THE COMPARISON,
but its second button behaved unlike every other version (slope pressed-on-card 0.47, 36 under-presses; other versions
about 1 and <= 15), while the first button improved (59 -> 78 right). If the online countdown were computed wrongly on
button 2, the verdict would not be about "comparison".

Input: decisions.jsonl files under ROOT written by fullft/online.py with count_mode remaining and MWAM_LEDGER=oracle
(their "countdown" field: [frame, arm, kind, button, remaining, oracle] per press entry; added 12-01).
Per episode (its last decision, which holds every entry so far):
  * attribution: every oracle 'bottom' -- button from the end-effector x (what the countdown used) vs the simulator's
    own button (oracle); mismatches counted per oracle button
  * consistency: for each button b, remaining_k + k (k = 1, 2, ... its presses) must be one constant N_b (the told
    count) until remaining hits 0; a jump = a press counted on the wrong button or a count restarted
  * presses after remaining read 0, per button (the over-presses the model made while the record said "done")
Prints a summary and writes CD_CHECK.json next to ROOT (or --out).
    PYTHONPATH=src python scripts/fullft/cd_check.py <root> [--out file]
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


def last_record(path: Path):
    rec = None
    with path.open() as f:
        for line in f:
            line = line.strip()
            if line:
                rec = json.loads(line)
    return rec


def episode(rows):
    bottoms = [r for r in rows if r[2] == "bottom"]
    out = {"bottoms": len(bottoms), "mismatch": Counter(), "by_button": {}}
    for f, arm, kind, button, remaining, oracle in bottoms:
        if oracle is not None and int(button) != int(oracle):
            out["mismatch"][f"oracle {oracle} -> read {button}"] += 1
    for b in (1, 2):
        mine = [r for r in bottoms if r[3] == b]
        rem = [r[4] for r in mine]
        implied = [r + k + 1 for k, r in enumerate(rem) if r is not None and r > 0]
        after_zero = 0
        seen_zero = False
        for r in rem:
            if seen_zero:
                after_zero += 1
            if r == 0:
                seen_zero = True
        out["by_button"][b] = {"presses": len(mine), "remaining": rem, "implied_target": sorted(set(implied)),
                               "consistent": len(set(implied)) <= 1, "presses_after_zero": after_zero}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out")
    a = ap.parse_args()
    root = Path(a.root)
    eps = {}
    for p in sorted(root.rglob("decisions.jsonl")):
        rec = last_record(p)
        if rec and "countdown" in rec:
            eps[str(p.parent.relative_to(root))] = episode(rec["countdown"])
    if not eps:
        raise SystemExit(f"no decisions.jsonl with a countdown field under {root}")
    mism = Counter()
    for e in eps.values():
        mism.update(e["mismatch"])
    summary = {
        "episodes": len(eps),
        "oracle_bottoms": sum(e["bottoms"] for e in eps.values()),
        "attribution_mismatches": dict(mism),
        "inconsistent_countdown": {b: sum(not e["by_button"][b]["consistent"] for e in eps.values()) for b in (1, 2)},
        "presses_after_zero": {b: sum(e["by_button"][b]["presses_after_zero"] for e in eps.values()) for b in (1, 2)},
        "episodes_with_presses_after_zero": {b: sum(e["by_button"][b]["presses_after_zero"] > 0 for e in eps.values())
                                             for b in (1, 2)},
    }
    print(json.dumps(summary, indent=1))
    for k, e in eps.items():
        print(k, {b: (e["by_button"][b]["remaining"], e["by_button"][b]["implied_target"]) for b in (1, 2)},
              dict(e["mismatch"]))
    out = Path(a.out) if a.out else root / "CD_CHECK.json"
    out.write_text(json.dumps({"summary": summary, "episodes": {k: {**v, "mismatch": dict(v["mismatch"])}
                                                                for k, v in eps.items()}}, indent=1, default=str))
    print(f"CD CHECK written {out}")


if __name__ == "__main__":
    main()
