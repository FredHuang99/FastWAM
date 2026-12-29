"""E21 / paper Table 5 (frame-index test): what exactly happened in each failed swap episode? (12-30, descriptive,
CPU only, read-only; the writing chat's Q6 of MemWAM_AlignRequest_v1_20261230.md.)

E21 ran the clock arm ar2_clock_e30 on swap_blocks scenes 1-50 without a pause (A40, closed_loop/e21, untreated =
closed_loop/e5). e21_verdict.py classed the failures with press_gap.swap_case: "pressed after s3" = the press counter
rose after the third move, "kept moving" = no press after s3 and more block moves. That class does not say whether the
blocks were still swapped when the button went down, nor why the simulator then failed the episode. For each episode
this records, from executed_actions.jsonl (objects_after after every executed target) and result.json:
  s1 / s2 / s3 targets (as press_gap.swap_case), every press (target index where press_cnt rose), the blocks' resting
  trays at each press, whether they were swapped then (block1 in block2's start tray and vice versa), block moves after
  s3 (before the first press after s3, and in all), presses before s3, final press_cnt, executed targets / limit,
  termination, plus every scalar the snapshot logged at the first press after s3.
Refined class per failed episode:
  pressed before s3                     a press before the third move
  moved after s3, then pressed          >= 1 block move after s3 before the first press after s3
  pressed after s3, blocks swapped      first press after s3 with the blocks swapped and no move in between
  kept moving, no press                 no press after s3, >= 1 move after s3
  idle after s3, no press               no press after s3, no move after s3
  no s3                                 the three moves never completed (and no press)
Writes outputs/fullft/E21_PRESS_CHECK.json.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/e21_press_check.py
MWAM_R overrides the repo root (tests); MWAM_SEEDS="1,2,3" overrides the scene list (tests).
"""
from __future__ import annotations

import importlib.util
import json
import os
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = Path(os.environ.get("MWAM_R", "/workspace/FastWAM-memory2"))
O = R / "outputs/memory_v2/closed_loop"
F = R / "outputs/fullft"


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cls = module("cls", HERE.parent / "memory_v2" / "closed_loop_stages.py")
CLOCK = "ar2_clock_e30"
ARMS = {"untreated": ("e5", CLOCK), "a_ts1.5": ("e21", f"{CLOCK}_ts1.5"), "b_ts0.5": ("e21", f"{CLOCK}_ts0.5"),
        "c_clkoff": ("e21", f"{CLOCK}_clkoff"), "d_clkfreeze": ("e21", f"{CLOCK}_clkfreeze"),
        "e_clkflat": ("e21", f"{CLOCK}_clkflat")}


def seeds():
    if os.environ.get("MWAM_SEEDS"):
        return [int(x) for x in os.environ["MWAM_SEEDS"].split(",")]
    e1 = module("e1_verdict", HERE / "e1_verdict.py")
    return e1.seeds_of("swap_blocks", 50)


def loc(snap, b):
    if b not in snap:
        return None
    x, y, z = snap[b]["p"][:3]
    return cls.swap_location(x, y)


