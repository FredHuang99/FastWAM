#!/usr/bin/env python3
"""Plan v22 diagnostic 8 (Fable, rev. 1; registered in claude/MemWAM_Plan_v22_20261128.md, appendix): re-evaluate the
main-table checkpoints of three lagging tasks with a different execution protocol (the strongest pure WAMs predict 16
and execute 16 targets per decision and denoise with 50 steps; we predict 32, execute 8, 10 Euler steps). Described
only; no verdict. Written 11-28 17:20 (Opus), before any episode of these settings.

Settings (A40, official seed-42 banks, default noise; new episodes in closed_loop/d8):
  swapT_x16 / swapT_x32 / swapT_s50   swapT_ar_e30 (the swap_T main-table cell, 51/100, H100 class) with --execute 16 /
                                       --execute 32 / --steps 50; original = closed_loop/e6 swapT_ar_e30 (execute 8, 10 steps)
  press_x16 / press_x32 / press_s50    press_fast_e30 (26/100); original = closed_loop/e17 press_fast_e30
  rearr18_x16                          rearr_pw_s18_e30 (61/100); original = closed_loop/v21 rearr_pw_s18_e30
  11-29 20:48 additions (execute 16): rearr17_x16 rearr_pw_e30 (93, v20; 1-100, no gate: the two-seed cell needs it);
  rank_x16 ranking_v3a_e30 (91, v20); joint3_x16 swapT_joint3_e30 (85, v20); obs800_x16 obs_s800_e10 (49, v20);
  cf200_x16 obs_cf200_e30 (46, v21) -- the same line and gate
Rule of the plan (v22b part 3 section 3): a setting is chosen on scenes 1-50 only; if it succeeds 8 or more times more
than the original on the same 50 scenes, the same setting is re-evaluated on 51-100 automatically (the gate below) and
reported on 1-100 with 51-100 listed apart; the user then decides which protocol the main table uses.

  python3 scripts/fullft/diag8.py report          -> outputs/fullft/DIAG_V22_DIAG8.json (+ printed)
  python3 scripts/fullft/diag8.py gate <setting>  -> exit 0 if the setting gained >= 8 on 1-50 (all 50 of both sides
                                                    finished), exit 3 otherwise (pool5 then keeps its 51-100 tasks
                                                    blocked through requires_pass)
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dv = _module("deed_verdict", "deed_verdict.py")
success, compare = dv.success, dv.compare

# setting -> (task, new label, original label, original folder)
SETTINGS = {
    "swapT_x16": ("swap_T", "swapT_ar_e30_x16", "swapT_ar_e30", "e6"),
    "swapT_x32": ("swap_T", "swapT_ar_e30_x32", "swapT_ar_e30", "e6"),
    "swapT_s50": ("swap_T", "swapT_ar_e30_s50", "swapT_ar_e30", "e6"),
    "press_x16": ("press_button", "press_fast_e30_x16", "press_fast_e30", "e17"),
    "press_x32": ("press_button", "press_fast_e30_x32", "press_fast_e30", "e17"),
    "press_s50": ("press_button", "press_fast_e30_s50", "press_fast_e30", "e17"),
    "rearr18_x16": ("rearrange_blocks", "rearr_pw_s18_e30_x16", "rearr_pw_s18_e30", "v21"),
    # 11-29 20:48 (Opus; user 20:47 agreed): execute 16 reached the line on rearrange seed 18, so the same setting on
    # seed 17 (needed for the two-seed main-table cell; run on 1-100 without a gate) and on the current best
    # checkpoints of the other lagging tasks (same line and gate). Added before any of these episodes; the seven
    # settings above are unchanged.
    "rearr17_x16": ("rearrange_blocks", "rearr_pw_e30_x16", "rearr_pw_e30", "v20"),
    "rank_x16": ("blocks_ranking_try", "ranking_v3a_e30_x16", "ranking_v3a_e30", "v20"),
    "joint3_x16": ("swap_T", "swapT_joint3_e30_x16", "swapT_joint3_e30", "v20"),
    "obs800_x16": ("observe_and_pickup", "obs_s800_e10_x16", "obs_s800_e10", "v20"),
    "cf200_x16": ("observe_and_pickup", "obs_cf200_e30_x16", "obs_cf200_e30", "v21"),
    # 11-30 04:3x (Opus, patrol round 9): cf200_x16 reached the line (1-50 35 vs 24; 1-100 71 vs 46), so the same setting
    # on card 30's checkpoint (obs_cf800 e10, the same recipe at 800 scenes; its MAIN with execute 8 is registered and
    # unchanged). Added before any of its episodes; same line and gate; described only.
    "cf800_x16": ("observe_and_pickup", "obs_cf800_e10_x16", "obs_cf800_e10", "v22"),
    # 12-01 00:34 (Opus, patrol round 14): cf800_x16 1-100 88 vs 69. The main-table protocol is chosen per task / recipe
    # (user 11-29 20:47 and 11-30 13:59: the more accurate one). Added before any of these episodes:
    #   rearrange is already at execute 16 (two-seed rule of 11-29), so its new candidates (card 32's rearr_joint3 e30;
    #   card 27's two e60) are run at execute 16 on 1-100 without a gate (as rearr17_x16);
    #   find-same picks per recipe, so obs_s1600 e10 (the last find-same push run) goes through the usual 1-50 gate.
    # Described only; registered verdicts (card 32, card 27) are unchanged and read execute 8.
    "rj3_x16": ("rearrange_blocks", "rearr_joint3_e30_x16", "rearr_joint3_e30", "v22"),
    "long18_x16": ("rearrange_blocks", "rearr_pw_long_s18_e60_x16", "rearr_pw_long_s18_e60", "v22"),
    "long17_x16": ("rearrange_blocks", "rearr_pw_long_e60_x16", "rearr_pw_long_e60", "v22"),
    "s1600_x16": ("observe_and_pickup", "obs_s1600_e10_x16", "obs_s1600_e10", "v21"),
    # 12-01 04:31 (Opus, round 15): card 27's by-hand re-runs of the seed checkpoints at execute 16 too (rearrange's
    # main-table protocol; no gate), added before any of their episodes. The seed-18 re-run reached 86 at execute 8
    # against 61 for the original seed-18 run (V22_DESC_C27_RP18): the same line twice, so these cells measure the
    # training-level spread at the protocol the main table uses. Described only.
    "rp18_x16": ("rearrange_blocks", "rearr_pw_s18_rp_e30_x16", "rearr_pw_s18_rp_e30", "v22"),
    "rp17_x16": ("rearrange_blocks", "rearr_pw_rp_e30_x16", "rearr_pw_rp_e30", "v22"),
    # 12-04 06:33 (Opus, round of 06:30): rearr_joint3_s18 (seed 18 of the three-task co-trained rearrange line) at
    # execute 16 beside execute 8, split into scenes 1-50 / 51-100. ADDED AFTER both 1-100 totals were known (execute 8
    # 73, execute 16 90; V22_DESC_C32S18_X8 / _X16): a split of finished episodes for the protocol question (plan v23
    # 1.10 "16 only if +8 on 1-50" vs the card's registered "higher two-seed mean"), not a choice and not a verdict.
    "rj3s18_x16": ("rearrange_blocks", "rearr_joint3_s18_e30_x16", "rearr_joint3_s18_e30", "v22"),
    # 12-07 12:3x (Opus, round of 12:30; plan v24 B2, approved by the user 12-07 01:03 as item "yi": the execute setting
    # is chosen per reported model on scenes 1-50, execute 16 only with 8 or more successes more than execute 8).
    # press_g400 e10 (the dagger cell of press_button) at execute 16 on the A40. ADDED AFTER two numbers were known:
    # the A40 execute-8 run on scenes 1-50 is 23/50 (V23_C40 record_off_1_50 "ref"), and the A100 run of the same
    # export at execute 16 on scenes 1-50 is 38/50 (V23_DESC_g400_x16_a100, A100 class, described only; button 1
    # over-pressed in 1 of 50 against 23 of 100 at execute 8 on the A40). The A100 number is what prompted this; the
    # choice is made on the A40 by the same line and gate as every setting above. Described only; card 40's verdict
    # (execute 8) is unchanged.
    "g400_x16": ("press_button", "press_g400_e10_x16", "press_g400_e10", "v23"),
    # 12-07 18:3x (Opus, round of 18:30; plan v24b decision tree, diagnostic 21 row): diagnostic 21 met its condition
    # ((d) the true counts in the record at zero delay, scenes 1-50: 37 vs 23, gain 14 >= 8) -> the test-time "write the
    # press at its bottom" version, described only, no training: press_g400 e10 with MWAM_EVENT_PROVISIONAL=0.002 (the
    # existing provisional write, events.EventRule.provisional: a reversal becomes visible once the height has come
    # back 2 mm from the turning point instead of the trained 12 mm; whether the event exists is still decided at
    # 12 mm; press_g400 trained with lag 0). It moves every press entry (and every top), not only the first: the
    # closest non-privileged form of (d), which also corrected every press. Scenes 1-50, then 51-100 only with +8
    # (the decision tree's line). Not a main-table setting unless the user agrees (it changes the writer at test time).
    "g400_prov2": ("press_button", "press_g400_e10_prov2", "press_g400_e10", "v23"),
    # 12-10 00:4x (Opus, round of 00:30; the A40 had nothing runnable): the swap_T cell uses 50 denoising steps since
    # user item ji (12-08: joint4 e30 93 at 50 steps vs 89 at 10). joint9 e20 reached 91 at 10 steps on swap_T 1-100
    # (V23_DESC_joint9_e20_nine, known before this was added), so the same 50-step protocol on 1-100, no gate (as
    # rearr17_x16). Described only; a main-table change would need the seed-0 check of item ji as well.
    "j9e20_s50": ("swap_T", "joint9_e20_s50", "joint9_e20", "v23"),
    # 12-11 (Opus): joint9 e30 on swap_T at 50 denoising steps (the swap_T cell's protocol), beside its 10-step MAIN run; described.
    "j9e30_s50": ("swap_T", "joint9_e30_s50", "joint9_e30", "v23"),
    # 12-11 (Opus): joint4_s18 e30 on swap_T at 50 denoising steps (the swap_T cell's protocol; its 10-step run is 82); described.
    "j4s18_s50": ("swap_T", "joint4_s18_e30_s50", "joint4_s18_e30", "v23"),
}
LINE = 8          # "8 or more successes more than the original on scenes 1-50"


def one(name):
    task, new_l, ref_l, ref_f = SETTINGS[name]
    order, ref = success(ref_f, ref_l, task)
    _, new = success("d8", new_l, task)
    first, second = order[:50], order[50:100]
    out = {"task": task, "new": f"d8:{new_l}", "original": f"{ref_f}:{ref_l}",
           "finished_1_50": {"new": sum(x in new for x in first), "original": sum(x in ref for x in first)}}
    if not any(x in new and x in ref for x in first):     # 11-28 20:32: settings not run yet (the report crashed
        out.update(scenes_1_50=None, gain_1_50=None, reaches_line=False, status="no paired episodes yet")
        return out                                        # on press / rearrange with zero pairs at 19:33)
    c50 = compare(new, ref, first)
    out["scenes_1_50"] = c50
    out["gain_1_50"] = c50["new"] - c50["ref"]
    out["reaches_line"] = bool(c50["scenes"] == 50 and out["gain_1_50"] >= LINE)
    if sum(x in new for x in second) > 0:
        out["scenes_51_100"] = compare(new, ref, second)
        out["scenes_1_100"] = compare(new, ref, order[:100])
    return out


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "gate":
        r = one(sys.argv[2])
        print(f"DIAG8 GATE {sys.argv[2]}: gain on 1-50 = {r['gain_1_50']} ({r['scenes_1_50']}), "
              f"{'re-evaluate 51-100' if r['reaches_line'] else 'below the line: no re-evaluation'}")
        sys.exit(0 if r["reaches_line"] else 3)
    res = {"run": "plan v22 diagnostic 8: execution protocol re-evaluation (described)", "line": LINE,
           "settings": {k: one(k) for k in SETTINGS}, "verdict": "DESCRIBED"}
    (F / "DIAG_V22_DIAG8.json").write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["settings"].items():
        if v["scenes_1_50"] is None:
            print(f"{k:12s} {v['status']}")
            continue
        print(f"{k:12s} 1-50: {v['scenes_1_50']['new']} vs {v['scenes_1_50']['ref']} of {v['scenes_1_50']['scenes']} "
              f"(gain {v['gain_1_50']}; line reached {v['reaches_line']})"
              + (f"; 1-100 {v['scenes_1_100']['new']} vs {v['scenes_1_100']['ref']}" if "scenes_1_100" in v else ""))
    print("DIAG8 REPORT written", F / "DIAG_V22_DIAG8.json")


if __name__ == "__main__":
    main()
