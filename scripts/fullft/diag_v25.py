#!/usr/bin/env python3
"""Plan v25 section 3 (12-12, Opus; claude/MemWAM_Plan_v25_20261212.md, user approved 14:38): the zero-training analyses of
ablation 2 (which tasks help each other when trained together). Described only: no verdict, nothing re-judged.
  d25  press_button with the SAME writer (the body record v3c, the events file joint9 was trained with,
       scripts/fullft/joint9_ready.sh): single task press_v3c e30 (e17, 17) -> four tasks joint4p e30 (v23, 11) -> nine
       tasks joint9 e30 (v23, 5), plus press_fast e30 (e17, 26, fast writer) for reference. Per model: success 1-100, each
       button's over / right / under, the least squares of the presses on button 2 on (N1, N2) and on button 1 on N1
       (press_described), the pressed x card table.
       Record off at test time (MWAM_LEDGER=off, closed_loop/v25off, scenes 1-50): joint9 e30 and press_fast e30, each
       beside its own unmodified scenes 1-50 -- does the nine-task model still read its record (button-2 slope and
       button-2 right fall when the record is switched off) as the single-task model does?
       Written before (plan v25 3): the single-task press model's button-2 slope on N2 falls by >= 0.2 with the record
       off; the nine-task model's by < 0.1 ("pulled back to the shortcut").
       cover_blocks: joint9 e30 (v23) beside cover_arprop e30 (e6) on 1-100, paired by scene (only-one-succeeded counts).
  python3 scripts/fullft/diag_v25.py d25 -> outputs/fullft/DIAG_V25_D25.json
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


def _summary(d):
    if not isinstance(d, dict) or "error" in d:
        return d
    keep = {k: v for k, v in d.items() if k != "_rows"}
    return keep


def d25():
    v20 = _module("v20_verdict", "v20_verdict.py")
    v23 = _module("v23_verdict", "v23_verdict.py")
    success, compare = v20.success, v20.compare
    T = "press_button"
    models = [("e17", "press_v3c_e30", "single task, v3c writer (17)"),
              ("v23", "joint4p_e30", "four tasks put + swap + rearrange + press, v3c writer (11)"),
              ("v23", "joint9_e30", "nine tasks, v3c writer (5)"),
              ("e17", "press_fast_e30", "single task, fast writer (26)")]
    out = {"run": "plan v25 section 3, ablation 2: press_button along the number of co-trained tasks (same writer) and "
                  "with the record off at test time; cover_blocks single vs nine tasks", "press": {}, "record_off": {}}
    order = None
    for folder, label, what in models:
        order, s = success(folder, label, T)
        d = v23.press_described(folder, label, s)
        d = _summary(d)
        out["press"][label] = {"what": what, "finished": len(s), "success": sum(s.values()), "described": d}
    complete = all(v["finished"] >= 100 for v in out["press"].values())
    first50 = [k for k in (order or [])][:50]
    for folder, label in (("v23", "joint9_e30"), ("e17", "press_fast_e30")):
        _, on = success(folder, label, T)
        _, off = success("v25off", f"{label}_off", T)
        row = {"finished_off": len(off)}
        if len(off) >= 50:
            keep = [k for k in first50 if k in on and k in off]
            row["success_1_50"] = {"on": sum(on[k] for k in keep), "off": sum(off[k] for k in keep), "scenes": len(keep)}
            row["off_against_on"] = compare(off, on, keep)
            d_on = v23.press_described(folder, label, on)
            rows_on = d_on.get("_rows", {}) if isinstance(d_on, dict) else {}
            d_off = _summary(v23.press_described("v25off", f"{label}_off", off))
            sub = {k: v for k, v in rows_on.items() if k in set(keep)}
            dv = v20.dv
            on_btn = dv.per_button(sub) if sub else {}
            flat = [{"n2": v.get("n2"), "N1": v.get("card_1"), "N2": v.get("card_2")} for v in sub.values()]
            row["on_1_50"] = {"per_button": on_btn, "lstsq_button2_on_N1_N2": v23.lstsq(flat, "n2", ["N1", "N2"])}
            row["off_1_50"] = d_off
        else:
            complete = False
        out["record_off"][label] = row
    try:
        o2, c_single = success("e6", "cover_arprop_e30", "cover_blocks")
        _, c_j9 = success("v23", "joint9_e30", "cover_blocks")
        if len(c_single) >= 100 and len(c_j9) >= 100:
            out["cover_blocks"] = {"joint9_e30_against_cover_arprop_e30": compare(c_j9, c_single, o2),
                                   "only_single_scenes": [k for k in o2 if c_single.get(k) and not c_j9.get(k)][:20]}
    except Exception as e:                                                  # noqa: BLE001
        out["cover_blocks"] = {"error": repr(e)}
    out["verdict"] = "DESCRIBED" if complete else "PARTIAL"
    return out


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    fns = {"d25": d25}
    if name not in fns:
        print(__doc__)
        return 2
    out = fns[name]()
    path = F / f"DIAG_V25_{name.upper()}.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:3000])
    print(f"DIAG V25 {name.upper()}: {out['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
