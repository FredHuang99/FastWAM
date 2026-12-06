#!/usr/bin/env python3
"""Plan v24 diagnostic 21 (tonight-doc section 3; Fable 12-07), described only, written 12-07 02:xx (Opus) before any
of its numbers was computed. Read-only on the episodes; CPU (part (d) is an A40 closed loop, read here).

Question: of press_g400 e10's remaining failures, how many are "the record had not caught up when the model decided"
and how many "counted right but did not stop"? Runs: press_g400 e10 (closed_loop/v23 default noise + closed_loop/r2,
200 episodes) beside press_fast e30 (e17 + r2, 200 episodes).

Check 41 (before the rest): the true press moment is the simulator's button counter (press_cnt_1 / press_cnt_2 /
press_cnt_check_button in executed_actions.jsonl objects_after; row i = frame i + 1), as in press_ledger_audit.py;
reported per run as the share of episodes that carry the counters (if not all: those episodes are left out).
The record the model was given at each decision: decisions.jsonl "ledger" [frame, arm, kind, confirmed]; a registered
press is "recorded" by the ledger 'bottom' within +-10 frames (press_ledger_audit's one-to-one matching).

  (a) per button, first press and second-and-later presses: frames from the true press (t) to the first decision that
      shows it (t_vis), split as a = t_bot - t, b = t_conf - t_bot (the detector waiting for the rise), c = t_vis -
      t_conf (waiting for the next decision); never recorded counted apart. Training demos, the same quantity as far as
      it exists there: b = confirmed - frame of every 'bottom' of the events file the model trained on
      (events_press_button_fast.json + events_press_button_fast_g360.json), first bottom of a demo and later ones (a
      demo has no button counter, so a is not defined; c does not exist in training: a sample at anchor t sees the
      events confirmed before t).
  (b) every over-press (an extra press of button k after the card_k-th one, before the robot moves to another button):
      at the decision that started it -- the last decision at or before x - 16 (two decision periods before the extra
      press registered, the O3-chain convention of press_timing_audit.py; x - 8 reported beside it) -- how many presses
      of button k the record showed and how many had truly happened; "record one short" = true - shown = 1.
      Split by button and by card (N_k <= 2, >= 3).
  (c) button 1 right by N1 = 1, 2, >= 3 (closed_loop_stages n1_error at the first confirm press, as V23_C40.json).
  (d) press_g400 e10 with the true counts in the record at zero delay (MWAM_LEDGER=oracle: privileged information,
      a diagnostic only, never a main-table entry), scenes 1-50 (closed_loop/d21, label press_g400_e10_oracle), paired
      with press_g400 e10 on the same scenes.
  Check 50 column (frames per press, demos against closed loop): the frames between two consecutive 'bottom' entries
      of the same arm -- in the demos' events file, and in the last decision's record of each closed-loop episode
      (the same detector) -- plus, closed loop only, the frames between consecutive true presses of the same button.

Written before (tonight-doc, [inferred]): if it is late writing, in the over-presses of scenes with N1 <= 2 the record
shows one press fewer than the truth at the decision in 70 % or more; (d) gains 8 or more on scenes 1-50.
Decision tree (plan v24b part 5 section 4): either holds -> condition_met true (the test-time "write the first press
at its bottom" version comes next, described; tell the user); neither -> "not late writing".
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/diag21_press.py      -> outputs/fullft/DIAG21.json
  ... diag21_press.py --selftest
"""
from __future__ import annotations

import importlib.util
import json
import statistics
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("press_ledger_audit", HERE / "press_ledger_audit.py")
pla = importlib.util.module_from_spec(_s)
_s.loader.exec_module(pla)
R = pla.R
O = pla.O
F = R / "outputs/fullft"
RUNS = {"press_g400_e10": ["v23:press_g400_e10", "r2:press_g400_e10"],
        "press_fast_e30": ["e17:press_fast_e30", "r2:press_fast_e30"]}
DEMO_EVENTS = ["events_press_button_fast.json", "events_press_button_fast_g360.json"]


def med(v):
    return round(statistics.median(v), 1) if v else None


def quart(v):
    if len(v) < 4:
        return None
    q = statistics.quantiles(v, n=4)
    return [round(q[0], 1), round(q[2], 1)]


