#!/usr/bin/env python3
"""Plan v24 diagnostics 23 / 24 (tonight-doc section 3; Fable 12-07), described only, written 12-07 01:2x (Opus) before
any of their episodes. A40, default noise. Reports never fail on missing / empty arms (zero pairs -> "scenes": 0;
PARTIAL in the verdict field).

  d23       joint4 e30 on swap_T with other inference settings (closed_loop/d23, MWAM_OBJECT_LOG=1):
            (a) 50 denoising steps (--steps 50), scenes 1-100, label joint4_e30_s50;
            (b) 4 executed steps, scenes 1-50, label joint4_e30_x4;  (c) 16 executed steps, 1-50, label joint4_e30_x16.
            Beside the original setting (execute 8, 10 denoising steps): success from v23:joint4_e30 (1-100); angle
            errors from swaptdiag:joint4_e30 (1-50, object log). Per setting: success paired by scene, and the median
            angle error of the block put down first and of the one put down later (swapT_split.measure).
            Written before (tonight-doc, [subjective]): 50 steps bring the first block's median angle error below 5 deg
            and gain >= 4 on 1-100; (b) and (c) change success by fewer than 3.
  d23gate   exit 0 when (a) has 100 scenes and gains >= 4 on 1-100 against v23:joint4_e30, else 3 (then the seed-0
            check below is skipped).
  d23seed0  user item "ji" (12-07 01:03): on the evaluation-seed-0 swap_T bank, 50 steps (d23:joint4_e30_s50_s0)
            against 10 steps (d24:joint4_e30_s0): the switch to 50 steps for the swap_T cell needs 50 steps to be NOT
            more than 2 below 10 steps there. Seed 0 is only used to confirm "not worse", never to choose.
  d24       the evaluation-seed-0 column: each main-table checkpoint on its own task(s), seed-0 bank 1-100
            (closed_loop/d24, label <label>_s0; the find-same same-table model at 16 executed steps, label
            obs_cf800_e10_x16_s0), beside its seed-42 success; plus diagnostic 19's four rows (closed_loop/d19).
            Tree: any cell 10 or more points from its seed-42 number -> switch-back condition 3 of plan v24, tell the
            user (notify_user true).
  python3 scripts/fullft/diag_v24.py d23 | d23gate | d23seed0 | d24   -> outputs/fullft/DIAG_V24_<NAME>.json
"""
from __future__ import annotations

import importlib.util
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dv = _module("deed_verdict", "deed_verdict.py")
success = dv.success


def compare(new, ref, order):
    common = [x for x in order if x in new and x in ref]
    if not common:
        return {"scenes": 0, "new": 0, "ref": 0, "D": None, "ci95": None, "only_new": 0, "only_ref": 0}
    return dv.compare(new, ref, common)


def folder_rows(folder, label, task):
    """seed -> 0/1 for every finished episode of closed_loop/<folder>/<label>/on/<task> (any bank)."""
    rows = {}
    root = O / folder / label / "on" / task
    if root.exists():
        for f in root.glob("seed_*/result.json"):
            try:
                rows[int(f.parent.name[5:])] = int(bool(json.loads(f.read_text()).get("success")))
            except (ValueError, json.JSONDecodeError):
                continue
    return rows


def angles(folder, label, keep):
    """Median angle error (deg) of the block put down first / later, over episodes of `keep` with an object log."""
    sp = _module("swapT_split", "swapT_split.py")
    first, later, n = [], [], 0
    root = O / folder / label / "on" / "swap_T"
    for d in sorted(root.glob("seed_*")) if root.exists() else []:
        try:
            if int(d.name[5:]) not in keep:
                continue
        except ValueError:
            continue
        m = sp.measure(d)
        if not m or "T_block1" not in m:
            continue
        b = [m[x] for x in ("T_block1", "T_block2")]
        if any(x.get("down_at") is None or x.get("ang_err_deg") is None for x in b):
            continue
        n += 1
        b.sort(key=lambda x: x["down_at"])
        first.append(b[0]["ang_err_deg"])
        later.append(b[1]["ang_err_deg"])
    med = (lambda v: round(statistics.median(v), 1) if v else None)
    return {"episodes": n, "first_median_deg": med(first), "later_median_deg": med(later),
            "first_ge_12": sum(x >= 12 for x in first), "first_ge_15": sum(x >= 15 for x in first)}


