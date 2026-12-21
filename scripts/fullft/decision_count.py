"""E-24 / H-04: the decision-count table (12-21 17:2x, Opus; Fable v35 item A1, user 16:57). DEFINITIONS COMMITTED
BEFORE ANY COUNT OF THIS TABLE IS READ (the commit time counts). An after-the-fact check, not a prediction made before
the joint trainings: the joint-training results it is set beside were all out before it was written.

What is counted: in each of the 50 official demos of each of the nine RMBench tasks, how many times the scripted
expert takes a MEMORY-DEPENDENT DECISION of each type. A decision is memory-dependent when the next sub-goal is not
fixed by the current frame and the whole-task instruction (the only text our model sees) but by something earlier
in the episode. The type is WHAT must be recalled:

  S   stage       whether a one-off step of one's own has already been done (its effect is no longer visible), so the
                  episode moves to the next stage -- e.g. "the button has been pressed: now put the block back"
  C   count       how many times one's own repeated action has been done (stop at N)
  E   trial       which alternatives have been tried (and failed), so the next one is chosen
  VL  seen place  where something was earlier: put an object at a location seen before and unmarked now
  VI  seen id     which of several now-alike candidates is the one seen / identified earlier

Assignment per task, read from the task scripts (RMBench envs/<task>.py play_once) and the whole-task instructions
(description/task_instruction/<task>.json seen[0]) -- fixed here:
  put_back_block      S 1 (after the press, put the block back; the button springs back)
                      VL 1 (the block's original mat, one of four)
  rearrange_blocks    S 1 (after the press, move the other block; never press again: check_success fails at 2)
                      VI 1 ("the one that started on a mat": after step 1 both blocks sit on mats)
  swap_blocks         S 3 (which block to move at moves 2 and 3 -- the table always shows two blocks in two of three
                      trays -- and, after move 3, that the swap is done: press)
  cover_blocks        VI 2 (uncover in the order red, green, blue: the 1st and 2nd uncovering choose among >= 2 closed
                      lids by the colour seen before covering; the 3rd lid is the last closed one)
  battery_try         E (tries - 1) (the combinations are tried in a fixed order [00, 10, 11, 01] until the needle
                      shows the right one; each later try depends on which ones were tried)
  blocks_ranking_try  E (swaps) (press; if the ranking is wrong, the next swap of a fixed sequence of five; each swap
                      depends on how many were done)
  press_button        C (N1 + N2) (after every press of the left / middle button: press again or move on)
  swap_T              VL 2 (each arm puts its T at the other T's original pose; both spots are empty and unmarked
                      once both T blocks are lifted; a fine pose, position and orientation)
  observe_and_pickup  VI 1 (the first gripper closing: the object seen on the shelf, hidden behind the screen)
Not counted: choices fixed by the current frame (e.g. swap_blocks' first move, lids placed left to right, the empty
tray as a destination), and the per-step motion itself.

Per-demo numbers from the demos' own proprioceptive events (fullft.events.detect, rule A, as events_stats.py writes the
events files; arm 0 = left, 1 = right), with the structural parts of the assignment where rule A cannot see them:
  put_back_block      S = left 'bottom' (presses); VL = right 'open' after the first left 'bottom' (capped at 1)
  rearrange_blocks    S = left 'bottom'; VI = 1 if a right 'close' follows the first left 'bottom'
  swap_blocks         S = ('open' count - 1) + 1 (the final press ends the episode with no rise: rule A never confirms
                      it; it is in every expert demo by the script)
  cover_blocks        VI = max(0, min(opens - 3, 3) - 1) (3 lid placements, then the uncoverings)
  battery_try         E = max(0, opens - 2) (first try = 2 put-downs; each later try flips one battery = 1 put-down)
  blocks_ranking_try  E = opens // 3 (each swap = 3 put-downs); presses (left 'bottom') reported beside it
  press_button        C = left 'bottom' (the confirm press ends the episode with no rise and is not counted)
  swap_T              VL = left 'open' + right 'open'
  observe_and_pickup  VI = 1 if any 'close'
Reported per task and type: min / median / max / sum over the demos, the raw event counts beside them, and the number
of demos whose numbers differ from the script's assignment (a check of the reading, not a gate).

Second table (H-04's): for each joint training already run, the decisions of each type its PARTNER tasks supply
(sum over the partner tasks' 50 demos), per member task:
  d1 / ar_2task    put_back_block, swap_blocks
  rearr_joint3     put_back_block, swap_blocks, rearrange_blocks
  swapT_joint3     put_back_block, swap_blocks, swap_T
  joint4           put_back_block, swap_blocks, rearrange_blocks, swap_T
  joint4p          put_back_block, swap_blocks, rearrange_blocks, press_button
  rank_joint4      put_back_block, swap_blocks, rearrange_blocks, blocks_ranking_try
  joint9 / joint9g all nine
Registered reading (skeleton H-04, unchanged): rearrange's and swap_T's key decisions <= 2 per demo, put_back and swap
supply the same types, press_button's "count to N and stop" (C) no other task has -> the P3 statement holds; otherwise
the statement is changed to what the table shows. The success numbers set beside it (single vs joint, cover and ranking
included) are copied from the registered verdict files with their sources; nothing is re-judged.

  CPU, the 5090 (the official demos are there):
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/decision_count.py   -> outputs/fullft/DECISION_COUNT.json
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
OUT = Path("/workspace/FastWAM-memory2/outputs/fullft")
TYPES = ("S", "C", "E", "VL", "VI")
SCRIPT = {"put_back_block": {"S": 1, "VL": 1}, "rearrange_blocks": {"S": 1, "VI": 1}, "swap_blocks": {"S": 3},
          "cover_blocks": {"VI": 2}, "battery_try": {"E": None}, "blocks_ranking_try": {"E": None},
          "press_button": {"C": None}, "swap_T": {"VL": 2}, "observe_and_pickup": {"VI": 1}}
COMBOS = {"d1 / ar_2task": ["put_back_block", "swap_blocks"],
          "rearr_joint3": ["put_back_block", "swap_blocks", "rearrange_blocks"],
          "swapT_joint3": ["put_back_block", "swap_blocks", "swap_T"],
          "joint4": ["put_back_block", "swap_blocks", "rearrange_blocks", "swap_T"],
          "joint4p": ["put_back_block", "swap_blocks", "rearrange_blocks", "press_button"],
          "rank_joint4": ["put_back_block", "swap_blocks", "rearrange_blocks", "blocks_ranking_try"],
          "joint9 / joint9g": list(SCRIPT)}


def count(task, evs):
    """(decisions by type, raw event counts) for one demo, by the rules in the module docstring."""
    def n(kind, arm=None, after=-1):
        return sum(1 for e in evs if e["kind"] == kind and (arm is None or int(e["arm"]) == arm) and int(e["frame"]) > after)
    raw = {"bottom_L": n("bottom", 0), "bottom_R": n("bottom", 1), "open_L": n("open", 0), "open_R": n("open", 1),
           "close": n("close")}
    opens = raw["open_L"] + raw["open_R"]
    first_press = min((int(e["frame"]) for e in evs if e["kind"] == "bottom" and int(e["arm"]) == 0), default=None)
    d = {}
    if task == "put_back_block":
        d["S"] = raw["bottom_L"]
        d["VL"] = min(1, n("open", 1, first_press)) if first_press is not None else 0
    elif task == "rearrange_blocks":
        d["S"] = raw["bottom_L"]
        d["VI"] = 1 if first_press is not None and n("close", 1, first_press) > 0 else 0
    elif task == "swap_blocks":
        d["S"] = max(0, opens - 1) + 1
    elif task == "cover_blocks":
        d["VI"] = max(0, min(opens - 3, 3) - 1)
    elif task == "battery_try":
        d["E"] = max(0, opens - 2)
    elif task == "blocks_ranking_try":
        d["E"] = opens // 3
        raw["presses"] = raw["bottom_L"]
    elif task == "press_button":
        d["C"] = raw["bottom_L"]
    elif task == "swap_T":
        d["VL"] = raw["open_L"] + raw["open_R"]
    elif task == "observe_and_pickup":
        d["VI"] = 1 if raw["close"] > 0 else 0
    return d, raw


def main():
    import events_stats as es
    from fastwam.fullft.events import EventRule, detect
    rep = {"run": "E-24 / H-04 decision-count table (described; after-the-fact check)", "types": TYPES, "tasks": {}}
    per_task_sum = {}
    for task, script in SCRIPT.items():
        files = es.demo_files(task)
        rows, raws = [], []
        for f in files:
            g, pos = es.read_demo(f)
            d, raw = count(task, detect(g, pos, EventRule()))
            rows.append(d); raws.append(raw)
        summ = {}
        for t in TYPES:
            v = [r.get(t, 0) for r in rows]
            if any(v) or t in script:
                summ[t] = {"min": min(v), "median": statistics.median(v), "max": max(v), "sum": sum(v)} if v else None
        rsum = {k: {"min": min(r[k] for r in raws), "median": statistics.median(r[k] for r in raws), "max": max(r[k] for r in raws)}
                for k in (raws[0] if raws else {})}
        off = sum(1 for r in rows if any(script[t] is not None and r.get(t, 0) != script[t] for t in script))
        per_task_sum[task] = {t: (summ[t]["sum"] if summ.get(t) else 0) for t in TYPES}
        rep["tasks"][task] = {"demos": len(rows), "decisions_per_demo": summ, "raw_events_per_demo": rsum,
                              "demos_off_script": off, "script": script}
        print(f"{task:20s} demos {len(rows):3d} {json.dumps(summ)} off-script {off}", flush=True)
    rep["partners"] = {}
    for combo, members in COMBOS.items():
        rep["partners"][combo] = {m: {t: sum(per_task_sum[p][t] for p in members if p != m) for t in TYPES} for m in members}
        print(f"{combo:18s} " + "; ".join(f"{m}: {json.dumps({t: v for t, v in rep['partners'][combo][m].items() if v})}"
                                          for m in members), flush=True)
    rep["verdict"] = "DESCRIBED"
    (OUT / "DECISION_COUNT.json").write_text(json.dumps(rep, indent=1) + "\n")
    print("DECISION COUNT written outputs/fullft/DECISION_COUNT.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
