#!/usr/bin/env python3
"""Plan v25 verdicts (12-12, Opus; claude/MemWAM_Plan_v25_20261212.md, user approved 14:38), each written before any
episode of its card and tested on synthetic data. Registered verbatim in scripts/gaas/gaas_queue.txt (card 51) and
scripts/fullft/h200_queue.txt (card 52) above each line. A40, official seed-42 bank press_button 1-100, default noise,
8 executed steps, 10 denoising steps. Never re-judges a registered verdict.

  c51  card 51 press_dense = press_fast's exact line (body record, fast writer, official 45 demos, 30 frame-epochs,
       seed 17, H200 class) with the recent frames (16, 32) -> (4, 8, 12, 16, 32).
  c52  card 52 press_evframes = press_fast's data / writer / events / schedule / seed with history.variant=arev
       (frame 0 + t-16, t-32 + the frames of the last 8 body events known at t; no record tokens), H200 class (old H200).
  Both: MAIN D = success(new e30) - success(press_fast e30, e17, 26/100), paired by scene, paired bootstrap 95 % CI
         (10,000, seed 0):
           D >= +0.15 and CI lower > 0          -> <WORD> HELPS PRESS
           CI upper < +0.15                     -> NO HELP
           otherwise                            -> UNCERTAIN (pre-set extension: both again with MWAM_NOISE_SALT=r2 on
                                                   the same 100 scenes, 200 pairs, the same rule)
         <WORD> = DENSE HISTORY (c51) / EVENT FRAMES (c52).
       Described: each button's over / right / under (press_described); beside press_fast_long e90 (v23, 32) and
         press_fast_s18 e30 (v24, 6), paired by scene.
       Written before: button 2 right >= 60 (press_fast_long e90: 39).
       Decision (plan v25 2.1): HELPS -> that recipe trained to 90 frame-epochs on the official demos (row 1 cell) and
         used for card 53 (about 1600 generated press scenes); NO HELP / UNCERTAIN after the extension -> the row 1
         press cell stays 32.
  c53  card 53 press_g1600 = press_g400's line (body record, fast writer, official 45 + 360 generated) + 1260 more generated
       press scenes (seeds 42.0-42.6M, card 40's checks PASS 12-13: 28 per count pair), 5 frame-epochs, exports e3 / e5,
       seed 17, new H200. MAIN e5 against press_g400 e10 (v23, 50/100): D >= +0.15 and CI lower > 0 -> MORE SCENES HELPS
       PRESS; CI upper < +0.15 -> NO HELP; else UNCERTAIN (pre-set r2 extension; press_g400 e10's r2 episodes exist).
       Described: e3 (about 1.2 x the updates of press_g400 e10), press_fast_long e90. Written before: success >= 65; button 2
       over-press <= 15 (press_g400 e10: 24). Decision (plan v25 4): HELPS -> the row 3 press cell (dagger); else it stays 50.
  python3 scripts/fullft/v25_verdict.py c51 -> outputs/fullft/V25_C51.json
  python3 scripts/fullft/v25_verdict.py c52 -> outputs/fullft/V25_C52.json
  python3 scripts/fullft/v25_verdict.py gate V25_C51 UNCERTAIN   (pre-set extension gate)
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
NEW = "v25"
TASK = "press_button"
SESOI = 0.15


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


v20 = _module("v20_verdict", "v20_verdict.py")
success, compare, with_extension = v20.success, v20.compare, v20.with_extension


def press_rule(word):
    def rule(x):
        lo, hi = x["ci95"]
        if x["D"] >= SESOI and lo > 0:
            return f"{word} HELPS PRESS"
        if hi < SESOI:
            return "NO HELP"
        return "UNCERTAIN"
    return rule


def card(run, word, title, epoch="e30", ref=("e17", "press_fast_e30"), beside=None):
    v23 = _module("v23_verdict", "v23_verdict.py")
    label = f"{run}_{epoch}"
    order, refs = success(ref[0], ref[1], TASK)
    _, new = success(NEW, label, TASK)
    out = {"run": title, "new": f"{NEW}:{label}", "reference": f"{ref[0]}:{ref[1]}",
           "finished": {label: len(new), ref[1]: len(refs)}, "success": sum(new.values())}
    if len(new) < 100 or len(refs) < 100:
        out["verdict"] = f"WAIT ({len(new)} / {len(refs)} of 100)"
        return out
    rule = press_rule(word)
    c = compare(new, refs, order)
    with_extension(out, c, rule(c), rule, TASK, label, NEW, ref[1], ref[0])
    desc = {}
    for folder, lab, key in (beside or (("v23", "press_fast_long_e90", "against_press_fast_long_e90"),
                                        ("v24", "press_fast_s18_e30", "against_press_fast_s18_e30"))):
        _, x = success(folder, lab, TASK)
        if len(x) >= 100:
            common = [k for k in order if k in x and k in new]
            desc[key] = dict(compare(new, x, common), other_success=sum(x.values()))
    try:
        d = v23.press_described(NEW, label, new)
        d.pop("_rows", None)
    except Exception as e:                                                  # noqa: BLE001
        d = {"error": repr(e)}
    desc["press_described"] = d
    out["described"] = desc
    b2 = ((d.get("n2_error") or {}).get("right")) if isinstance(d, dict) else None
    if run == "press_g1600":
        over2 = ((d.get("n2_error") or {}).get("over")) if isinstance(d, dict) else None
        out["expectation_written_before"] = {"success >= 65": out["success"] >= 65,
                                             "button 2 over <= 15": (over2 is not None and over2 <= 15), "button 2 over": over2}
    else:
        out["expectation_written_before"] = {"button 2 right >= 60": (b2 is not None and b2 >= 60), "button 2 right": b2}
    return out


def c51():
    return card("press_dense", "DENSE HISTORY",
                "card 51 press_dense (press_fast's line, recent frames (4, 8, 12, 16, 32)) against press_fast e30")


def c52():
    return card("press_evframes", "EVENT FRAMES",
                "card 52 press_evframes (press_fast's data / writer, history arev: frame 0, t-16, t-32 and the frames "
                "of the last 8 body events) against press_fast e30")


def c53():
    return card("press_g1600", "MORE SCENES",
                "card 53 press_g1600 (press_g400's line + 1260 more generated scenes, 5 frame-epochs) against press_g400 e10",
                epoch="e5", ref=("v23", "press_g400_e10"),
                beside=(("v25", "press_g1600_e3", "e3_beside"), ("v23", "press_fast_long_e90", "against_press_fast_long_e90")))


def gate(name, word):
    f = F / f"{name}.json"
    v = json.loads(f.read_text()).get("verdict", "") if f.exists() else ""
    parts = [p.split(": ", 1)[-1] for p in v.split("; ")]
    ok = any(p.startswith(word) and "->" not in p for p in parts)
    print(f"V25 GATE {name} {word}: verdict '{v}' -> {'release' if ok else 'hold'}")
    return 0 if ok else 3


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name == "gate":
        return gate(sys.argv[2], sys.argv[3])
    fns = {"c51": c51, "c52": c52, "c53": c53}
    if name not in fns:
        print(__doc__)
        return 2
    out = fns[name]()
    path = F / f"V25_{name.upper()}.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:3000])
    print(f"V25 {name.upper()}: {out['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