D23 = [("a_50_steps", "joint4_e30_s50", 100), ("b_execute_4", "joint4_e30_x4", 50), ("c_execute_16", "joint4_e30_x16", 50)]


def d23():
    order, ref = success("v23", "joint4_e30", "swap_T")
    out = {"run": "plan v24 diagnostic 23 (described): joint4 e30 on swap_T, other inference settings",
           "original": {"label": "v23:joint4_e30", "success_1_100": sum(ref.values()), "finished": len(ref),
                        "angles_1_50": angles("swaptdiag", "joint4_e30", set(order[:50]))},
           "settings": {}}
    complete = True
    for name, label, n in D23:
        _, s = success("d23", label, "swap_T")
        o = order[:n]
        sub = {k: v for k, v in s.items() if k in set(o)}
        row = {"label": f"d23:{label}", "scenes": n, "finished": len(sub), "paired": compare(sub, ref, o),
               "angles_1_50": angles("d23", label, set(order[:50]))}
        if n == 100:
            row["angles_51_100"] = angles("d23", label, set(order[50:100]))
        row["gain"] = row["paired"]["new"] - row["paired"]["ref"] if row["paired"]["scenes"] else None
        complete &= len(sub) >= n
        out["settings"][name] = row
    a = out["settings"]["a_50_steps"]
    out["expectation_written_before"] = {
        "a gains >= 4 on 1-100": a["gain"] is not None and a["finished"] >= 100 and a["gain"] >= 4,
        "a first block median angle < 5 deg (1-50)": (a["angles_1_50"]["first_median_deg"] or 99) < 5,
        "b and c change success by < 3": all(out["settings"][k]["gain"] is not None and abs(out["settings"][k]["gain"]) < 3
                                            for k in ("b_execute_4", "c_execute_16"))}
    out["verdict"] = "DESCRIBED" if complete else "PARTIAL"
    return out


def d23gate():
    order, ref = success("v23", "joint4_e30", "swap_T")
    _, s = success("d23", "joint4_e30_s50", "swap_T")
    c = compare(s, ref, order)
    gain = c["new"] - c["ref"]
    ok = len(s) >= 100 and gain >= 4
    print(f"D23 GATE: 50 steps {c['new']} vs {c['ref']} on {c['scenes']} scenes (gain {gain}) -> "
          f"{'seed-0 check' if ok else 'stop'}")
    return 0 if ok else 3


def d23seed0():
    s50 = folder_rows("d23", "joint4_e30_s50_s0", "swap_T")
    s10 = folder_rows("d24", "joint4_e30_s0", "swap_T")
    common = sorted(set(s50) & set(s10))
    out = {"run": "plan v24 diagnostic 23, user item ji: 50 against 10 denoising steps on the seed-0 swap_T bank",
           "s50": {"finished": len(s50), "success": sum(s50.values())},
           "s10": {"finished": len(s10), "success": sum(s10.values())},
           "paired": compare(s50, s10, common)}
    if len(s50) >= 100 and len(s10) >= 100:
        out["condition_not_more_than_2_below"] = out["s50"]["success"] >= out["s10"]["success"] - 2
        out["verdict"] = "DESCRIBED"
    else:
        out["verdict"] = "PARTIAL"
    return out


# (task, label, seed-42 folder, seed-0 label, executed steps)
D24 = [("swap_T", "joint4_e30", "v23", "joint4_e30_s0", 8),
       ("rearrange_blocks", "joint4_e30", "v23", "joint4_e30_s0", 8),
       ("put_back_block", "joint4_e30", "v23", "joint4_e30_s0", 8),
       ("swap_blocks", "joint4_e30", "v23", "joint4_e30_s0", 8),
       ("blocks_ranking_try", "ranking_v3a_e30", "v20", "ranking_v3a_e30_s0", 8),
       ("cover_blocks", "cover_arprop_e30", "e6", "cover_arprop_e30_s0", 8),
       ("battery_try", "battery_arprop_e30", "e6", "battery_arprop_e30_s0", 8),
       ("battery_try", "battery_clock_e30", "e6", "battery_clock_e30_s0", 8),
       ("press_button", "press_g400_e10", "v23", "press_g400_e10_s0", 8),
       ("press_button", "press_fast_e30", "e17", "press_fast_e30_s0", 8),
       ("observe_and_pickup", "obs_arprop_e30", "e6", "obs_arprop_e30_s0", 8),
       ("observe_and_pickup", "obs_cf800_e10_x16", "d8", "obs_cf800_e10_x16_s0", 16)]