def episode(d: Path) -> dict:
    rows = pla.read_jsonl(d / "executed_actions.jsonl")
    decisions = pla.read_jsonl(d / "decisions.jsonl")
    first = (rows[0].get("objects_before") or {}) if rows else {}
    after = [r.get("objects_after") or {} for r in rows]
    has_counters = any(c in first or any(c in a for a in after[:3]) for c, _, _ in pla.COUNTERS)
    card = {}
    for k in (1, 2):
        name = f"card_id_{k}"
        card[k] = first.get(name) if first.get(name) is not None else next(
            (a[name] for a in after if a.get(name) is not None), None)
    presses, prev = [], {c: int(first.get(c) or 0) for c, _, _ in pla.COUNTERS}
    for i, a in enumerate(after):
        for c, _, b in pla.COUNTERS:
            v = int(a.get(c) or 0)
            for _ in range(max(0, v - prev[c])):
                presses.append({"frame": i + 1, "button": b})
            prev[c] = max(prev[c], v)
    presses.sort(key=lambda p: (p["frame"], p["button"]))
    bottoms, shown, last_ledger = {}, [], []
    for dd in decisions:
        keys = set()
        for e in dd.get("ledger") or []:
            frame, arm, kind, confirmed = int(e[0]), int(e[1]), e[2], int(e[3])
            if kind != "bottom":
                continue
            keys.add((frame, arm))
            bottoms.setdefault((frame, arm), {"confirmed": confirmed, "visible": int(dd["frame_id"])})
        shown.append((int(dd["frame_id"]), keys))
        last_ledger = dd.get("ledger") or last_ledger
    shown.sort(key=lambda x: x[0])
    free = sorted(bottoms)
    idx = {1: 0, 2: 0, 3: 0}
    for p in presses:
        idx[p["button"]] += 1
        p["index"] = idx[p["button"]]
        p["bottom"] = None
        if p["button"] == 3:
            continue
        cand = [k for k in free if abs(k[0] - p["frame"]) <= pla.W]
        if cand:
            k = min(cand, key=lambda k: (abs(k[0] - p["frame"]), k[0]))
            free.remove(k)
            p["bottom"] = k
            p["t_bot"], p["t_conf"], p["t_vis"] = k[0], bottoms[k]["confirmed"], bottoms[k]["visible"]

    def keys_at(cutoff):
        last = set()
        for f, keys in shown:
            if f <= cutoff:
                last = keys
            else:
                break
        return last

    lags = []
    for p in presses:
        if p["button"] not in (1, 2):
            continue
        row = {"button": p["button"], "first": p["index"] == 1}
        if p["bottom"] is None:
            row["never"] = True
        else:
            row.update(never=False, a=p["t_bot"] - p["frame"], b=p["t_conf"] - p["t_bot"], c=p["t_vis"] - p["t_conf"],
                       total=p["t_vis"] - p["frame"])
        lags.append(row)
    overs = []
    for k in (1, 2):
        c = card.get(k)
        mine = [p for p in presses if p["button"] == k]
        if c is None or len(mine) <= int(c):
            continue
        c = int(c)
        T = mine[c - 1]["frame"]
        leave = next((p["frame"] for p in presses if p["frame"] > T and p["button"] != k), 10 ** 9)
        for x in mine[c:]:
            if x["frame"] >= leave:
                break
            row = {"button": k, "card": c, "frame": x["frame"], "j": x["index"] - c}
            for lag in (16, 8):
                cut = x["frame"] - lag
                true = sum(p["frame"] <= cut for p in mine)
                vis = keys_at(cut)
                shown_n = sum(p["frame"] <= cut and p["bottom"] is not None and p["bottom"] in vis for p in mine)
                row[f"at_minus{lag}"] = {"true": true, "shown": shown_n, "short_by": true - shown_n}
            overs.append(row)
    same_arm = []
    bl = sorted((int(e[1]), int(e[0])) for e in last_ledger if e[2] == "bottom")
    for (a1, f1), (a2, f2) in zip(bl, bl[1:]):
        if a1 == a2:
            same_arm.append(f2 - f1)
    btn = []
    for k in (1, 2):
        mine = [p["frame"] for p in presses if p["button"] == k]
        btn += [b - a for a, b in zip(mine, mine[1:])]
    return {"seed": d.name.split("_", 1)[1], "counters": has_counters, "card": card, "lags": lags, "overs": overs,
            "ledger_same_arm_gaps": same_arm, "true_press_gaps": btn}


def episodes(item):
    folder, label = item.split(":", 1)
    root = O / "closed_loop" / folder / label / "on" / pla.TASK
    out = []
    for d in sorted(root.glob("seed_*")) if root.exists() else []:
        if d.name.split("_", 1)[1].isdigit() and (d / "result.json").exists() and (d / "decisions.jsonl").exists() \
                and (d / "executed_actions.jsonl").exists():
            out.append(episode(d))
    return out


