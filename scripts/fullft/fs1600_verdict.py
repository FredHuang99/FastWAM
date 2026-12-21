#!/usr/bin/env python3
"""B1 = obs_cf1600 (find-same with counterfactual pairing at obs_s1600's scale) -- its verdict. Written 12-22 06:xx (Opus),
before any evaluation of the run (it has not started training: its cache is being generated on the A40). The readings
are the ones registered above the obs_cf1600 line of scripts/fullft/h200_queue.txt (commit eca39818, 12-21 17:10, and
the data deviation D-1221-3); this file only says how each is computed. A40 only; find-same scenes, observe_and_pickup.

Evaluations (scripts/memory_v2/jobs/queue5_tasks.yaml, A40-B1-*; outputs/memory_v2/closed_loop/<folder>/<label>):
  b1/obs_cf1600_e10        execute 8, seed-42 bank scenes 1-100 (10 denoising steps, the default noise)
  b1/obs_cf1600_e10_x16    execute 16, scenes 1-50; 51-100 only when the 16-step gate passes
  b1s0/obs_cf1600_e10_s0 or b1s0/obs_cf1600_e10_x16_s0   the seed-0 official list at the selected step count
  b1/obs_cf1600_e10_r2, b1/obs_s1600_e10_r2   only if reading (2) is UNCERTAIN: both again, MWAM_NOISE_SALT=r2
  reference: v21/obs_s1600_e10 (obs_s1600 e10 at execute 8 on the same 100 scenes; the registered 89)

Step count ("the find-same rule", diag8.py's line): execute 16 is selected only if, on scenes 1-50 (all 50 finished by
both), it succeeds at least 8 times more than execute 8 of the same model; then 51-100 run at 16 too and the seed-42
number is the 16-step count on 1-100. Otherwise the 8-step count on 1-100.
Reading (1): the selected seed-42 count (all 100 scenes finished) STRICTLY above 89 -> "MAIN TABLE: obs_cf1600" (the
  find-same cell reports obs_cf1600's seed-0 number at the selected step count); otherwise "MAIN TABLE UNCHANGED".
  Deadline: both the seed-42 and the seed-0 evaluation out before 01-06, else the cell stays out of the main table.
Reading (2): the 100 seed-42 scenes paired by scene at execute 8 / 10 steps; D = success(obs_cf1600 e10) -
  success(obs_s1600 e10); paired bootstrap 95 % CI (10,000 resamples, seed 0; a1_verdict.paired_ci): lower > -0.10 ->
  "PAIRING NOT WORSE AT EQUAL SCALE"; upper < -0.10 -> "WORSE"; otherwise UNCERTAIN -> once, both models again with
  MWAM_NOISE_SALT=r2 on the same scenes; the same rule on the 200 pairs (scene, salt) is the final word.

  python3 scripts/fullft/fs1600_verdict.py report   -> outputs/fullft/FS1600_VERDICT.json (+ printed)
  python3 scripts/fullft/fs1600_verdict.py gate16   -> exit 0 if the 16-step gate passes, 3 if not, 4 if not finished
  python3 scripts/fullft/fs1600_verdict.py below16  -> exit 0 if the 16-step gate is finished and NOT passed, else 3
  python3 scripts/fullft/fs1600_verdict.py extend   -> exit 0 if reading (2) on 100 pairs is UNCERTAIN, else 3
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
TASK = "observe_and_pickup"
REF_COUNT = 89          # obs_s1600 e10 on seed 42, scenes 1-100, execute 8 (registered)
LINE = 8                # the find-same rule: execute 16 only with >= 8 more successes on scenes 1-50
MARGIN = -0.10


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dv = _module("deed_verdict", "deed_verdict.py")
success, compare, paired_ci = dv.success, dv.compare, dv.a1.paired_ci


def all_results(folder, label):
    """Every finished episode of a run, whatever its scene list (the seed-0 official list)."""
    out = {}
    for f in sorted((O / folder / label / "on" / TASK).glob("seed_*/result.json")):
        out[f.parent.name] = int(bool(json.loads(f.read_text()).get("success")))
    return out


def gate16():
    order, x8 = success("b1", "obs_cf1600_e10", TASK)
    _, x16 = success("b1", "obs_cf1600_e10_x16", TASK)
    first = order[:50]
    if not all(x in x8 and x in x16 for x in first):
        return {"finished": False, "x8_1_50": sum(x in x8 for x in first), "x16_1_50": sum(x in x16 for x in first)}
    c = compare(x16, x8, first)
    return {"finished": True, "scenes_1_50": c, "gain_1_50": c["new"] - c["ref"], "passes": c["new"] - c["ref"] >= LINE}


def reading2(order, cf, s):
    first = order[:100]
    if not all(x in cf and x in s for x in first):
        return {"status": "not finished", "cf_done": sum(x in cf for x in first), "s_done": sum(x in s for x in first)}
    c = compare(cf, s, first)
    word = ("PAIRING NOT WORSE AT EQUAL SCALE" if c["ci95"][0] > MARGIN else "WORSE" if c["ci95"][1] < MARGIN
            else "UNCERTAIN")
    return {"status": "done", "pairs": 100, "compare": c, "word": word}


def report():
    order, cf8 = success("b1", "obs_cf1600_e10", TASK)
    _, s8 = success("v21", "obs_s1600_e10", TASK)
    g = gate16()
    res = {"run": "B1 obs_cf1600 e10 (registered above its line in scripts/fullft/h200_queue.txt)", "time":
           time.strftime("%Y-%m-%d %H:%M:%S"), "gate16": g, "reference_obs_s1600_e10_x8_1_100":
           sum(s8.get(x, 0) for x in order[:100]), "reference_registered": REF_COUNT}
    # reading (1)
    steps = 16 if g.get("passes") else 8 if g.get("finished") else None
    if steps is None:
        r1 = {"status": "the 16-step gate is not finished"}
    else:
        _, sel = success("b1", "obs_cf1600_e10_x16" if steps == 16 else "obs_cf1600_e10", TASK)
        done = sum(x in sel for x in order[:100])
        cnt = sum(sel.get(x, 0) for x in order[:100])
        s0 = all_results("b1s0", "obs_cf1600_e10_x16_s0" if steps == 16 else "obs_cf1600_e10_s0")
        r1 = {"steps": steps, "seed42_finished": done, "seed42_count": cnt if done == 100 else None,
              "seed0": {"finished": len(s0), "successes": sum(s0.values())}}
        if done == 100:
            r1["word"] = (f"MAIN TABLE: obs_cf1600 (seed 42 {cnt} > {REF_COUNT}; the cell reports its seed-0 number)"
                          if cnt > REF_COUNT else f"MAIN TABLE UNCHANGED (seed 42 {cnt} <= {REF_COUNT})")
    res["reading1"] = r1
    # reading (2)
    r2 = reading2(order, cf8, s8)
    if r2.get("word") == "UNCERTAIN":
        _, cfr = success("b1", "obs_cf1600_e10_r2", TASK)
        _, sr = success("b1", "obs_s1600_e10_r2", TASK)
        first = order[:100]
        if all(x in cfr and x in sr for x in first):
            a = [cf8[x] for x in first] + [cfr[x] for x in first]
            b = [s8[x] for x in first] + [sr[x] for x in first]
            d, lo, hi = paired_ci(a, b)
            word = ("PAIRING NOT WORSE AT EQUAL SCALE" if lo > MARGIN else "WORSE" if hi < MARGIN else "UNCERTAIN")
            r2["extension"] = {"pairs": 200, "D": round(d, 4), "ci95": [round(lo, 4), round(hi, 4)],
                               "new": sum(a), "ref": sum(b), "word": word}
            r2["final_word"] = word
        else:
            r2["extension"] = {"status": "not finished", "cf_r2_done": sum(x in cfr for x in first),
                               "s_r2_done": sum(x in sr for x in first)}
    elif r2.get("word"):
        r2["final_word"] = r2["word"]
    res["reading2"] = r2
    (F / "FS1600_VERDICT.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return res


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "gate16":
        g = gate16()
        print(f"FS1600 GATE16: {g}")
        sys.exit(4 if not g["finished"] else 0 if g["passes"] else 3)
    if cmd == "below16":
        g = gate16()
        print(f"FS1600 BELOW16: {g}")
        sys.exit(0 if g["finished"] and not g["passes"] else 3)
    if cmd == "extend":
        order, cf8 = success("b1", "obs_cf1600_e10", TASK)
        _, s8 = success("v21", "obs_s1600_e10", TASK)
        r = reading2(order, cf8, s8)
        print(f"FS1600 EXTEND: {r}")
        sys.exit(0 if r.get("word") == "UNCERTAIN" else 3)
    report()


if __name__ == "__main__":
    main()