# 12-11 (Opus): the three best-single cells that lacked the seed-0 column (A40-d24b-*, closed_loop/d24), reported beside.
D24B = [("blocks_ranking_try", "rank_joint4_e20", "v23", "rank_joint4_e20_s0", 8),
        ("press_button", "press_fast_long_e90", "v23", "press_fast_long_e90_s0", 8),
        ("swap_T", "swapT_g400_e10", "v24", "swapT_g400_e10_s0", 8),
        # 12-12 (Opus): joint9 e30 became the best single on swap_T (96) and ranking (100) on 12-11.
        ("swap_T", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("blocks_ranking_try", "joint9_e30", "v23", "joint9_e30_s0", 8),
        # 12-12 12:3x (Opus): the rest of joint9 e30's row (main-table row 2 / card 42) on the seed-0 bank, and its swap_T at
        # 50 denoising steps (the swap_T cell's protocol; 97 on seed 42).
        ("put_back_block", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("swap_blocks", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("battery_try", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("cover_blocks", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("rearrange_blocks", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("observe_and_pickup", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("press_button", "joint9_e30", "v23", "joint9_e30_s0", 8),
        ("swap_T", "joint9_e30_s50", "d8", "joint9_e30_s50_s0", 8)]
D19 = [("rearrange_blocks", "rearr_joint3_e30", "v22", 8), ("swap_T", "swapT_joint3_e30", "v20", 8),
       ("observe_and_pickup", "obs_s1600_e10", "v21", 8), ("observe_and_pickup", "obs_ar_e30", "e6", 8)]


def row_for(task, label, folder, s0folder, s0label, x):
    _, s42 = success(folder, label, task)
    rows = folder_rows(s0folder, s0label, task)
    row = {"seed42": {"label": f"{folder}:{label}", "finished": len(s42), "success": sum(s42.values())},
           "seed0": {"label": f"{s0folder}:{s0label}", "finished": len(rows), "success": sum(rows.values())},
           "executed_steps": x}
    if len(rows) >= 100 and len(s42) >= 100:
        row["difference"] = row["seed0"]["success"] - row["seed42"]["success"]
    return row


def d24():
    out = {"run": "plan v24 diagnostic 24 (described): the evaluation-seed-0 column", "models": {}, "d19_rows": {}}
    notify = False
    for task, label, folder, s0label, x in D24:
        row = row_for(task, label, folder, "d24", s0label, x)
        notify |= abs(row.get("difference", 0)) >= 10
        out["models"][f"{task}:{label}"] = row
    for task, label, folder, x in D19:
        row = row_for(task, label, folder, "d19", f"{label}_s0", x)
        out["d19_rows"][f"{task}:{label}"] = row
    out["d24b_rows"] = {}
    for task, label, folder, s0label, x in D24B:
        row = row_for(task, label, folder, "d24", s0label, x)
        notify |= abs(row.get("difference", 0)) >= 10
        out["d24b_rows"][f"{task}:{label}"] = row
    out["notify_user"] = notify
    out["switch_back_condition_3"] = notify
    out["verdict"] = "DESCRIBED" if all(v["seed0"]["finished"] >= 100 for v in out["models"].values()) else "PARTIAL"
    return out


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name == "d23gate":
        return d23gate()
    fns = {"d23": d23, "d23seed0": d23seed0, "d24": d24}
    if name not in fns:
        print(__doc__)
        return 2
    out = fns[name]()
    path = F / f"DIAG_V24_{name.upper()}.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, default=str)[:3000])
    print(f"DIAG V24 {name.upper()}: {out['verdict']} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