def lag_table(lags):
    out = {}
    for b in (1, 2):
        for first in (True, False):
            sel = [x for x in lags if x["button"] == b and x["first"] == first]
            rec = [x for x in sel if not x["never"]]
            out[f"button{b}_{'first' if first else 'later'}"] = {
                "presses": len(sel), "never_recorded": len(sel) - len(rec),
                **{k: {"median": med([x[k] for x in rec]), "iqr": quart([x[k] for x in rec])}
                   for k in ("a", "b", "c", "total")}}
    return out


def over_table(overs):
    out = {}
    for b in (1, 2):
        for name, lo, hi in (("card_le2", 1, 2), ("card_ge3", 3, 99)):
            sel = [x for x in overs if x["button"] == b and lo <= x["card"] <= hi]
            cell = {"over_presses": len(sel)}
            for lag in (16, 8):
                s = [x[f"at_minus{lag}"]["short_by"] for x in sel]
                cell[f"at_minus{lag}"] = {"record_one_short": sum(v == 1 for v in s), "record_equal": sum(v == 0 for v in s),
                                          "record_short_2plus": sum(v >= 2 for v in s),
                                          "share_one_short": round(sum(v == 1 for v in s) / len(s), 3) if s else None}
            out[f"button{b}_{name}"] = cell
    return out


def demo_side():
    out = {"files": {}, "b_first": [], "b_later": [], "same_arm_gaps": []}
    for name in DEMO_EVENTS:
        p = F / "events" / name
        if not p.exists():
            out["files"][name] = "missing"
            continue
        v = json.loads(p.read_text())
        eps = v.get("episodes", v)
        out["files"][name] = len(eps)
        for evs in eps.values():
            bots = sorted((e for e in evs if e.get("kind") == "bottom"), key=lambda e: int(e["frame"]))
            for i, e in enumerate(bots):
                (out["b_first"] if i == 0 else out["b_later"]).append(int(e.get("confirmed", e["frame"])) - int(e["frame"]))
            by = {}
            for e in bots:
                by.setdefault(int(e["arm"]), []).append(int(e["frame"]))
            for fr in by.values():
                out["same_arm_gaps"] += [b - a for a, b in zip(fr, fr[1:])]
    return {"files": out["files"],
            "b_first_bottom": {"n": len(out["b_first"]), "median": med(out["b_first"]), "iqr": quart(out["b_first"])},
            "b_later_bottoms": {"n": len(out["b_later"]), "median": med(out["b_later"]), "iqr": quart(out["b_later"])},
            "same_arm_bottom_gap": {"n": len(out["same_arm_gaps"]), "median": med(out["same_arm_gaps"]),
                                    "iqr": quart(out["same_arm_gaps"])}}


def by_n1(folder, label):
    dv_spec = importlib.util.spec_from_file_location("deed_verdict", HERE / "deed_verdict.py")
    dv = importlib.util.module_from_spec(dv_spec)
    dv_spec.loader.exec_module(dv)
    rows = dv.press_rows(folder, label)
    out = {}
    for v in rows.values():
        n1 = v.get("card_1")
        if n1 is None:
            continue
        k = "1" if int(n1) == 1 else "2" if int(n1) == 2 else "3+"
        c = out.setdefault(k, {"scenes": 0, "button1_right": 0, "success": 0})
        c["scenes"] += 1
        c["button1_right"] += int(v.get("n1_error") == 0)
        c["success"] += int(bool(v.get("success")))
    return out


def part_d():
    spec = importlib.util.spec_from_file_location("deed_verdict", HERE / "deed_verdict.py")
    dv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dv)
    order, ref = dv.success("v23", "press_g400_e10", pla.TASK)
    _, new = dv.success("d21", "press_g400_e10_oracle", pla.TASK)
    keep = [s for s in order[:50] if s in new and s in ref]
    if not keep:
        return {"finished": len(new), "scenes": 0}
    c = dv.compare({s: new[s] for s in keep}, {s: ref[s] for s in keep}, keep)
    c["finished"] = len(new)
    c["gain"] = c["new"] - c["ref"]
    return c


