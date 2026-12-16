#!/usr/bin/env python3
"""12-17 W-11 (writer request; zero compute, read-only): how many of our press_button successes rest on the corner of
RMBench 7d1cdfc's check that the 11-30 fix (5d8601c) removed.

The corner (envs/press_button.py at 7d1cdfc, check_success): after reading the flags, every check "springs" the three
buttons back; the check button's target is computed from BUTTON 1's joint (min(0, button1 + 0.002)), not its own. So
while button 1 is held down (joint < -0.007), the check button is pushed to button1 + 0.002 < -0.005 = "pressed", the
next check sets its flag, and if both counts are already complete the episode succeeds without the check button
having been pressed by the robot. 5d8601c resets the check button from its own joint.

Per successful episode, the LAST executed_actions.jsonl row (objects_after = the state at the success; the official
loop returns from take_action as soon as check_success holds):
  corner   : button 1 pressed (joint < -0.005) AND the check button's joint within 2e-4 of button1 + 0.002
             (forced, not pressed by contact) -> the success came through the corner;
  genuine  : otherwise (the check button pressed with button 1 released, or not forced);
  unknown  : no executed_actions.jsonl / no button joints logged.
Also reported per success: both arms' end-effector xy distance to the check button and to button 1 at that row, and
any contact pair whose names mention "button". Episodes counted over closed_loop/*/<label>/on/press_button.
  python3 scripts/fullft/press_corner_audit.py [labels ...]   -> outputs/fullft/PRESS_CORNER_AUDIT.json
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

R = Path("/workspace/FastWAM-memory2")
O = R / "outputs/memory_v2/closed_loop"
LABELS = ["press_g400_s18_e10", "press_g400_s18_e10_s0", "press_fast_long_e90", "press_fast_long_e90_s0",
          "press_g400_e10", "press_g400_e10_s0", "press_g1600_e5", "press_g1600_e5_s0", "press_g1600_e3",
          "press_g1600_e3_s0"]


def last_row(path: Path):
    last = None
    with path.open("rb") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - 2_000_000))
        tail = f.read().decode("utf-8", errors="replace").splitlines()
    for line in reversed(tail):
        line = line.strip()
        if line.startswith("{"):
            try:
                last = json.loads(line)
                break
            except json.JSONDecodeError:
                continue
    return last


def xy(p):
    return [float(p[0]), float(p[1])] if p and len(p) >= 2 else None


def dist(a, b):
    return round(math.dist(a, b), 4) if a and b else None


def classify(row: dict) -> dict:
    o = row.get("objects_after") or {}
    b1, chk = o.get("button1") or {}, o.get("check_button") or {}
    j1, jc = b1.get("joint"), chk.get("joint")
    out = {"button1_joint": j1, "button2_joint": (o.get("button2") or {}).get("joint"), "check_joint": jc,
           "counts": [o.get("press_cnt_1"), o.get("press_cnt_2"), o.get("press_cnt_check_button")],
           "cards": [o.get("card_id_1"), o.get("card_id_2")], "flag_check": o.get("press_flag_check_button")}
    ee = row.get("ee_after") or {}
    pc, p1 = xy(chk.get("p")), xy(b1.get("p"))
    out["ee_to_check_xy"] = {s: dist(xy(ee.get(s)), pc) for s in ("left", "right")}
    out["ee_to_button1_xy"] = {s: dist(xy(ee.get(s)), p1) for s in ("left", "right")}
    pairs = ((row.get("contacts") or {}).get("pairs") or [])
    out["button_contacts"] = sorted({f"{p.get('a', p.get('a_name', '?'))}|{p.get('b', p.get('b_name', '?'))}"
                                     for p in pairs if "button" in json.dumps(p).lower()})[:10]
    if j1 is None or jc is None:
        out["class"] = "unknown"
    elif j1 < -0.005 and abs(jc - (j1 + 0.002)) < 2e-4:
        out["class"] = "corner"
    else:
        out["class"] = "genuine"
    return out


def main():
    labels = sys.argv[1:] or LABELS
    res = {"what": "W-11: press_button successes through 7d1cdfc's check-button corner (read-only)", "runs": {}}
    for label in labels:
        for root in sorted(O.glob(f"*/{label}/on/press_button")):
            folder = root.parents[2].name
            row = {"successes": 0, "episodes": 0, "corner": [], "genuine": 0, "unknown": [], "detail": {}}
            for d in sorted(root.glob("seed_*")):
                rj = d / "result.json"
                if not rj.exists():
                    continue
                try:
                    r = json.loads(rj.read_text())
                except json.JSONDecodeError:
                    continue
                row["episodes"] += 1
                if not r.get("success"):
                    continue
                row["successes"] += 1
                ea = d / "executed_actions.jsonl"
                c = classify(last_row(ea)) if ea.exists() else {"class": "unknown", "why": "no executed_actions.jsonl"}
                seed = d.name[5:]
                row["detail"][seed] = c
                if c["class"] == "corner":
                    row["corner"].append(seed)
                elif c["class"] == "genuine":
                    row["genuine"] += 1
                else:
                    row["unknown"].append(seed)
            res["runs"][f"{folder}:{label}"] = row
            print(f"[corner] {folder}:{label}: episodes {row['episodes']}, successes {row['successes']}, corner "
                  f"{len(row['corner'])} {row['corner'][:12]}, genuine {row['genuine']}, unknown {len(row['unknown'])}",
                  flush=True)
    out = R / "outputs/fullft/PRESS_CORNER_AUDIT.json"
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(f"[corner] -> {out}", flush=True)


if __name__ == "__main__":
    main()
