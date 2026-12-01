#!/usr/bin/env python3
"""Plan v23 diagnostics 16-19 (tonight-doc 6.5; Fable 12-01), described only, written 12-01 (Opus) before any of
their episodes. A40, official seed-42 banks (diagnostic 19: the seed-0 bank), default noise. Each report never fails
on missing / empty arms (zero pairs -> "scenes": 0; WAIT / PARTIAL in the verdict field).
  d16   rearr_joint3 e30 (closed_loop/v22) on rearrange 1-50 and swapT_joint3 e30 (closed_loop/v20) on swap_T 1-50:
        record off / first frame masked / the two near frames masked (closed_loop/d16, labels <label>_off / _mfirst /
        _mnear), success and paired counts against the unmodified episodes of the same scenes; rearrange classes.
        Written before: rearrange record off -> "pressed twice" >= 30/50; swap_T record off changes success by < 5,
        first frame masked collapses it (single-task: 24 vs 26 and 11 vs 26).
        Decision tree (v23b part 5 section 3): rearrange off "pressed twice" >= 30 -> "after co-training rearrange still
        reads the record"; rearrange off success change < 5 -> "does not read it" (FableQueue); swap_T off change < 5 ->
        "the gain is practice"; swap_T off drops >= 10 -> FableQueue (switch-back condition 8).
  d17   obs_s1600 e10 (8 executed steps, closed_loop/v21) and obs_cf800 e10 (16 executed steps, closed_loop/d8 label
        obs_cf800_e10_x16) on observe_and_pickup 1-50 with the first frame masked (closed_loop/d17). Written before:
        45/50 -> <= 12/50 (blind pick 10/50). Tree: <= 12 chain link 8 complete; 13-19 "partly the first frame";
        >= 20 STOP, tell the user (another cue leaks in).
  d18   swapT_joint3 e30 with 50 denoising steps (closed_loop/d18, --steps 50), swap_T 1-50; gate (diagnostic 8's rule):
        >= 8 more successes than the unmodified episodes on 1-50 -> 51-100 (exit 0), else exit 3; report100.
  d19   see d19() (the seed-0 bank).
  python3 scripts/fullft/diag_v23.py d16 | d17 | d18 | d18gate | d19   -> outputs/fullft/DIAG_V23_<D16|D17|D18|D19>.json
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
dv = v20.dv
success = dv.success


def compare(new, ref, order):
    common = [x for x in order if x in new and x in ref]
    if not common:
        return {"scenes": 0, "new": 0, "ref": 0, "D": None, "ci95": None, "only_new": 0, "only_ref": 0}
    return dv.compare(new, ref, common)


def first50(folder, label, task):
    order, s = success(folder, label, task)
    o = order[:50]
    return o, {k: v for k, v in s.items() if k in set(o)}


def classes(folder, label, task, keep):
    if task != "rearrange_blocks":
        return None
    c = v20.rearr_classes(folder, label)
    return dict(Counter(v for k, v in c.items() if int(k) in keep or str(k) in {str(x) for x in keep}))


def arm(folder, label, task, ref, order):
    _, s = first50(folder, label, task)
    row = {"label": f"{folder}:{label}", "finished": len(s), "success": sum(s.values()),
           "paired_vs_unmodified": compare(s, ref, order)}
    cl = classes(folder, label, task, set(order))
    if cl is not None and s:
        row["classes"] = cl
    return row, s


def d16():
    out = {"run": "plan v23 diagnostic 16 (described): co-trained models, record off / first / near frames masked, "
                  "scenes 1-50", "models": {}}
    for task, folder, label in (("rearrange_blocks", "v22", "rearr_joint3_e30"), ("swap_T", "v20", "swapT_joint3_e30")):
        order, ref = first50(folder, label, task)
        m = {"unmodified": {"label": f"{folder}:{label}", "finished": len(ref), "success": sum(ref.values())}}
        cl = classes(folder, label, task, set(order))
        if cl is not None:
            m["unmodified"]["classes"] = cl
        for mode in ("off", "mfirst", "mnear"):
            m[mode], _ = arm("d16", f"{label}_{mode}", task, ref, order)
        out["models"][task] = m
    rr, ts = out["models"]["rearrange_blocks"], out["models"]["swap_T"]
    done = all(v.get("finished", 0) >= 50 for t in (rr, ts) for v in t.values())
    reading = {}
    twice = rr["off"].get("classes", {}).get("pressed twice or more (after step 1 was complete)", 0)
    if rr["off"]["finished"] >= 50:
        reading["rearrange_off_pressed_twice"] = twice
        reading["rearrange"] = ("still reads the record (pressed twice >= 30/50)" if twice >= 30 else
                                "does not read the record (success change < 5)"
                                if abs(rr["off"]["success"] - rr["unmodified"]["success"]) < 5 else "between the branches")
    if ts["off"]["finished"] >= 50:
        ch = ts["off"]["success"] - ts["unmodified"]["success"]
        reading["swap_T_off_change"] = ch
        reading["swap_T"] = ("the gain is practice, not the record (change < 5)" if abs(ch) < 5 else
                             "co-training taught swap_T to read the record (drop >= 10): FableQueue, condition 8"
                             if ch <= -10 else "between the branches")
    if ts["mfirst"]["finished"] >= 50:
        reading["swap_T_first_masked"] = f"{ts['mfirst']['success']} vs {ts['unmodified']['success']}"
    out["reading"] = reading
    out["expectation_written_before"] = {"rearrange_off_pressed_twice_ge_30": twice >= 30 if rr["off"]["finished"] else None,
                                         "swap_T_off_change_lt_5": abs(ts["off"]["success"] - ts["unmodified"]["success"]) < 5
                                         if ts["off"]["finished"] else None}
    out["verdict"] = "DESCRIBED" if done else "PARTIAL"
    return out


def d17():
    out = {"run": "plan v23 diagnostic 17 (described): find-same with generated scenes, first frame masked, scenes 1-50",
           "models": {}}
    worst = None
    for name, folder, label, x in (("obs_s1600_e10", "v21", "obs_s1600_e10", 8), ("obs_cf800_e10", "d8", "obs_cf800_e10_x16", 16)):
        order, ref = first50(folder, label, "observe_and_pickup")
        row, s = arm("d17", f"{label}_mfirst", "observe_and_pickup", ref, order)
        row["unmodified"] = {"label": f"{folder}:{label}", "finished": len(ref), "success": sum(ref.values()),
                             "executed_steps": x}
        if row["finished"] >= 50:
            k = row["success"]
            row["reading"] = ("chain link 8 complete (<= 12/50)" if k <= 12 else
                              "partly the first frame (13-19/50): FableQueue" if k < 20 else
                              "STOP: another cue leaks in (>= 20/50): tell the user")
            worst = k if worst is None else max(worst, k)
        out["models"][name] = row
    out["blind_pick_1_50"] = 10
    out["notify_user"] = worst is not None and worst >= 20
    out["verdict"] = "DESCRIBED" if all(v["finished"] >= 50 for v in out["models"].values()) else "PARTIAL"
    return out


def d18gate():
    order, ref = first50("v20", "swapT_joint3_e30", "swap_T")
    _, s = first50("d18", "swapT_joint3_e30_s50", "swap_T")
    c = compare(s, ref, order)
    gain = c["new"] - c["ref"]
    ok = len(s) >= 50 and gain >= 8
    print(f"D18 GATE: 50 steps {c['new']} vs {c['ref']} on {c['scenes']} scenes (gain {gain}) -> {'51-100' if ok else 'stop'}")
    return 0 if ok else 3


def d18():
    order, ref = success("v20", "swapT_joint3_e30", "swap_T")
    _, s = success("d18", "swapT_joint3_e30_s50", "swap_T")
    o50 = order[:50]
    out = {"run": "plan v23 diagnostic 18(a) (described): swapT_joint3 e30, 50 denoising steps",
           "scenes_1_50": compare({k: v for k, v in s.items() if k in set(o50)}, ref, o50),
           "finished": len(s)}
    out["gain_1_50"] = (out["scenes_1_50"]["new"] - out["scenes_1_50"]["ref"]) if out["scenes_1_50"]["scenes"] else None
    out["reaches_line"] = out["gain_1_50"] is not None and out["gain_1_50"] >= 8
    if len(s) >= 100:
        out["scenes_1_100"] = compare(s, ref, order)
        out["notify_user"] = bool(out["reaches_line"])
    out["verdict"] = "DESCRIBED" if (len(s) >= 100 or (len(s) >= 50 and not out["reaches_line"])) else "PARTIAL"
    return out


D19 = [("rearrange_blocks", "rearr_joint3_e30", "v22", 8), ("swap_T", "swapT_joint3_e30", "v20", 8),
       ("observe_and_pickup", "obs_s1600_e10", "v21", 8), ("observe_and_pickup", "obs_ar_e30", "e6", 8)]


def d19():
    """Seed-0 bank (closed_loop/scenes_seed0_n100_<task>, built by official_scenes.py --eval-seed 0 after check 32):
    each model on its own task 1-100 (closed_loop/d19, labels <label>_s0), beside its seed-42 success. Only reported;
    the bank is never used to choose anything (automation item 9). Tree: any model 10 or more points from its seed-42
    number -> switch-back condition 6, tell the user."""
    out = {"run": "plan v23 diagnostic 19 (described): the evaluation-seed-0 bank", "models": {}}
    notify = False
    for task, label, folder, x in D19:
        _, s42 = success(folder, label, task)
        f0 = dv.O / "d19" / f"{label}_s0" / "on" / task
        rows = {}
        if f0.exists():
            for d in f0.glob("seed_*/result.json"):
                rows[d.parent.name] = int(bool(json.loads(d.read_text()).get("success")))
        row = {"seed42": {"label": f"{folder}:{label}", "finished": len(s42), "success": sum(s42.values())},
               "seed0": {"finished": len(rows), "success": sum(rows.values())}, "executed_steps": x}
        if len(rows) >= 100 and len(s42) >= 100:
            row["difference"] = row["seed0"]["success"] - row["seed42"]["success"]
            notify |= abs(row["difference"]) >= 10
        out["models"][f"{task}:{label}"] = row
    out["notify_user"] = notify
    out["verdict"] = "DESCRIBED" if all(v["seed0"]["finished"] >= 100 for v in out["models"].values()) else "PARTIAL"
    return out


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name == "d18gate":
        return d18gate()
    fns = {"d16": d16, "d17": d17, "d18": d18, "d19": d19}
    if name not in fns:
        print(__doc__)
        return 2
    out = fns[name]()
    path = F / f"DIAG_V23_{name.upper()}.json"
    path.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out)[:3000])
    print(f"DIAG V23 {name.upper()}: {out['verdict']} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