def run():
    out = {"run": "plan v24 diagnostic 21 (described): press_g400 e10's remaining errors, late writing or not",
           "runs": {}, "training_demos": demo_side()}
    for name, items in RUNS.items():
        eps = [e for it in items for e in episodes(it)]
        good = [e for e in eps if e["counters"]]
        lags = [x for e in good for x in e["lags"]]
        overs = [x for e in good for x in e["overs"]]
        gaps = [x for e in good for x in e["ledger_same_arm_gaps"]]
        tgaps = [x for e in good for x in e["true_press_gaps"]]
        folder, label = items[0].split(":", 1)
        try:
            n1 = by_n1(folder, label)
        except Exception as e:                                          # noqa: BLE001
            n1 = {"error": f"{type(e).__name__}: {e}"}
        out["runs"][name] = {
            "items": items, "episodes": len(eps), "check41_with_counters": len(good),
            "a_lags": lag_table(lags), "b_over_presses": over_table(overs), "c_by_N1_default_noise": n1,
            "check50_closed_loop": {
                "ledger_same_arm_bottom_gap": {"n": len(gaps), "median": med(gaps), "iqr": quart(gaps)},
                "true_same_button_press_gap": {"n": len(tgaps), "median": med(tgaps), "iqr": quart(tgaps)}}}
    try:
        out["d_oracle_record_1_50"] = part_d()
    except Exception as e:                                              # noqa: BLE001
        out["d_oracle_record_1_50"] = {"error": f"{type(e).__name__}: {e}", "scenes": 0}
    g = out["runs"].get("press_g400_e10", {})
    cell = ((g.get("b_over_presses") or {}).get("button1_card_le2") or {}).get("at_minus16") or {}
    d = out["d_oracle_record_1_50"]
    late = cell.get("share_one_short") is not None and cell["share_one_short"] >= 0.70
    gain = d.get("scenes", 0) >= 50 and d.get("gain", 0) >= 8
    out["expectation_written_before"] = {"N1 <= 2 over-presses: record one short at the decision in >= 70 %": late,
                                         "(d) gains >= 8 on scenes 1-50": gain if d.get("scenes", 0) >= 50 else None}
    out["condition_met"] = bool(late or gain)
    out["notify_user"] = out["condition_met"]
    out["verdict"] = ("DESCRIBED" if d.get("scenes", 0) >= 50 else "PARTIAL (d not complete)")
    return out


def selftest():
    """A synthetic episode: card (1, 2); button 1 pressed twice (one extra), the first press recorded late."""
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "seed_7"
        d.mkdir()
        rows, cnt = [], {"press_cnt_1": 0, "press_cnt_2": 0, "press_cnt_check_button": 0}
        presses = {20: "press_cnt_1", 40: "press_cnt_1", 70: "press_cnt_2", 90: "press_cnt_2", 110: "press_cnt_check_button"}
        for i in range(120):
            if i + 1 in presses:
                cnt[presses[i + 1]] += 1
            a = dict(cnt, card_id_1=1, card_id_2=2)
            rows.append({"objects_before": {"card_id_1": 1, "card_id_2": 2, "press_cnt_1": 0, "press_cnt_2": 0,
                                            "press_cnt_check_button": 0} if i == 0 else None, "objects_after": a})
        (d / "executed_actions.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
        # bottoms: press 20 confirmed 26 (shown from decision 32), press 40 shown 48, 70 shown 80, 90 shown 96
        led = []
        decs = []
        for f in range(0, 120, 8):
            vis = [[20, 0, "bottom", 26]] if f >= 32 else []
            vis += [[40, 0, "bottom", 44]] if f >= 48 else []
            vis += [[70, 1, "bottom", 74]] if f >= 80 else []
            vis += [[90, 1, "bottom", 94]] if f >= 96 else []
            decs.append({"frame_id": f, "ledger": vis})
        (d / "decisions.jsonl").write_text("\n".join(json.dumps(x) for x in decs) + "\n")
        (d / "result.json").write_text(json.dumps({"success": False}))
        e = episode(d)
    lt = lag_table(e["lags"])
    assert lt["button1_first"]["total"]["median"] == 12, lt["button1_first"]
    assert lt["button2_later"]["total"]["median"] == 6, lt["button2_later"]
    ov = e["overs"]
    assert len(ov) == 1 and ov[0]["button"] == 1 and ov[0]["frame"] == 40, ov
    # at 40 - 16 = 24: true 1 press (20), the record shows none (visible from 32) -> one short
    assert ov[0]["at_minus16"] == {"true": 1, "shown": 0, "short_by": 1}, ov[0]
    assert ov[0]["at_minus8"] == {"true": 1, "shown": 1, "short_by": 0}, ov[0]
    ot = over_table(ov)
    assert ot["button1_card_le2"]["at_minus16"]["share_one_short"] == 1.0
    assert e["ledger_same_arm_gaps"] == [20, 20] and e["true_press_gaps"] == [20, 20], e
    print("SELFTEST PASS")
    return 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    out = run()
    path = F / "DIAG21.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:3000])
    print(f"DIAG21: {out['verdict']}; condition_met {out['condition_met']} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
