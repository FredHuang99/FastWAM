#!/usr/bin/env python3
"""Plan v24 verdicts (12-07, Opus), each written before any episode of its card and tested on synthetic data.
Readings: claude/MemWAM_Plan_v24_20261207.md part 4 (registered verbatim in scripts/gaas/gaas_queue.txt above each
line). A40, official seed-42 banks, default noise, 8 executed steps. Never re-judges a registered verdict.

  c47t   card 47T swapT_g400 (swapT_arprop_h2's line + 400 generated swap_T scenes, 10 frame-epochs).
         MAIN: D = success(swapT_g400 e10) - success(swapT_arprop_h2 e30, v20, 39), SESOI +0.15:
           CI lower > +0.15 -> COVERAGE HELPS SWAP-T; CI upper < +0.15 -> NOT COVERAGE-LIMITED AT 400; else UNCERTAIN
           (pre-set extension: both again with r2, 200 pairs).
         Beside: against joint4 e30 (v23, 89), non-inferiority, margin -0.05: CI lower > -0.05 -> MATCHES CO-TRAINING;
           CI upper < -0.05 -> BELOW CO-TRAINING; else UNCERTAIN (the same extension).
         Described: e5; swapT_split classes with the object log (closed_loop/v24diag, scenes 1-50); the median angle
           error of the block put down first / later beside joint4 e30 (swaptdiag, 7.4 / 3.0 deg); record off and
           frame 0 masked at test time (closed_loop/v24off, labels swapT_g400_e10_off / _mfirst, scenes 1-50).
         Written before: success >= 90; no "a block back at its own place"; first block's median angle < 5 deg.
  python3 scripts/fullft/v24_verdict.py c47t   -> outputs/fullft/V24_C47T.json
  python3 scripts/fullft/v24_verdict.py gate V24_C47T UNCERTAIN   (pre-set extension gate, any part unresolved)
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


v20 = _module("v20_verdict", "v20_verdict.py")
d24 = _module("diag_v24", "diag_v24.py")
success, compare, with_extension = v20.success, v20.compare, v20.with_extension
NEW = "v24"


def final_word(v):
    return str(v).split("->")[-1].strip().split(" at ")[0].strip()


def rule_sesoi(yes, no, sesoi):
    def rule(x):
        lo, hi = x["ci95"]
        return yes if lo > sesoi else no if hi < sesoi else "UNCERTAIN"
    return rule


def judged(out, key, task, new_label, new_folder, ref_label, ref_folder, rule):
    order, ref = success(ref_folder, ref_label, task)
    _, new = success(new_folder, new_label, task)
    if len(new) < 100 or len(ref) < 100:
        out[key] = {"verdict": f"WAIT ({len(new)} / {len(ref)} of 100)",
                    "finished": {new_label: len(new), ref_label: len(ref)}}
        return None
    o = {}
    c = compare(new, ref, order)
    with_extension(o, c, rule(c), rule, task, new_label, new_folder, ref_label, ref_folder)
    out[key] = o
    return new


def split_classes(folder, label, keep):
    sp = _module("swapT_split", "swapT_split.py")
    root = v20.dv.O / folder / label / "on" / "swap_T"
    cls = Counter()
    for d in sorted(root.glob("seed_*")) if root.exists() else []:
        try:
            if int(d.name[5:]) not in keep:
                continue
        except ValueError:
            continue
        m = sp.measure(d)
        if m and "T_block1" in m:
            cls[sp.CLASSES(m)] += 1
    return dict(cls.most_common())


def c47t():
    out = {"run": "card 47T swapT_g400 (swapT_arprop_h2's line + 400 generated swap_T scenes) against swapT_arprop_h2 "
                  "e30 / joint4 e30", "sesoi": 0.15, "margin_beside": -0.05}
    task, lab = "swap_T", "swapT_g400_e10"
    new = judged(out, "main", task, lab, NEW, "swapT_arprop_h2_e30", "v20",
                 rule_sesoi("COVERAGE HELPS SWAP-T", "NOT COVERAGE-LIMITED AT 400", 0.15))
    judged(out, "beside_joint4", task, lab, NEW, "joint4_e30", "v23",
           rule_sesoi("MATCHES CO-TRAINING", "BELOW CO-TRAINING", -0.05))
    out["verdict"] = (f"swap_T (MAIN): {out['main'].get('verdict')}; "
                      f"against joint4 (beside): {out['beside_joint4'].get('verdict')}")
    order, _ = success("v20", "swapT_arprop_h2_e30", task)
    keep = set(order[:50])
    desc = {}
    _, e5 = success(NEW, "swapT_g400_e5", task)
    if e5:
        desc["e5"] = {"success": sum(e5.values()), "finished": len(e5)}
    cl = split_classes("v24diag", lab, keep)
    if cl:
        desc["split_1_50"] = cl
        desc["angles_1_50"] = d24.angles("v24diag", lab, keep)
        desc["angles_joint4_e30_1_50"] = d24.angles("swaptdiag", "joint4_e30", keep)
    for k in ("off", "mfirst"):
        _, x = success("v24off", f"{lab}_{k}", task)
        if x:
            desc[f"test_time_{k}_1_50"] = {"success": sum(x.values()), "finished": len(x)}
    out["described"] = desc
    if new is not None:
        back = sum(v for k, v in (cl or {}).items() if "put back at its own start" in k)
        ang = (desc.get("angles_1_50") or {}).get("first_median_deg")
        out["expectation_written_before"] = {
            "success >= 90": sum(new.values()) >= 90,
            "no block back at its own place (scenes 1-50)": (back == 0) if cl else None,
            "first block median angle < 5 deg (scenes 1-50)": (ang < 5) if ang is not None else None}
    return out


def gate(name, word):
    f = F / f"{name}.json"
    v = json.loads(f.read_text()).get("verdict", "") if f.exists() else ""
    parts = [p.split(": ", 1)[-1] for p in v.split("; ")]
    ok = any(p.startswith(word) and "->" not in p for p in parts)
    print(f"V24 GATE {name} {word}: verdict '{v}' -> {'release' if ok else 'hold'}")
    return 0 if ok else 3


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name == "gate":
        return gate(sys.argv[2], sys.argv[3])
    fns = {"c47t": c47t}
    if name not in fns:
        print(__doc__)
        return 2
    out = fns[name]()
    path = F / f"V24_{name.upper()}.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:3000])
    print(f"V24 {name.upper()}: {out['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
