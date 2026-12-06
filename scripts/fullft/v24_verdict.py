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
  c47r   card 47R rank_g200 (ranking_v3a's line + the first 200 generated ranking scenes, 5 frame-epochs).
         MAIN: D = success(rank_g200 e5, v24) - success(ranking_v3a e30, v20, 91), SESOI +0.05: CI lower > 0 and D >=
           +0.05 -> COVERAGE HELPS RANKING; CI upper < +0.05 -> NO HELP; else UNCERTAIN (pre-set extension: both again
           with r2, 200 pairs, the same rule).
         Described: e3; ranking_split classes; success by the position of the sorted order (ranking_described);
           diagnostic 1's first-repeat types (diag_cpu_v21.diag1); against 100.
         Written before: positions 3 to 5 each reach 90 % or more; success >= 96.
  python3 scripts/fullft/v24_verdict.py c47r -> outputs/fullft/V24_C47R.json ; gate V24_C47R UNCERTAIN
  c49    card 49 swapT_fd (swapT_arprop's exact line + history.first_drop_p 0.5, seed 17; H100 class) against swapT_arprop
         e30 (H100 class, seed 17), both with frame 0 masked at test time (MWAM_HIST_MASK=first), scenes 1-50:
         MAIN D = success(swapT_fd e30 masked) - success(swapT_arprop e30 masked = 11/50), SESOI +0.30: CI lower > +0.30
           -> THE RECORD CARRIES THE PLACE; CI upper < +0.30 -> NOT READ FROM THE RECORD; else UNCERTAIN (pre-set
           extension: scenes 51-100 for both arms, 100 pairs, the same rule).
         Episodes: swapT_fd masked closed_loop/v24off swapT_fd_e30_mfirst (1-100); the control masked closed_loop/diag5
         swapT_arprop_e30_mfirst (1-50) + closed_loop/v24off swapT_arprop_e30_mfirst (51-100, the extension).
         Described: unmodified 1-100 (v24:swapT_fd_e30) beside 49 (e6:swapT_arprop_e30); record off 1-50
         (v24off:swapT_fd_e30_off); object log 1-50 (v24diag:swapT_fd_e30): angles, "a block back at its own place";
         swapT_fd_s18 the same (labels swapT_fd_s18_e30*).
         Written before: masked >= 30/50; record off <= 15/50; first block's median angle < 5 deg (unmodified).
  python3 scripts/fullft/v24_verdict.py c49 -> outputs/fullft/V24_C49.json ; gate V24_C49 UNCERTAIN
  g400_20 press_g400_20 (tonight-doc 1.1; described only, no verdict): e15 / e20 (closed_loop/v24) beside press_g400
         e10 (v23, 50) and press_fast e30 (e17, 26), paired by scene on 1-100; each button's over / right / under; the
         pressed-count x card-count table; least squares of the presses on button 2 on (N1, N2); success and button 1
         right by N1 (1, 2, 3 and more).
         Written before: "stop decision still being learned" = button 2 right in >= 75 scenes and success >= 60 at e20;
         "not a matter of training" = success within 5 of 50 and button 1 wrong in most N1 = 1 scenes at e20.
  python3 scripts/fullft/v24_verdict.py g400_20 -> outputs/fullft/V24_G400_20.json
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


def g400_20():
    v23 = _module("v23_verdict", "v23_verdict.py")
    task = "press_button"
    order, e10 = success("v23", "press_g400_e10", task)
    _, fast = success("e17", "press_fast_e30", task)
    out = {"run": "press_g400_20 (press_g400 trained on to 20 frame-epochs), described only", "exports": {}}
    complete = True
    for ep in ("e15", "e20"):
        lab = f"press_g400_20_{ep}"
        _, x = success(NEW, lab, task)
        row = {"label": f"{NEW}:{lab}", "finished": len(x), "success": sum(x.values())}
        if x:
            common = [k for k in order if k in x]
            row["against_press_g400_e10"] = compare(x, e10, [k for k in common if k in e10]) if e10 else None
            row["against_press_fast_e30"] = compare(x, fast, [k for k in common if k in fast]) if fast else None
            d = v23.press_described(NEW, lab)
            rows = d.pop("_rows", {}) or {}
            by = {}
            for s_, v in rows.items():
                n1 = v.get("card_1")
                if n1 is None:
                    continue
                k = "1" if int(n1) == 1 else "2" if int(n1) == 2 else "3+"
                b = by.setdefault(k, {"scenes": 0, "success": 0, "button1_right": 0})
                b["scenes"] += 1
                b["success"] += int(bool(v.get("success")))
                b["button1_right"] += int(v.get("n1_error") == 0)
            d["by_N1"] = by
            row["described"] = d
        complete &= len(x) >= 100
        out["exports"][ep] = row
    e20 = out["exports"]["e20"]
    if e20["finished"] >= 100:
        d = e20.get("described") or {}
        b2 = ((d.get("n2_error") or {}).get("right"))
        n1one = (d.get("by_N1") or {}).get("1") or {}
        out["expectation_written_before"] = {
            "still learning: button 2 right >= 75 and success >= 60 at e20":
                (b2 is not None and b2 >= 75 and e20["success"] >= 60),
            "not a matter of training: success within 5 of 50 and button 1 wrong in most N1 = 1 scenes at e20":
                (abs(e20["success"] - 50) <= 5 and n1one.get("scenes", 0) > 0
                 and n1one.get("button1_right", 0) < n1one.get("scenes", 0) / 2)}
    out["verdict"] = "DESCRIBED" if complete else "PARTIAL"
    return out


def c47r():
    task, lab = "blocks_ranking_try", "rank_g200_e5"
    out = {"run": "card 47R rank_g200 (ranking_v3a's line + 200 generated ranking scenes) against ranking_v3a e30",
           "sesoi": 0.05}

    def rule(x):
        lo, hi = x["ci95"]
        return ("COVERAGE HELPS RANKING" if lo > 0 and x["D"] >= 0.05 else "NO HELP" if hi < 0.05 else "UNCERTAIN")
    new = judged(out, "main", task, lab, NEW, "ranking_v3a_e30", "v20", rule)
    out["verdict"] = f"ranking (MAIN): {out['main'].get('verdict')}"
    v23 = _module("v23_verdict", "v23_verdict.py")
    desc = {}
    _, e3 = success(NEW, "rank_g200_e3", task)
    if e3:
        desc["e3"] = {"success": sum(e3.values()), "finished": len(e3)}
    try:
        desc["e5_split"] = v23.ranking_described(NEW, lab)
    except Exception as e:                                                  # noqa: BLE001
        desc["e5_split"] = {"error": f"{type(e).__name__}: {e}"}
    try:
        d1 = _module("diag_cpu_v21", "diag_cpu_v21.py").diag1([f"{NEW}:{lab}"])
        desc["diag1_first_repeat"] = ((d1.get("items") or {}).get(f"{NEW}:{lab}") or {}).get("summary")
    except Exception as e:                                                  # noqa: BLE001
        desc["diag1_first_repeat"] = {"error": f"{type(e).__name__}: {e}"}
    desc["against_pure_wam_best"] = "100 (self-reported)"
    out["described"] = desc
    if new is not None:
        pos = (desc.get("e5_split") or {}).get("success_by_expert_position") or {}

        def rate(k):
            a, b = (pos.get(k) or "0/0").split("/")
            return int(a) / int(b) if int(b) else None
        r = {k: rate(k) for k in ("3", "4", "5")}
        out["expectation_written_before"] = {
            "positions 3-5 each >= 90 %": all(v is not None and v >= 0.9 for v in r.values()) if pos else None,
            "success >= 96": sum(new.values()) >= 96}
    return out


def c49():
    task = "swap_T"
    order, _ = success("e6", "swapT_arprop_e30", task)
    first, second = order[:50], order[50:100]
    _, n_all = success("v24off", "swapT_fd_e30_mfirst", task)
    _, c1 = success("diag5", "swapT_arprop_e30_mfirst", task)
    _, c2 = success("v24off", "swapT_arprop_e30_mfirst", task)
    ctrl = {k: v for k, v in c1.items() if k in set(first)}
    ctrl.update({k: v for k, v in c2.items() if k in set(second)})
    out = {"run": "card 49 swapT_fd (first_drop_p 0.5) against swapT_arprop e30, frame 0 masked at test time",
           "sesoi": 0.30}
    rule = rule_sesoi("THE RECORD CARRIES THE PLACE", "NOT READ FROM THE RECORD", 0.30)
    n1 = [k for k in first if k in n_all and k in ctrl]
    if len(n1) < 50:
        out["main"] = {"verdict": f"WAIT ({sum(k in n_all for k in first)} / {sum(k in ctrl for k in first)} of 50)"}
    else:
        c = compare(n_all, ctrl, first)
        w = rule(c)
        main = {"scenes_1_50": c, "verdict": w}
        if w == "UNCERTAIN":
            n2 = [k for k in second if k in n_all and k in ctrl]
            if len(n2) >= 50:
                c100 = compare(n_all, ctrl, first + second)
                main["scenes_1_100"] = c100
                main["verdict"] = f"UNCERTAIN at 50 pairs -> {rule(c100)} at 100 pairs (pre-set extension)"
            else:
                main["verdict"] = "UNCERTAIN at 50 pairs"
                main["extension"] = f"DUE ({len(n2)} of 50 pairs of scenes 51-100)"
        out["main"] = main
    out["verdict"] = f"MAIN: {out['main']['verdict']}"
    desc = {}
    for run in ("swapT_fd", "swapT_fd_s18"):
        d = {}
        _, x = success(NEW, f"{run}_e30", task)
        if x:
            d["unmodified_1_100"] = {"success": sum(x.values()), "finished": len(x)}
        for k, folder in (("mfirst", "v24off"), ("off", "v24off")):
            _, y = success(folder, f"{run}_e30_{k}", task)
            y = {s_: v for s_, v in y.items() if s_ in set(first)}
            if y:
                d[f"test_time_{k}_1_50"] = {"success": sum(y.values()), "finished": len(y)}
        cl = split_classes("v24diag", f"{run}_e30", set(first))
        if cl:
            d["split_1_50"] = cl
            d["angles_1_50"] = d24.angles("v24diag", f"{run}_e30", set(first))
        desc[run] = d
    _, ref = success("e6", "swapT_arprop_e30", task)
    desc["control_unmodified_swapT_arprop_e30"] = {"success": sum(ref.values()), "finished": len(ref)}
    out["described"] = desc
    d = desc["swapT_fd"]
    if "scenes_1_50" in out["main"]:
        m = (d.get("test_time_mfirst_1_50") or {}).get("success")
        o = (d.get("test_time_off_1_50") or {}).get("success")
        a = (d.get("angles_1_50") or {}).get("first_median_deg")
        out["expectation_written_before"] = {"masked >= 30/50": m is not None and m >= 30,
                                             "record off <= 15/50": (o <= 15) if o is not None else None,
                                             "first block median angle < 5 deg": (a < 5) if a is not None else None}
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
    fns = {"c47t": c47t, "c47r": c47r, "g400_20": g400_20, "c49": c49}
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
