#!/usr/bin/env python3
"""Plan v23 (Fable 12-01) verdicts, written 12-01 (Opus) before any episode of these runs; the readings are registered
verbatim above the queue lines (card 38: h100_queue.txt, 77ddc51; card 39: gaas_queue.txt, 5f61d2c; card 40:
gaas_queue.txt, at its registration). A40, official seed-42 banks, default noise, 8 executed steps; new runs' episodes in
closed_loop/v23 (r2 noise in closed_loop/r2). Paired bootstrap as before (deed_verdict.compare: 10,000, seed 0).
  c39   card 39 joint4p (four tasks co-trained, with press_button):
        MAIN press_button: D = success(joint4p e30) - success(press_v3c e30, closed_loop/e17 = 17/100); SESOI +0.15:
        CO-TRAINING HELPS PRESS / NO HELP / UNCERTAIN (pre-set extension: both e30 with r2, 200 pairs).
        Beside (non-inferiority): rearrange against rearr_joint3 e30 (closed_loop/v22, 96), margin -0.10: HOLDS / LOSES /
        UNCERTAIN; put_back / swap against rearr_joint3 e30 (100 / 99), margin -0.05: NO HARM / HARM / UNCERTAIN (each
        the same extension). Described: per button over / right / under, pressed x card table, least squares of the
        presses on button 2 on (N1, N2) (and with button 1's presses), success by N1 + N2, rearr_split classes, against
        press_fast e30 (26) and 87, e10 / e20; the expectation written before.
  c41   card 41 joint4 (put_back + swap + rearrange + swap_T): MAIN non-inferiority, margin -0.10 each, swap_T against
        swapT_joint3 e30 (v20, 85) and rearrange against rearr_joint3 e30 (v22, 96): HOLDS / LOSES / UNCERTAIN (pre-set
        extension); card verdict ONE MODEL HOLDS BOTH / LOSES <task> / UNCERTAIN; beside put_back / swap -0.05.
  c38   card 38 weight averaging (four H100-class runs rearr_pw_h100_wa19..22): MAIN pooled D = mean success(avg10) -
        mean success(raw e30), paired by scene within a run, stratified bootstrap over runs and scenes; SESOI +0.05:
        AVERAGING HELPS / NO GAIN / UNCERTAIN (pre-set extension: raw and avg10 of all four with r2, 200 pairs per run).
        Described: per run success and classes of raw / avg10 (avg3 only if not NO GAIN); range and SD over the runs;
        the worst run; the six raw H100-class trainings; the expectation written before.
  c45   card 45 press_fast_long: MAIN D = success(press_g400 e10) - success(press_fast_long e90); SESOI +0.15:
        COVERAGE, NOT TRAINING LENGTH / TRAINING LENGTH SUFFICES / UNCERTAIN (pre-set r2 extension, 200 pairs).
  c40   card 40 press_g400 (generated press_button scenes): MAIN D = success(press_g400 e10) - success(press_fast e30,
        closed_loop/e17 = 26/100); SESOI +0.15: COVERAGE HELPS PRESS / NOT COVERAGE-LIMITED AT 400 / UNCERTAIN (pre-set
        extension). Described: e5, per button, pressed x card, least squares on (N1, N2), success on the scenes whose
        pair occurs in the 45 training demos (press_train_pairs.json, from check 28) beside the others, against 87,
        record off (scenes 1-50, closed_loop/v23off); the expectation written before.
  c46   card 46 rank_joint4 (12-03, user 09:1x): MAIN ranking against ranking_v3a e30 (91), SESOI +0.05 (CI lower > 0
        and D >= +0.05 -> CO-TRAINING HELPS RANKING; CI upper < +0.05 -> NO HELP; else UNCERTAIN, pre-set r2
        extension); beside rearrange -0.10 (HOLDS / LOSES), put_back / swap -0.05; ranking classes described.
  c42   card 42 joint9 (one model, nine tasks; h200_queue.txt, eea765d): per task non-inferiority of joint9 e30 against
        the current cell (put_back / swap ar2_prop g1, cover / battery arprop e6: margin -0.05; rearrange rearr_joint3
        v22, swap_T swapT_joint3 v20, ranking ranking_v3a v20: margin -0.10): HOLDS / LOSES / UNCERTAIN (pre-set r2
        extension per task); card verdict UNIFIED MODEL HOLDS (no LOSES, at most two UNCERTAIN after the extension) /
        LOSES <tasks>; press_button / observe_and_pickup against press_fast / obs_arprop e30 with card 39's MAIN rule,
        beside; interference alarm at e20 (put_back / swap / cover / battery below 80); e10 / e20 and the nine-task mean
        described.
  d15a  diagnostic 15(a) (described): least squares of the presses on button 2 on (N1, N2, presses on button 1) and of
        button 1 on N1, with R^2, for press_cd / press_told / press_fast / press_v3c e30 (A40 episodes); on the 5090 the
        30 development episodes of press_cd (python3 v23_verdict.py d15a dev7:press_cd_e30).
  python3 scripts/fullft/v23_verdict.py c39 | c38 | c40 | d15a [folder:label ...]   -> outputs/fullft/V23_<NAME>.json
  python3 scripts/fullft/v23_verdict.py gate c39 press UNCERTAIN   -> exit 0 if part 'press' of V23_C39.json reads
        UNCERTAIN at 100 pairs (releases the pre-set r2 tasks through requires_pass), else exit 3
  python3 scripts/fullft/v23_verdict.py gate c38 - NOT_NO_GAIN     -> exit 0 if card 38's verdict is settled and is not
        NO GAIN (releases the avg3 evaluations)
Each verdict is about these checkpoints (plan v21 5.5); a recipe-level statement needs two trainings (R8).
"""
from __future__ import annotations

