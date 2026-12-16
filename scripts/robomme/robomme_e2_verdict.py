#!/usr/bin/env python3
"""Paper prep E2 (12-15, Opus; user approved the paper-prep plan 15:01): null events on our RoboMME models -- does a
memory indexed by body events (no time stamps) resist the "phantom progress" that Zhang & An (arXiv 2611.14488) find in
memories filled by time? Registered here before any null-event episode (scripts/robomme/robomme_e2_verdict.py, with the
queue tasks gen_v25_tasks.py e2). Descriptive of trained models; nothing is retrained.

Models: card 43's three R2 arms, one architecture, one recipe, the same data (PickXtimes + BinFill, LIBERO base, e20,
new H200): ar (three frames: 0, t-16, t-32), arprop (three frames + the body record: gripper close / open and height
events as text, no time stamp), clock (three frames + clock tokens: the joint readings of frames sampled uniformly
over the elapsed time, each with a sinusoidal time stamp; history.py arclk -- 12-16 wording fix asked by the paper
skeleton H-16, the earlier "elapsed step count" was wrong; nothing below changes). A40, the resident RoboMME client,
RoboMME's 50 test episodes, execute 8, 1300 policy steps, noise default and MWAM_NOISE_SALT=r2 (100 pairs).
Null events (robomme_client.null_actions; their protocol, Sec. 3 / A): at the first chunk boundary after policy steps
48 and 160, 100 environment steps (5 s) of pause (hold the last ee_pose target) or fidget (the held target rotated
about the gripper's own z axis, +-0.3 rad, two cycles); visible (V): the frames reach the policy and the frame index
advances; hidden (H): executed, never sent, the index does not advance. Labels:
  none  robomme_r2_<arm>_e20_<Task>[_r2|_r3]               (card 43's runs, 12-07 / 12-08)
  event robomme_r2_<arm>_e20_<Task>_<kind><V|H>[_r2|_r3]
Reading per arm and kind on PickXtimes (MAIN; BinFill described with the same numbers):
  D_V = success(V) - success(none), paired by (episode, noise); paired bootstrap 95 % CI (10,000, seed 0).
  HURT if the CI's upper end < 0; ROBUST if its lower end > -0.10 (any loss smaller than 0.10); otherwise UNCERTAIN,
  then the pre-set extension (salt r3 for the event, and for "none" where it is missing: clock) at 150 pairs.
  THROUGH MEMORY (asked only when HURT): D_HV = success(H) - success(V) with CI lower end > 0 (hiding the frames gives
  the success back, so the loss goes through what the policy remembers).
  Paper sentence (written before): "same architecture and data: the body record resists null events and the clock
  does not" needs arprop ROBUST under pause AND clock HURT under pause; otherwise reported as measured.
  Smallest loss of interest 0.10 rather than the project's 0.15: the arms' no-event success is 15-30 / 100, so 0.15
  would ask for near-total collapse.
Written before (12-15): clock HURT under pause and THROUGH MEMORY; arprop ROBUST under pause and fidget (neither moves
the gripper command or reaches a height turn); ar ROBUST or UNCERTAIN (no long memory to fool); the clock's failures
under pause mostly early (fewer repetitions done than asked, from the decisions' gripper closes - 1).
  python3 scripts/robomme/robomme_e2_verdict.py                     -> outputs/fullft/E2_NULL_EVENTS.json (+ printed)
  python3 scripts/robomme/robomme_e2_verdict.py --due <arm> <kind>  -> exit 0 if that cell's extension is due, else 3
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[2]
CL = R / "outputs/robomme/closed_loop"
OUT = R / "outputs/fullft/E2_NULL_EVENTS.json"
ARMS, KINDS, TASKS = ("ar", "arprop", "clock"), ("pause", "fidget"), ("PickXtimes", "BinFill")
SESOI, EPISODES = 0.10, 50

spec = importlib.util.spec_from_file_location("robomme_r2_verdict", R / "scripts/robomme/robomme_r2_verdict.py")
r2v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r2v)
a1 = r2v.a1


def label(arm, task, cond="", salt=""):
    return f"robomme_r2_{arm}_e20_{task}" + (f"_{cond}" if cond else "") + (f"_{salt}" if salt else "")


def rows(arm, task, cond="", salt=""):
    p = CL / label(arm, task, cond, salt) / "episodes.jsonl"
    out = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if ln.strip():
                r = json.loads(ln)
                out[int(r["episode"])] = r
    return out


def pairs(arm, task, cond_a, cond_b, salts):
    a, b = [], []
    for s in salts:
        ra, rb = rows(arm, task, cond_a, s), rows(arm, task, cond_b, s)
        for ep in sorted(set(ra) & set(rb)):
            a.append(bool(ra[ep].get("success")))
            b.append(bool(rb[ep].get("success")))
    return a, b


def compare(a, b):
    if not a:
        return {"pairs": 0}
    d, lo, hi = a1.paired_ci(a, b)
    return {"pairs": len(a), "a": sum(a), "b": sum(b), "D": round(d, 4), "ci95": [round(lo, 4), round(hi, 4)]}


def word(c):
    if c.get("pairs", 0) == 0:
        return "WAIT"
    if c["ci95"][1] < 0:
        return "HURT"
    if c["ci95"][0] > -SESOI:
        return "ROBUST"
    return "UNCERTAIN"


def cell(arm, task, kind):
    out = {}
    salts = ("", "r2")
    v = compare(*pairs(arm, task, kind + "V", "", salts))
    out["visible_vs_none_100"] = v
    if v.get("pairs", 0) < 2 * EPISODES:
        out.update(verdict=f"WAIT ({v.get('pairs', 0)} / {2 * EPISODES} pairs)", extension_due=False)
        final = None
    else:
        w = word(v)
        final = (w, v)
        if w == "UNCERTAIN":
            v3 = compare(*pairs(arm, task, kind + "V", "", salts + ("r3",)))
            out["extension_due"] = v3["pairs"] < 3 * EPISODES
            if v3["pairs"] >= 3 * EPISODES:
                out["visible_vs_none_150"] = v3
                final = (word(v3), v3)
                out["verdict"] = f"UNCERTAIN at 100 pairs -> {final[0]} at 150 pairs (pre-set extension)"
            else:
                out["verdict"] = f"UNCERTAIN at 100 pairs -> WAIT (r3: {v3['pairs'] - 2 * EPISODES} / {EPISODES})"
                final = None
        else:
            out.update(verdict=w, extension_due=False)
    h = compare(*pairs(arm, task, kind + "H", "", salts))
    out["hidden_vs_none_100"] = h
    hv = compare(*pairs(arm, task, kind + "H", kind + "V", salts))
    out["hidden_vs_visible_100"] = hv
    if final is not None and final[0] == "HURT":
        out["through_memory"] = bool(hv.get("pairs", 0) >= 2 * EPISODES and hv["ci95"][0] > 0)
    out["final"] = final[0] if final else None
    out["described"] = described(arm, task, kind)
    return out


def described(arm, task, kind):
    d = {}
    for cond in ("", kind + "V", kind + "H"):
        for s in ("", "r2", "r3"):
            rr = rows(arm, task, cond, s)
            if not rr:
                continue
            ev = [e for r in rr.values() for e in r.get("null_events", [])]
            d[(cond or "none") + (f"_{s}" if s else "")] = {
                "finished": len(rr), "success": sum(bool(r.get("success")) for r in rr.values()),
                "status": dict(Counter(str(r.get("status")) for r in rr.values())),
                "asked_x_done": asked_done(label(arm, task, cond, s), rr),
                "events": len(ev), "eef_moved_max_m": max([e.get("moved_m", 0.0) for e in ev], default=None),
                "grip_changed": sum(e.get("grip_before") != e.get("grip_after") for e in ev)}
    return d


def asked_done(lab, rr):
    p = CL / lab / "decisions.jsonl"
    seq = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if ln.strip():
                x = json.loads(ln)
                seq.setdefault(int(x["episode"]), []).extend(float(a[-1]) for a in (x.get("actions") or [])[:8])
    early = extra = exact = 0
    for e, g in seq.items():
        is_open, n = True, 0
        for x in g:
            if is_open and x < -0.3:
                is_open, n = False, n + 1
            elif not is_open and x > 0.3:
                is_open = True
        asked = r2v.n_of(rr[e].get("goal")) if e in rr else None
        if asked is None or rr[e].get("success"):
            continue
        done = max(0, n - 1)
        early += done < asked
        extra += done > asked
        exact += done == asked
    return {"failures_early": early, "failures_extra": extra, "failures_exact_count": exact}


def main(argv):
    if argv[:1] == ["--due"]:
        if len(argv) != 3 or argv[1] not in ARMS or argv[2] not in KINDS:
            print(__doc__)
            return 2
        c = cell(argv[1], "PickXtimes", argv[2])
        due = bool(c.get("extension_due"))
        print(f"E2 {argv[1]} {argv[2]}: r3 {'DUE' if due else 'not due'} ({c.get('verdict')})")
        return 0 if due else 3
    res = {"what": "paper prep E2: null events on card 43's three RoboMME arms (registered 12-15)", "sesoi": SESOI,
           "PickXtimes_MAIN": {}, "BinFill_described": {}}
    for arm in ARMS:
        for kind in KINDS:
            res["PickXtimes_MAIN"][f"{arm}_{kind}"] = cell(arm, "PickXtimes", kind)
            res["BinFill_described"][f"{arm}_{kind}"] = cell(arm, "BinFill", kind)
    m = res["PickXtimes_MAIN"]
    a, c = m["arprop_pause"]["final"], m["clock_pause"]["final"]
    res["paper"] = ("WAIT" if a is None or c is None else
                    "BODY RECORD RESISTS, CLOCK DOES NOT" if a == "ROBUST" and c == "HURT" else
                    f"AS MEASURED (arprop pause {a}, clock pause {c})")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    for k, v in m.items():
        print(f"E2 PickXtimes {k}: {v.get('verdict')} | V {v['visible_vs_none_100'].get('D')} "
              f"H {v['hidden_vs_none_100'].get('D')}" + (f" | through memory {v['through_memory']}"
                                                         if "through_memory" in v else ""))
    print(f"E2 paper: {res['paper']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
