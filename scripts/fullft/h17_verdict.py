#!/usr/bin/env python3
"""12-15 (Opus; paper skeleton v1.3 H-17, user 18:36 "按压途中不做新决定（零训练）"): registered here before any episode.

Rule (test time only, src/fastwam/memory_v2/online.py ReplanDriver mode 'hold'; the simulator executes one target per
call, the model keeps its 32-step chunk and decides every 8 targets as by default): at a regular decision point, if an
arm has a press not in the record yet, the chunk already predicted keeps running until that press is in the record,
at most HOLD_CAP = 24 targets of the chunk in all; then the decision. Fixed at registration, not tuned on these scenes:
  "a press not in the record yet" = the run's own event detector has that arm going down (direction < 0: going down
     since a top it confirmed, or resting at the bottom before the bottom is confirmed), the stroke was first seen at
     most HOLD_FRESH = 50 frames ago (the 50 official demos: top -> bottom confirmed in 10-49 frames; an arm resting
     low for longer is not pressing), and no provisional entry shows it (rule.provisional > 0);
  "confirmed" = that bottom is in the record (the detector confirmed it, or shows it provisionally): what the
     ledger of the next decision reads.
Model: press_g400_s18 e10 (the main row's press cell, 51 on the official 100). Reference: the same export with the
default execution (closed_loop/v24, label press_g400_s18_e10), same scenes, same noise per decision frame.

Reading (H-17, verbatim): "先登记再开评。开发批：A40、官方场景 1–50、同场景同噪声和默认执行配对，用主行那次训练（51）。过线：
净多成 ≥ 8 个（只新规则成的回合数减去只默认成的回合数）。过线：规则不再改，评留出的 51–100 和另一组场景（100 个）；1–100 合计净
多 ≥ 10 个，就把它写成执行规则，主表按按钮那格换成它在官方 100 个场景上的成绩（仍标 †）；再在放回、交换上各评 50 对做'不伤'检
查（净少 ≤ 3 个算不伤），不伤就九个任务统一用，伤了就写明只用于按按钮。没过线：记'多按不是按压途中重新决定造成的'，这条线停，
不在这 50 个场景上再调；按按钮等 12-18 的结果（H-09），仍低就先放着，写进局限。两种结果都报两个按钮各自的多按、少按个数"
  The no-harm check (registered now): put_back_block and swap_blocks scenes 1-50 with the four-task model joint4 e30
  (the main table's 100 / 99 model of those two tasks; closed_loop/v23) under 'hold', paired with its default rows.
Described: 'off' = the same driver with no hold on scenes 1-10 against the default rows (the one-target-per-call
  path reproduces the default schedule; a mismatch is reported to the user before the verdict is read);
  x16 = press_g400 e10 executing 16 every decision on the A40, scenes 1-50, noise r2 (the A40 gave 25/50
  and the A100 38/50 with the default noise, card 40 follow-up); press_g400_s18 e10 on the seed-0 bank (H-03 (a)).
  python3 scripts/fullft/h17_verdict.py            -> outputs/fullft/H17_PRESS_HOLD.json (+ printed)
  python3 scripts/fullft/h17_verdict.py gate dev   (exit 0 only when the development batch passed)
  python3 scripts/fullft/h17_verdict.py gate rule  (exit 0 only when 1-100 net >= 10: the no-harm check runs)
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
OUT = F / "H17_PRESS_HOLD.json"
NEW, REF = ("h17", "press_g400_s18_e10_hold"), ("v24", "press_g400_s18_e10")
T = "press_button"


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dv = _module("deed_verdict", "deed_verdict.py")


def any_seeds(folder, label, task):
    """{seed: 0/1} for every finished scene of a run (any bank)."""
    out = {}
    for f in (dv.O / folder / label / "on" / task).glob("seed_*/result.json"):
        out[int(f.parent.name[5:])] = int(bool(json.loads(f.read_text()).get("success")))
    return out


def paired(new, ref, keys):
    keys = [k for k in keys if k in new and k in ref]
    c = dv.compare(new, ref, keys)
    c["net"] = c["only_new"] - c["only_ref"]
    return c


def buttons(folder, label, keys):
    rows = dv.press_rows(folder, label)
    rows = {s: v for s, v in rows.items() if s in set(keys)}
    return dv.per_button(rows) if rows else {"episodes": 0}


def holds(folder, label, task):
    n, ends, used = 0, {"confirmed": 0, "cap": 0}, []
    for f in (dv.O / folder / label / "on" / task).glob("seed_*/replan.jsonl"):
        for ln in f.read_text().splitlines():
            r = json.loads(ln) if ln.strip() else {}
            if r.get("kind") == "hold":
                n += 1
                ends[r["ended"]] = ends.get(r["ended"], 0) + 1
                used.append(r["used_at_end"] - r["used_at_start"])
    return {"holds": n, "ended": ends, "mean_extra_targets": round(sum(used) / len(used), 2) if used else None}


def main():
    order = [int(x) for x in dv.seeds(T)]
    dev, held = order[:50], order[50:100]
    new, ref = any_seeds(*NEW, T), any_seeds(*REF, T)
    out = {"run": "H-17 press: no new decision during a press (zero training), press_g400_s18 e10",
           "finished": {"hold_1_50": sum(k in new for k in dev), "hold_51_100": sum(k in new for k in held),
                        "default_1_100": sum(k in ref for k in order)}}
    if out["finished"]["hold_1_50"] < 50 or sum(k in ref for k in dev) < 50:
        out["verdict"] = "WAIT (development batch not complete)"
    else:
        c = paired(new, ref, dev)
        out["dev"] = c
        out["dev_pass"] = c["net"] >= 8
        out["described_dev"] = {"hold": buttons(*NEW, dev), "default": buttons(*REF, dev), "holds": holds(*NEW, T)}
        if not out["dev_pass"]:
            out["verdict"] = ("NOT PASSED: the extra presses are not caused by re-deciding during a press "
                              "(this line stops; press waits for H-09 on 12-18)")
        elif out["finished"]["hold_51_100"] < 50:
            out["verdict"] = "DEV PASSED; WAIT (held-out 51-100)"
        else:
            c100 = paired(new, ref, order)
            out["official_1_100"] = c100
            out["rule"] = c100["net"] >= 10
            out["described_1_100"] = {"hold": buttons(*NEW, order), "default": buttons(*REF, order)}
            if not out["rule"]:
                out["verdict"] = "DEV PASSED; 1-100 net < 10: not an execution rule"
            else:
                out["main_table_press_cell"] = f"{sum(new[k] for k in order)} (hold, official 100, dagger)"
                harm = {}
                for task in ("put_back_block", "swap_blocks"):
                    o = [int(x) for x in dv.seeds(task)][:50]
                    a, b = any_seeds("h17", "joint4_e30_hold", task), any_seeds("v23", "joint4_e30", task)
                    if sum(k in a for k in o) < 50:
                        harm[task] = "WAIT"
                        continue
                    ch = paired(a, b, o)
                    ch["word"] = "NO HARM" if -ch["net"] <= 3 else "HARM"
                    harm[task] = ch
                out["no_harm"] = harm
                if any(v == "WAIT" for v in harm.values()):
                    out["verdict"] = "EXECUTION RULE for press; WAIT (no-harm check)"
                elif all(v["word"] == "NO HARM" for v in harm.values()):
                    out["verdict"] = "EXECUTION RULE, ALL NINE TASKS"
                else:
                    out["verdict"] = "EXECUTION RULE, PRESS ONLY"
    s0n, s0r = any_seeds("h17", "press_g400_s18_e10_hold_s0", T), any_seeds("d24", "press_g400_s18_e10_s0", T)
    out["described_seed0"] = {"default_success": sum(s0r.values()), "default_n": len(s0r),
                              "hold": paired(s0n, s0r, sorted(s0r)) if s0n else None}
    off = any_seeds("h17", "press_g400_s18_e10_off", T)          # the driver in 'off' mode = default schedule
    k10 = [k for k in order[:10] if k in off and k in ref]
    out["described_off_check_1_10"] = {"n": len(k10), "same_outcome": sum(off[k] == ref[k] for k in k10),
                                       "why": "one target per call + decisions every 8 should reproduce the default"}
    x16 = any_seeds("h17", "press_g400_e10_x16_r2", T)
    out["described_x16_r2_A40_1_50"] = {"success": sum(x16.get(k, 0) for k in dev), "n": sum(k in x16 for k in dev),
                                        "before": "A40 default noise 25/50, A100 38/50 (DIAG_V22_DIAG8 g400_x16)"}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out.get(k) for k in ("finished", "dev", "verdict")}, indent=1))
    return out


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "gate":
        r = main()
        ok = r.get("dev_pass") if sys.argv[2] == "dev" else r.get("rule")
        sys.exit(0 if ok else 1)
    main()