def episode(d: Path):
    res = json.loads((d / "result.json").read_text())
    out = {k: res.get(k) for k in ("success", "executed_targets", "target_limit", "termination", "truncated")}
    if not (d / "executed_actions.jsonl").exists():
        out["note"] = "no executed_actions.jsonl"
        return out
    snaps, counters = cls.read_rows(d / "executed_actions.jsonl")
    if len(snaps) < 2 or not snaps[0] or "block1" not in snaps[0]:
        out["note"] = "no block poses logged"
        return out
    ev, _ = cls.events(snaps, ["block1", "block2"], cls.swap_location)
    moves = [e for e in ev if e["to"] != "table"]
    start = {b: cls.swap_location(*snaps[0][b]["p"][:2]) for b in ("block1", "block2")}
    empty = next(iter(set(cls.TRAYS) - set(start.values())), None)
    s1 = next((e for e in moves if e["to"] == empty), None)
    s2 = s3 = None
    if s1:
        first, other = s1["block"], ("block2" if s1["block"] == "block1" else "block1")
        s2 = next((e for e in moves if e["t"] > s1["t"] and e["block"] == other and e["to"] == start[first]), None)
        if s2:
            s3 = next((e for e in moves if e["t"] > s2["t"] and e["block"] == first and e["to"] == start[other]), None)
    presses, best = [], 0
    for i, c in enumerate(counters):
        v = c.get("press_cnt") or 0
        if v > best:
            presses.append(i + 1)                                   # snaps[i + 1] is the state after target i + 1
            best = v
    swapped = lambda t: loc(snaps[t], "block1") == start["block2"] and loc(snaps[t], "block2") == start["block1"]  # noqa
    out.update({"start": start, "s1": s1 and s1["t"], "s2": s2 and s2["t"], "s3": s3 and s3["t"],
                "moves": [f"{e['block']}:{e['from']}->{e['to']}@{e['t']}" for e in moves],
                "presses": [{"t": t, "press_cnt": counters[t - 1].get("press_cnt"),
                             "block1": loc(snaps[t], "block1"), "block2": loc(snaps[t], "block2"),
                             "swapped": swapped(t)} for t in presses],
                "final_press_cnt": counters[-1].get("press_cnt") if counters else None,
                "final_swapped": swapped(len(snaps) - 1), "targets": len(counters)})
    s3t = s3["t"] if s3 else None
    before = [t for t in presses if s3t is None or t < s3t]
    after = [t for t in presses if s3t is not None and t > s3t]
    out["presses_before_s3"] = len(before)
    if s3t is not None:
        out["moves_after_s3"] = len([e for e in moves if e["t"] > s3t])
        if after:
            p = after[0]
            out["moves_s3_to_first_press"] = len([e for e in moves if s3t < e["t"] < p])
            out["targets_s3_to_first_press"] = p - s3t
            out["scalars_at_first_press_after_s3"] = {k: v for k, v in counters[p - 1].items()
                                                       if isinstance(v, (int, float, bool, str)) or v is None}
            out["swapped_at_first_press_after_s3"] = swapped(p)
    if res.get("success"):
        out["class"] = "success"
    elif before:
        out["class"] = "pressed before s3"
    elif s3t is None:
        out["class"] = "no s3"
    elif after:
        out["class"] = ("moved after s3, then pressed" if out["moves_s3_to_first_press"]
                        else "pressed after s3, blocks swapped")
    else:
        out["class"] = "kept moving, no press" if out["moves_after_s3"] else "idle after s3, no press"
    return out


def main():
    ss = seeds()
    report = {"seeds": ss, "arms": {}}
    for arm, (folder, label) in ARMS.items():
        eps = {}
        for s in ss or []:
            d = O / folder / label / "on" / "swap_blocks" / f"seed_{s}"
            if (d / "result.json").exists():
                eps[s] = episode(d)
        fails = [e for e in eps.values() if not e.get("success")]
        summ = {"label": f"{folder}/{label}", "finished": len(eps), "success": sum(bool(e.get("success")) for e in
                eps.values()), "classes": dict(Counter(e.get("class", "?") for e in eps.values())),
                "terminations_of_failures": dict(Counter(str(e.get("termination")) for e in fails)),
                "failed_at_target_limit": sum(e.get("executed_targets") == e.get("target_limit") for e in fails),
                "final_press_cnt_of_failures": dict(Counter(str(e.get("final_press_cnt")) for e in fails)),
                "final_swapped_of_failures": dict(Counter(str(e.get("final_swapped")) for e in fails)),
                "swapped_at_first_press_after_s3": dict(Counter(str(e.get("swapped_at_first_press_after_s3"))
                                                                for e in fails if "swapped_at_first_press_after_s3" in e)),
                "moves_after_s3_of_failures": dict(Counter(str(e.get("moves_after_s3")) for e in fails)),
                "presses_per_failure": dict(Counter(str(len(e.get("presses", []))) for e in fails)),
                "targets_s3_to_first_press": sorted(e["targets_s3_to_first_press"] for e in fails
                                                    if "targets_s3_to_first_press" in e)}
        report["arms"][arm] = {"summary": summ, "episodes": eps}
        print(f"{arm:12s} {summ['label']}: {summ['success']}/{summ['finished']}; classes {summ['classes']}")
        for k in ("terminations_of_failures", "failed_at_target_limit", "final_press_cnt_of_failures",
                  "final_swapped_of_failures", "swapped_at_first_press_after_s3", "moves_after_s3_of_failures",
                  "presses_per_failure"):
            print(f"    {k}: {summ[k]}")
        print(f"    targets s3 -> first press after s3: {summ['targets_s3_to_first_press']}")
    keys = sorted({k for a in report["arms"].values() for e in a["episodes"].values()
                   for k in e.get("scalars_at_first_press_after_s3", {})})
    report["scalar_keys_logged"] = keys
    print(f"scalars logged at a press: {keys}")
    F.mkdir(parents=True, exist_ok=True)
    (F / "E21_PRESS_CHECK.json").write_text(json.dumps(report, indent=1) + "\n")


if __name__ == "__main__":
    main()