import importlib.util
import json
import statistics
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
v22 = _module("v22_verdict", "v22_verdict.py")
success, compare, three, with_extension = v20.success, v20.compare, v20.three, v20.with_extension
NEW = "v23"


# ----------------------------------------------------------------------------------------------- helpers
def lstsq(rows, ycol, xcols):
    """Ordinary least squares y ~ 1 + x... on dict rows (pure Python normal equations). -> coefficients, R^2, n."""
    data = [(float(r[ycol]), [1.0] + [float(r[c]) for c in xcols]) for r in rows
            if all(isinstance(r.get(c), (int, float)) for c in [ycol] + list(xcols))]
    k = len(xcols) + 1
    if len(data) < k + 2:
        return {"n": len(data), "coef": None, "r2": None}
    xtx = [[sum(x[i] * x[j] for _, x in data) for j in range(k)] for i in range(k)]
    xty = [sum(x[i] * y for y, x in data) for i in range(k)]
    m = [row[:] + [v] for row, v in zip(xtx, xty)]                 # Gauss-Jordan
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(m[r][c]))
        if abs(m[p][c]) < 1e-12:
            return {"n": len(data), "coef": None, "r2": None, "note": "singular"}
        m[c], m[p] = m[p], m[c]
        for r in range(k):
            if r != c:
                f = m[r][c] / m[c][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    beta = [m[i][k] / m[i][i] for i in range(k)]
    ys = [y for y, _ in data]
    my = sum(ys) / len(ys)
    sst = sum((y - my) ** 2 for y in ys)
    sse = sum((y - sum(b * xi for b, xi in zip(beta, x))) ** 2 for y, x in data)
    names = ["intercept"] + list(xcols)
    return {"n": len(data), "coef": {n: round(b, 3) for n, b in zip(names, beta)},
            "r2": round(1 - sse / sst, 3) if sst else None}


def press_described(folder, label, succ=None):
    """Per button over / right / under, pressed x card, least squares, success by N1 + N2 (press_pair.stages rows)."""
    dv = v20.dv
    out = {}
    try:
        rows = dv.press_rows(folder, label)
    except Exception as e:                                                  # noqa: BLE001
        return {"error": f"{type(e).__name__}: {e}"}
    if not rows:
        return {"episodes": 0}
    out.update(dv.per_button(rows))
    try:
        d4 = _module("diag_cpu_v21", "diag_cpu_v21.py")
        out["pressed_x_card"] = d4.diag4a([f"{folder}:{label}"]).get("items", {}).get(f"{folder}:{label}")
    except Exception as e:                                                  # noqa: BLE001
        out["pressed_x_card"] = {"error": f"{type(e).__name__}: {e}"}
    flat = [{"n1": v.get("n1"), "n2": v.get("n2"), "N1": v.get("card_1"), "N2": v.get("card_2")} for v in rows.values()]
    out["lstsq_button2_on_N1_N2"] = lstsq(flat, "n2", ["N1", "N2"])
    out["lstsq_button2_on_N1_N2_n1"] = lstsq(flat, "n2", ["N1", "N2", "n1"])
    out["lstsq_button1_on_N1"] = lstsq(flat, "n1", ["N1"])
    by = {}
    for s_, v in rows.items():
        c1, c2 = v.get("card_1"), v.get("card_2")
        if c1 is not None and c2 is not None:
            k = int(c1) + int(c2)
            by.setdefault(k, [0, 0])
            by[k][0] += int(bool(v.get("success") if succ is None else succ.get(s_)))
            by[k][1] += 1
    out["success_by_N1_plus_N2"] = {k: f"{a}/{b}" for k, (a, b) in sorted(by.items())}
    out["_rows"] = rows
    return out


def non_inf(out, key, task, new_label, ref_label, ref_folder, margin, words=("NO HARM", "HARM")):
    order, ref = success(ref_folder, ref_label, task)
    _, new = success(NEW, new_label, task)
    if len(new) < 100 or len(ref) < 100:
        out[key] = {"verdict": f"WAIT ({len(new)} / {len(ref)} of 100)", "finished": {new_label: len(new), ref_label: len(ref)}}
        return
    yes, no = words

    def rule(x):
        lo, hi = x["ci95"]
        return yes if lo > margin else no if hi < margin else "UNCERTAIN"
    o = {"margin": margin}
    with_extension(o, compare(new, ref, order), rule(compare(new, ref, order)), rule, task, new_label, NEW, ref_label, ref_folder)
    out[key] = o


def final_word(v):
    return str(v).split("->")[-1].strip().split(" at ")[0].strip()


# ----------------------------------------------------------------------------------------------- card 39
def c39():
    out = {"run": "card 39 joint4p (put_back + swap + rearrange + press_button co-trained) against single-task / three-task cells"}
    press = {"sesoi": 0.15}
    press, order, new, ref = v22._main_rule(press, "press_button", "joint4p_e30", NEW, "press_v3c_e30", "e17", 0.15,
                                            "CO-TRAINING HELPS PRESS", "NO HELP")
    out["press"] = press
    non_inf(out, "rearrange", "rearrange_blocks", "joint4p_e30", "rearr_joint3_e30", "v22", -0.10, ("HOLDS", "LOSES"))
    for t, k in (("put_back_block", "put_back"), ("swap_blocks", "swap")):
        non_inf(out, k, t, "joint4p_e30", "rearr_joint3_e30", "v22", -0.05)
    words = {k: out[k].get("verdict", "WAIT") for k in ("press", "rearrange", "put_back", "swap")}
    out["verdict"] = "; ".join(f"{k}: {v}" for k, v in words.items())
    fw = {k: final_word(v) for k, v in words.items()}
    out["back_to_fable_condition_1"] = fw["rearrange"] == "LOSES" or "HARM" in (fw["put_back"], fw["swap"])
    out["notify_user"] = out["back_to_fable_condition_1"]
    desc = {}
    jp = press_described(NEW, "joint4p_e30", new)
    pv = press_described("e17", "press_v3c_e30")
    for lab, d in (("joint4p_e30", jp), ("press_v3c_e30", pv)):
        d.pop("_rows", None)
        desc[lab] = d
    if new:
        _, pf = success("e17", "press_fast_e30", "press_button")
        desc["against_press_fast_e30"] = compare(new, pf, order) if pf else None
        desc["against_87"] = f"{sum(new.values())} vs 87 (pure-WAM best, self-reported)"
        o1, o2 = (jp.get("n1_error") or {}).get("over"), (jp.get("n2_error") or {}).get("over")
        sc = sum(new.values())
        if len(new) >= 100 and o1 is not None and o2 is not None:
            out["expectation_written_before"] = {
                "enough_move_on (over < 30 on each button and success >= 35)": o1 < 30 and o2 < 30 and sc >= 35,
                "count missing (success within 10 of 17)": abs(sc - 17) <= 10}
    _, rj = success(NEW, "joint4p_e30", "rearrange_blocks")
    if rj:
        desc["rearrange_classes"] = dict(Counter(v20.rearr_classes(NEW, "joint4p_e30").values()))
    for tag in ("e10", "e20"):
        for t in ("press_button", "rearrange_blocks"):
            o, x = success(NEW, f"joint4p_{tag}", t)
            if x:
                desc[f"{tag}_{t}"] = {"success": sum(x.values()), "finished": len(x)}
    out["described"] = desc
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension_press"] = v21.seed_extension(press) if "main" in press else "not due"
    return out


# ----------------------------------------------------------------------------------------------- card 41
def c41():
    """Card 41 joint4 (put_back + swap + rearrange + swap_T, one model, timely writer), registered 12-01 above joint4:
    MAIN non-inferiority, margin -0.10 each: swap_T against swapT_joint3 e30 (closed_loop/v20, 85), rearrange against
    rearr_joint3 e30 (closed_loop/v22, 96): HOLDS / LOSES / UNCERTAIN (pre-set extension). Card verdict: ONE MODEL
    HOLDS BOTH if both HOLDS; LOSES <task> if one LOSES; otherwise UNCERTAIN. Beside: put_back / swap against
    rearr_joint3 e30, margin -0.05 (NO HARM / HARM / UNCERTAIN). Described: classes, swap_T beside the number of
    co-trained tasks, e10 / e20, the expectation written before (swap_T >= 80 and rearrange >= 90)."""
    out = {"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models"}
    non_inf(out, "swap_T", "swap_T", "joint4_e30", "swapT_joint3_e30", "v20", -0.10, ("HOLDS", "LOSES"))
    non_inf(out, "rearrange", "rearrange_blocks", "joint4_e30", "rearr_joint3_e30", "v22", -0.10, ("HOLDS", "LOSES"))
    for t, k in (("put_back_block", "put_back"), ("swap_blocks", "swap")):
        non_inf(out, k, t, "joint4_e30", "rearr_joint3_e30", "v22", -0.05)
    w = {k: final_word(out[k].get("verdict", "WAIT")) for k in ("swap_T", "rearrange", "put_back", "swap")}
    if any(x.startswith("WAIT") for x in (w["swap_T"], w["rearrange"])):
        card = "WAIT"
    elif w["swap_T"] == "HOLDS" and w["rearrange"] == "HOLDS":
        card = "ONE MODEL HOLDS BOTH"
    elif "LOSES" in (w["swap_T"], w["rearrange"]):
        card = "LOSES " + " ".join(t for t in ("swap_T", "rearrange") if w[t] == "LOSES")
    else:
        card = "UNCERTAIN"
    out["card_verdict"] = card
    out["verdict"] = f"{card} (swap_T: {out['swap_T'].get('verdict')}; rearrange: {out['rearrange'].get('verdict')}; " \
                     f"put_back: {out['put_back'].get('verdict')}; swap: {out['swap'].get('verdict')})"
    out["back_to_fable_condition_1"] = w["rearrange"] == "LOSES" or "HARM" in (w["put_back"], w["swap"])
    out["notify_user"] = out["back_to_fable_condition_1"]
    out["fablequeue_swap_T_loses"] = w["swap_T"] == "LOSES"
    desc = {}
    _, st = success(NEW, "joint4_e30", "swap_T")
    _, rr = success(NEW, "joint4_e30", "rearrange_blocks")
    if rr:
        desc["rearrange_classes"] = dict(Counter(v20.rearr_classes(NEW, "joint4_e30").values()))
    if st:
        desc["swap_T_by_number_of_cotrained_tasks"] = {"1": "39-49", "3": 85, "4": sum(st.values())}
    for tag in ("e10", "e20"):
        for tk in ("swap_T", "rearrange_blocks"):
            _, x = success(NEW, f"joint4_{tag}", tk)
            if x:
                desc[f"{tag}_{tk}"] = {"success": sum(x.values()), "finished": len(x)}
    for tk in ("swap_T", "rearrange_blocks", "put_back_block", "swap_blocks"):     # 12-05: the registered seed extension
        _, x = success(NEW, "joint4_s18_e30", tk)                                  # (joint4_s18), described beside
        if x:
            desc[f"joint4_s18_e30_{tk}"] = {"success": sum(x.values()), "finished": len(x)}
    out["described"] = desc
    if len(st) >= 100 and len(rr) >= 100:
        out["expectation_written_before"] = {"swap_T >= 80 and rearrange >= 90": sum(st.values()) >= 80 and sum(rr.values()) >= 90}
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension"] = {k: v21.seed_extension(out[k]) if "main" in out[k] else "not due" for k in ("swap_T", "rearrange")}
    return out


# ----------------------------------------------------------------------------------------------- card 44
C44_MAIN = (("rearrange", "rearrange_blocks"), ("swap_T", "swap_T"), ("swap", "swap_blocks"))


def c44():
    """Card 44 ar_joint4 (joint4's line, three frames, no record), registered 12-05 above ar_joint4 in gaas_queue.txt
    (plan v23 first half, card 44 verbatim): MAIN per task (rearrange_blocks, swap_T, swap_blocks): D = success(joint4
    e30) - success(ar_joint4 e30), both closed_loop/v23, paired bootstrap; SESOI +0.15: CI lower > +0.15 -> RECORD
    NEEDED UNDER CO-TRAINING; CI upper < +0.15 -> RECORD NOT NEEDED; otherwise UNCERTAIN (pre-set r2 extension, both
    arms). put_back_block described. Described: rearrange classes of both, the 2 x 2 table with the single-task cells,
    the expectation written before. All three RECORD NOT NEEDED -> back-to-Fable condition 8 (plan v23b)."""
    out = {"run": "card 44 ar_joint4 (joint4, three frames, no record) against joint4: is the record needed under co-training"}
    sesoi = 0.15

    def rule(x):
        lo, hi = x["ci95"]
        return "RECORD NEEDED UNDER CO-TRAINING" if lo > sesoi else "RECORD NOT NEEDED" if hi < sesoi else "UNCERTAIN"
    for key, task in C44_MAIN:
        o = {"sesoi": sesoi}
        order, ref = success(NEW, "ar_joint4_e30", task)
        _, new = success(NEW, "joint4_e30", task)
        o["finished"] = {"joint4_e30": len(new), "ar_joint4_e30": len(ref)}
        if len(new) < 100 or len(ref) < 100:
            o["verdict"] = f"WAIT ({len(new)} / {len(ref)} of 100)"
        else:
            c = compare(new, ref, order)
            with_extension(o, c, rule(c), rule, task, "joint4_e30", NEW, "ar_joint4_e30", NEW)
        out[key] = o
    w = {k: final_word(out[k].get("verdict", "WAIT")) for k, _ in C44_MAIN}
    out["verdict"] = "; ".join(f"{k}: {out[k].get('verdict')}" for k, _ in C44_MAIN)
    out["back_to_fable_condition_8"] = all(w[k] == "RECORD NOT NEEDED" for k, _ in C44_MAIN)
    out["notify_user"] = out["back_to_fable_condition_8"]
    desc = {}
    for t in ("put_back_block", "rearrange_blocks", "swap_T", "swap_blocks"):
        for lab in ("ar_joint4_e30", "joint4_e30"):
            _, x = success(NEW, lab, t)
            if x:
                desc.setdefault(t, {})[lab] = {"success": sum(x.values()), "finished": len(x)}
    for lab in ("ar_joint4_e30", "joint4_e30"):
        _, x = success(NEW, lab, "rearrange_blocks")
        if x:
            desc.setdefault("rearrange_classes", {})[lab] = dict(Counter(v20.rearr_classes(NEW, lab).values()))
    desc["two_by_two_single_task_cells (put / swap / rearrange / swap_T)"] = {
        "three frames": "100 / 56 / 29 / 51", "body record": "100 / 100 / 62 and 47 / 49 and 39"}
    out["described"] = desc
    _, ar_r = success(NEW, "ar_joint4_e30", "rearrange_blocks")
    _, ar_s = success(NEW, "ar_joint4_e30", "swap_blocks")
    _, ar_t = success(NEW, "ar_joint4_e30", "swap_T")
    _, j_t = success(NEW, "joint4_e30", "swap_T")
    if len(ar_r) >= 100 and len(ar_s) >= 100 and len(ar_t) >= 100 and len(j_t) >= 100:
        twice = sum(1 for v in v20.rearr_classes(NEW, "ar_joint4_e30").values() if str(v).startswith("pressed twice"))
        out["expectation_written_before"] = {
            "rearrange needs the record (pressed twice >= 20 without it)": twice >= 20,
            "swap needs the record (below 85 without it)": sum(ar_s.values()) < 85,
            "swap_T does not (within 10 of joint4)": abs(sum(ar_t.values()) - sum(j_t.values())) <= 10}
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension"] = {k: v21.seed_extension(out[k]) if "main" in out[k] else "not due" for k, _ in C44_MAIN}
    # 12-11 (Opus; card 44's registered seed extension, plan v21 5.5 item 6; ar_joint4_s18 = the new H200 fallback opened by
    # this field): for each task whose extension is DUE, D = joint4 - ar_joint4 pooled over seeds 17 and 18 (stratified
    # paired bootstrap, v22.strat_ci, as cards 27 / 28), the same SESOI and rule, REPORTED BESIDE: the seed-17 verdict
    # above stands. Seed 18: joint4_s18 e30 (closed_loop/v23) against ar_joint4_s18 e30 (closed_loop/v24).
    pooled = {}
    for key, task in C44_MAIN:
        if not str(out["seed_extension"].get(key, "")).startswith("DUE"):
            continue
        _, a17 = success(NEW, "joint4_e30", task)
        _, b17 = success(NEW, "ar_joint4_e30", task)
        _, a18 = success(NEW, "joint4_s18_e30", task)
        _, b18 = success("v24", "ar_joint4_s18_e30", task)
        row = {"finished_seed18": {"joint4_s18_e30": len(a18), "ar_joint4_s18_e30": len(b18)}}
        if min(len(a17), len(b17), len(a18), len(b18)) < 100:
            row["reading"] = "WAIT (seed-18 arms not finished)"
        else:
            strata = [[(a17[x], b17[x]) for x in sorted(set(a17) & set(b17))],
                      [(a18[x], b18[x]) for x in sorted(set(a18) & set(b18))]]
            d, ci = v22.strat_ci(strata)
            row.update(D=d, ci95=ci, pairs_per_seed=[len(q) for q in strata],
                       seed18={"joint4_s18_e30": sum(a18.values()), "ar_joint4_s18_e30": sum(b18.values())},
                       reading=rule({"ci95": ci}))
        pooled[key] = row
    if pooled:
        out["pooled_two_seeds"] = pooled
    return out


# ----------------------------------------------------------------------------------------------- card 46
def ranking_described(folder, label):
    """ranking_split.py classes and success by the sorted order's position in the expert's walk (diag 1's table)."""
    rs = _module("ranking_split", "ranking_split.py")
    root = rs.O / folder / label / "on" / rs.TASK
    eps = sorted(d for d in root.glob("seed_*") if d.is_dir() and (d / "result.json").exists()
                 and (d / "executed_actions.jsonl").exists())
    cls, pos = Counter(), {}
    for d in eps:
        try:
            c, info = rs.episode(d)
        except Exception:                                                  # noqa: BLE001
            c, info = "unreadable", {}
        cls[c] += 1
        k = info.get("expert_position_of_sorted")
        if k is not None:
            a = pos.setdefault(int(k) + 1, [0, 0])
            a[0] += int(c == "success")
            a[1] += 1
    return {"episodes": len(eps), "classes": dict(cls),
            "success_by_expert_position": {str(k): f"{v[0]}/{v[1]}" for k, v in sorted(pos.items())}}


def c46():
    """Card 46 rank_joint4 (put_back + swap + rearrange + ranking, one model, timely writer, ranking record 69),
    registered 12-03 above rank_joint4 in gaas_queue.txt (user 12-03 09:1x). MAIN blocks_ranking_try: D =
    success(rank_joint4 e30) - success(ranking_v3a e30, closed_loop/v20, 91), paired bootstrap; SESOI +0.05: CI lower > 0
    and D >= +0.05 -> CO-TRAINING HELPS RANKING; CI upper < +0.05 -> NO HELP; otherwise UNCERTAIN (pre-set r2
    extension). Beside: rearrange against rearr_joint3 e30 (v22, 96), margin -0.10 (HOLDS / LOSES); put_back / swap
    against rearr_joint3 e30, margin -0.05 (NO HARM / HARM). Described: ranking classes and success by the sorted
    order's position (beside ranking_v3a), e10 / e20, against 100; the expectation written before (ranking >= 95 and
    rearrange >= 90)."""
    out = {"run": "card 46 rank_joint4 (put_back + swap + rearrange + ranking, one model) against ranking_v3a / rearr_joint3"}
    sesoi = 0.05

    def rule(x):
        lo, hi = x["ci95"]
        if lo > 0 and x["D"] >= sesoi:
            return "CO-TRAINING HELPS RANKING"
        return "NO HELP" if hi < sesoi else "UNCERTAIN"
    rk = {"sesoi": sesoi, "rule": "CI lower > 0 and D >= +0.05 -> HELPS; CI upper < +0.05 -> NO HELP; else UNCERTAIN"}
    order, ref = success("v20", "ranking_v3a_e30", "blocks_ranking_try")
    _, new = success(NEW, "rank_joint4_e30", "blocks_ranking_try")
    rk["finished"] = {"rank_joint4_e30": len(new), "ranking_v3a_e30": len(ref)}
    if len(new) < 100 or len(ref) < 100:
        rk["verdict"] = f"WAIT ({len(new)} / {len(ref)} of 100)"
    else:
        c = compare(new, ref, order)
        with_extension(rk, c, rule(c), rule, "blocks_ranking_try", "rank_joint4_e30", NEW, "ranking_v3a_e30", "v20")
    out["ranking"] = rk
    non_inf(out, "rearrange", "rearrange_blocks", "rank_joint4_e30", "rearr_joint3_e30", "v22", -0.10, ("HOLDS", "LOSES"))
    for t, k in (("put_back_block", "put_back"), ("swap_blocks", "swap")):
        non_inf(out, k, t, "rank_joint4_e30", "rearr_joint3_e30", "v22", -0.05)
    w = {k: final_word(out[k].get("verdict", "WAIT")) for k in ("ranking", "rearrange", "put_back", "swap")}
    out["verdict"] = "; ".join(f"{k}: {out[k].get('verdict')}" for k in ("ranking", "rearrange", "put_back", "swap"))
    out["back_to_fable_condition_1"] = w["rearrange"] == "LOSES" or "HARM" in (w["put_back"], w["swap"])
    out["notify_user"] = out["back_to_fable_condition_1"]
    desc = {}
    if new:
        desc["rank_joint4_e30"] = ranking_described(NEW, "rank_joint4_e30")
        desc["ranking_v3a_e30"] = ranking_described("v20", "ranking_v3a_e30")
        desc["against_100"] = f"{sum(new.values())} vs 100 (pure-WAM best, self-reported)"
    for tag in ("e10", "e20"):
        for t in ("blocks_ranking_try", "rearrange_blocks"):
            _, x = success(NEW, f"rank_joint4_{tag}", t)
            if x:
                desc[f"{tag}_{t}"] = {"success": sum(x.values()), "finished": len(x)}
    out["described"] = desc
    _, rr = success(NEW, "rank_joint4_e30", "rearrange_blocks")
    if len(new) >= 100 and len(rr) >= 100:
        out["expectation_written_before"] = {"ranking >= 95 and rearrange >= 90": sum(new.values()) >= 95 and sum(rr.values()) >= 90}
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension"] = {k: v21.seed_extension(out[k]) if "main" in out[k] else "not due" for k in ("ranking", "rearrange")}
    return out


# ----------------------------------------------------------------------------------------------- card 42
# reference cells (h200_queue.txt card 42 block, registered 12-01 eea765d; machine classes = check 34)
C42_REF = {"put_back_block": ("ar2_prop_e30", "g1", -0.05, "H200 (old)"),
           "swap_blocks": ("ar2_prop_e30", "g1", -0.05, "H200 (old)"),
           "cover_blocks": ("cover_arprop_e30", "e6", -0.05, "H200 (new)"),
           "battery_try": ("battery_arprop_e30", "e6", -0.05, "H100 - crosses machine classes (labelled, as registered)"),
           "rearrange_blocks": ("rearr_joint3_e30", "v22", -0.10, "H200 (new)"),
           "swap_T": ("swapT_joint3_e30", "v20", -0.10, "H200 (new)"),
           "blocks_ranking_try": ("ranking_v3a_e30", "v20", -0.10, "H200 (new)")}
C42_BESIDE = {"press_button": ("press_fast_e30", "e17"), "observe_and_pickup": ("obs_arprop_e30", "e6")}
C42_ALARM = ("put_back_block", "swap_blocks", "cover_blocks", "battery_try")
C42_BARS = "83.0 / 83.3 / 81.7 / 84.8 (self-reported, other protocols)"


def c42():
    """Card 42 joint9 (one model, nine RMBench tasks), registered 12-01 in h200_queue.txt above smoke_joint9 / joint9:
    per task non-inferiority of joint9 e30 against the current cell (C42_REF; margin -0.05 / -0.10): HOLDS / LOSES /
    UNCERTAIN (pre-set r2 extension per task, 200 pairs). Card verdict: UNIFIED MODEL HOLDS if no task reads LOSES and at
    most two read UNCERTAIN after the extension; otherwise LOSES <tasks>. press_button / observe_and_pickup against
    press_fast / obs_arprop e30 with card 39's MAIN rule (SESOI +0.15), beside. Interference alarm (written before the
    run): at e20 any of put_back / swap / cover / battery below 80 on the A40. Described: e10 / e20 of the nine tasks,
    the nine-task mean beside the published means, rearrange classes, press per button."""
    run = "joint9"
    out = {"run": "card 42 joint9 (one model for the nine RMBench tasks; a single training, rule R8)", "tasks": {}}
    for t, (lab, folder, margin, cls) in C42_REF.items():
        non_inf(out["tasks"], t, t, f"{run}_e30", lab, folder, margin, ("HOLDS", "LOSES"))
        out["tasks"][t]["reference"] = f"{folder}:{lab}, machine class {cls}"
    for t, (lab, folder) in C42_BESIDE.items():
        o = {"sesoi": 0.15, "rule": "card 39's MAIN rule, reported beside"}
        o, _, _, _ = v22._main_rule(o, t, f"{run}_e30", NEW, lab, folder, 0.15, "CO-TRAINING HELPS", "NO HELP")
        out["tasks"][t] = o
    w = {t: final_word(out["tasks"][t].get("verdict", "WAIT")) for t in C42_REF}
    pending = [t for t, v in w.items() if v.startswith("WAIT") or (v == "UNCERTAIN" and "->" not in str(out["tasks"][t].get("verdict")))]
    loses = [t for t, v in w.items() if v == "LOSES"]
    unc = [t for t, v in w.items() if v == "UNCERTAIN" and t not in pending]
    if pending:
        card = f"WAIT ({', '.join(pending)})"
    elif not loses and len(unc) <= 2:
        card = "UNIFIED MODEL HOLDS"
    elif loses:
        card = "LOSES " + " ".join(loses)
    else:
        card = "LOSES (no task reads LOSES; UNCERTAIN after the extension: " + ", ".join(unc) + ")"
    out["card_verdict"] = card
    out["uncertain_after_extension"] = unc
    out["verdict"] = card + " | " + "; ".join(f"{t}: {out['tasks'][t].get('verdict')}" for t in list(C42_REF) + list(C42_BESIDE))
    # interference alarm at e20 (switch-back condition 7, first half)
    alarm = {"rule": "at e20 any of put_back / swap / cover / battery below 80 on the A40 (scenes 1-100)"}
    fired, complete = [], True
    for t in C42_ALARM:
        _, x = success(NEW, f"{run}_e20", t)
        s, n = sum(x.values()), len(x)
        alarm[t] = {"success": s, "finished": n}
        if n - s > 20:                       # more than 20 failures: below 80 whatever the rest does
            fired.append(t)
        elif n < 100:
            complete = False
    alarm["fired"] = fired
    alarm["state"] = "FIRED" if fired else ("NOT FIRED" if complete else "WAIT")
    out["interference_alarm_e20"] = alarm
    out["back_to_fable_condition_7"] = bool(fired) or len(loses) >= 3
    out["back_to_fable_condition_9"] = not card.startswith("WAIT")
    out["notify_user"] = out["back_to_fable_condition_7"] or out["back_to_fable_condition_9"]
    desc = {"per_task_success": {}}
    tasks9 = list(C42_REF) + list(C42_BESIDE)
    for tag in ("e30", "e20", "e10"):
        row = {}
        for t in tasks9:
            _, x = success(NEW, f"{run}_{tag}", t)
            if x:
                row[t] = {"success": sum(x.values()), "finished": len(x)}
        if row:
            desc["per_task_success"][tag] = row
            if len(row) == 9 and all(v["finished"] >= 100 for v in row.values()):
                desc[f"nine_task_mean_{tag}"] = round(sum(v["success"] for v in row.values()) / 9, 1)
    if "nine_task_mean_e30" in desc:
        desc["beside"] = C42_BARS
    _, rr = success(NEW, f"{run}_e30", "rearrange_blocks")
    if rr:
        desc["rearrange_classes"] = dict(Counter(v20.rearr_classes(NEW, f"{run}_e30").values()))
    _, pb = success(NEW, f"{run}_e30", "press_button")
    if pb:
        jp = press_described(NEW, f"{run}_e30", pb)
        jp.pop("_rows", None)
        desc["press_button"] = jp
    out["described"] = desc
    return out


# ----------------------------------------------------------------------------------------------- card 38
C38_SEEDS = (19, 20, 21, 22)
C38_RAW6 = [("v22", "rearr_pw_h100_e30"), ("v22", "rearr_pw_h100_s18_e30")]


def c38():
    task = "rearrange_blocks"
    out = {"run": "card 38 weight averaging (rearr_pw on the H100 class, four runs): avg10 against raw e30", "sesoi": 0.05,
           "runs": {}}
    raw, avg, a3 = {}, {}, {}
    for sd in C38_SEEDS:
        run = f"rearr_pw_h100_wa{sd}"
        order, raw[sd] = success(NEW, f"{run}_e30", task)
        _, avg[sd] = success(NEW, f"{run}_avg10", task)
        _, a3[sd] = success(NEW, f"{run}_avg3", task)
        row = {}
        for tag, x in (("raw_e30", raw[sd]), ("avg10", avg[sd]), ("avg3", a3[sd])):
            if x:
                lab = f"{run}_{'e30' if tag == 'raw_e30' else tag}"
                row[tag] = {"finished": len(x), "success": sum(x.values()),
                            "classes": dict(Counter(v20.rearr_classes(NEW, lab).values()))}
        out["runs"][sd] = row
    complete = all(len(raw[s]) >= 100 and len(avg[s]) >= 100 for s in C38_SEEDS)
    if not complete:
        out["verdict"] = f"WAIT ({sum(len(raw[s]) >= 100 and len(avg[s]) >= 100 for s in C38_SEEDS)} / 4 runs complete)"
    else:
        strata = [[(avg[s][x], raw[s][x]) for x in sorted(set(raw[s]) & set(avg[s]))] for s in C38_SEEDS]
        d, ci = v22.strat_ci(strata)
        main = {"D": d, "ci95": ci, "pairs_per_run": [len(p) for p in strata]}
        out["main"] = main
        word = three(main, 0.05, "AVERAGING HELPS", "NO GAIN")
        out["verdict"] = word
        if word == "UNCERTAIN":
            r2r = {s: success("r2", f"rearr_pw_h100_wa{s}_e30", task)[1] for s in C38_SEEDS}
            r2a = {s: success("r2", f"rearr_pw_h100_wa{s}_avg10", task)[1] for s in C38_SEEDS}
            out["extension"] = {"r2_finished": {s: [len(r2r[s]), len(r2a[s])] for s in C38_SEEDS}}
            if all(len(r2r[s]) >= 100 and len(r2a[s]) >= 100 for s in C38_SEEDS):
                st2 = [[(avg[s][x], raw[s][x]) for x in sorted(set(raw[s]) & set(avg[s]))]
                       + [(r2a[s][x], r2r[s][x]) for x in sorted(set(r2r[s]) & set(r2a[s]))] for s in C38_SEEDS]
                d2, ci2 = v22.strat_ci(st2)
                e = {"D": d2, "ci95": ci2, "pairs_per_run": [len(p) for p in st2]}
                out["extension"].update(pooled=e, verdict=three(e, 0.05, "AVERAGING HELPS", "NO GAIN"))
                out["verdict"] = f"UNCERTAIN at 100 pairs per run -> {out['extension']['verdict']} at 200 pairs per run (pre-set extension)"
            else:
                out["extension"]["verdict"] = "WAIT (r2 evaluations: the pre-set extension)"
    rs = [sum(raw[s].values()) for s in C38_SEEDS if len(raw[s]) >= 100]
    av = [sum(avg[s].values()) for s in C38_SEEDS if len(avg[s]) >= 100]
    spread = {}
    for name, v in (("raw_e30", rs), ("avg10", av)):
        if v:
            spread[name] = {"runs": len(v), "mean": round(statistics.mean(v), 2), "range": [min(v), max(v)],
                            "sd": round(statistics.stdev(v), 2) if len(v) > 1 else None, "worst": min(v)}
    out["spread"] = spread
    six = {f"wa{s}": sum(raw[s].values()) for s in C38_SEEDS if len(raw[s]) >= 100}
    for folder, lab in C38_RAW6:
        _, x = success(folder, lab, task)
        if len(x) >= 100:
            six[lab] = sum(x.values())
    out["six_raw_h100_trainings"] = six
    if complete:
        per = {s: sum(avg[s].values()) - sum(raw[s].values()) for s in C38_SEEDS}
        out["expectation_written_before"] = {
            "late oscillation (worst avg10 within 10 of best avg10 and mean avg10 >= mean raw + 5)":
                (max(av) - min(av) <= 10) and (statistics.mean(av) >= statistics.mean(rs) + 5),
            "set early (|avg10 - raw| <= 5 in every run)": all(abs(v) <= 5 for v in per.values()),
            "avg10_minus_raw_per_run": per}
    return out


# ----------------------------------------------------------------------------------------------- card 40
def train_pairs():
    p = HERE / "press_train_pairs.json"
    return {tuple(x) for x in json.loads(p.read_text())["train_pairs"]} if p.exists() else None


def c40():
    out = {"run": "card 40 press_g400 (45 official + 360 generated press_button scenes) against press_fast", "sesoi": 0.15}
    out, order, new, ref = v22._main_rule(out, "press_button", "press_g400_e10", NEW, "press_fast_e30", "e17", 0.15,
                                          "COVERAGE HELPS PRESS", "NOT COVERAGE-LIMITED AT 400")
    desc = {}
    g = press_described(NEW, "press_g400_e10", new)
    rows = g.pop("_rows", {}) or {}
    desc["press_g400_e10"] = g
    pf = press_described("e17", "press_fast_e30")
    pf.pop("_rows", None)
    desc["press_fast_e30"] = pf
    tp = train_pairs()
    if tp is not None and rows:
        cnt = {"present": [0, 0], "absent": [0, 0]}
        for s_, v in rows.items():
            c1, c2 = v.get("card_1"), v.get("card_2")
            if c1 is None or c2 is None:
                continue
            k = "present" if (int(c1), int(c2)) in tp else "absent"
            cnt[k][0] += int(bool(new.get(s_)))
            cnt[k][1] += 1
        desc["by_pair_in_training_demos"] = {k: {"success": a, "scenes": b, "rate": round(a / b, 3) if b else None}
                                             for k, (a, b) in cnt.items()}
        desc["K_train_pairs"] = len(tp)
    for tag in ("e5",):
        _, x = success(NEW, f"press_g400_{tag}", "press_button")
        if x:
            desc[f"described_{tag}"] = compare(x, ref, order)
    o50 = order[:50]
    _, off = success("v23off", "press_g400_e10_off", "press_button")
    if off:
        desc["record_off_1_50"] = compare({k: v for k, v in off.items() if k in set(o50)},
                                          {k: v for k, v in new.items() if k in set(o50)}, o50)
    if new:
        desc["against_87"] = f"{sum(new.values())} vs 87 (pure-WAM best, self-reported)"
    out["described"] = desc
    if len(new) >= 100 and g.get("n1_error"):
        r1, r2 = g["n1_error"]["right"], g["n2_error"]["right"]
        sc = sum(new.values())
        bp = desc.get("by_pair_in_training_demos", {})
        gap = None
        if bp.get("present", {}).get("rate") is not None and bp.get("absent", {}).get("rate") is not None:
            gap = round(100 * (bp["present"]["rate"] - bp["absent"]["rate"]), 1)
        out["expectation_written_before"] = {
            "coverage-limited (button 1 right >= 80, button 2 right >= 60, success >= 45, absent pairs no worse by > 10)":
                r1 >= 80 and r2 >= 60 and sc >= 45 and (gap is None or gap <= 10),
            "not (success within 10 of 26)": abs(sc - 26) <= 10, "present_minus_absent_points": gap}
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension"] = v21.seed_extension(out)
    return out


def c45():
    """Card 45 (plan v23 card 45, registered 12-06 above press_fast_long in gaas_queue.txt, opened by card 40's
    COVERAGE HELPS PRESS at 200 pairs): MAIN D = success(press_g400 e10) - success(press_fast_long e90), paired by
    scene, SESOI +0.15 -> COVERAGE, NOT TRAINING LENGTH / TRAINING LENGTH SUFFICES / UNCERTAIN (pre-set r2 extension:
    press_g400 e10's r2 episodes already exist from card 40's extension; press_fast_long e90 is evaluated with r2)."""
    out = {"run": "card 45 press_fast_long (45 official demos, 90 frame-epochs = press_g400 e10's updates) against "
                  "press_g400 e10", "sesoi": 0.15}
    out, order, new, ref = v22._main_rule(out, "press_button", "press_g400_e10", NEW, "press_fast_long_e90", NEW, 0.15,
                                          "COVERAGE, NOT TRAINING LENGTH", "TRAINING LENGTH SUFFICES")
    desc = {}
    pl = press_described(NEW, "press_fast_long_e90", ref)
    pl.pop("_rows", None)
    desc["press_fast_long_e90"] = pl
    _, pf = success("e17", "press_fast_e30", "press_button")
    if ref and pf:
        desc["press_fast_long_e90_against_press_fast_e30"] = dict(compare(ref, pf, order), success=sum(ref.values()))
    out["described"] = desc
    v21 = _module("v21_verdict", "v21_verdict.py")
    out["seed_extension"] = v21.seed_extension(out)
    return out


# ----------------------------------------------------------------------------------------------- diagnostic 15(a)
D15A = ["v22:press_cd_e30", "v20:press_told_e30", "e17:press_fast_e30", "e17:press_v3c_e30"]


def d15a(items=None):
    out = {"run": "plan v23 diagnostic 15(a) (described): what the presses on button 2 follow", "items": {}}
    for it in items or D15A:
        folder, label = it.split(":", 1)
        d = press_described(folder, label)
        d.pop("_rows", None)
        out["items"][it] = {k: d.get(k) for k in ("lstsq_button2_on_N1_N2_n1", "lstsq_button2_on_N1_N2",
                                                    "lstsq_button1_on_N1", "success", "error", "episodes") if k in d}
    out["expectation_written_before"] = "the coefficient of N2 for button 2 far below 1"
    out["verdict"] = "DESCRIBED" if any(v.get("lstsq_button2_on_N1_N2_n1", {}) and
                                        (v.get("lstsq_button2_on_N1_N2_n1") or {}).get("coef") for v in out["items"].values()) else "PARTIAL"
    return out


# ----------------------------------------------------------------------------------------------- gate / main
def gate(name, part, word):
    f = F / f"V23_{name.upper()}.json"
    d = json.loads(f.read_text()) if f.exists() else {}
    src = d if part in ("-", "") else (d.get(part) or d.get("tasks", {}).get(part, {}))
    v = str(src.get("verdict", ""))
    if word == "NOT_NO_GAIN":
        ok = bool(v) and not v.startswith("WAIT") and final_word(v) != "NO GAIN" and not (v.startswith("UNCERTAIN") and "->" not in v)
    else:
        ok = v.startswith(word) and "->" not in v
    print(f"V23 GATE {name} {part} {word}: verdict '{v}' -> {'release' if ok else 'hold'}")
    return 0 if ok else 3


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name == "gate":
        return gate(sys.argv[2], sys.argv[3], sys.argv[4])
    fns = {"c39": c39, "c38": c38, "c40": c40, "c41": c41, "c42": c42, "c44": c44, "c45": c45, "c46": c46}
    if name == "d15a":
        out = d15a(sys.argv[2:] or None)
    elif name in fns:
        out = fns[name]()
    else:
        print(__doc__)
        return 2
    (F / f"V23_{name.upper()}.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:4000])
    print(f"V23 {name.upper()}: {out['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
