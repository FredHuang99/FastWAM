#!/usr/bin/env python3
"""Plan v25 card 54 (RoboMME, generated demonstrations = "coverage" on the two counting tasks) verdict, as registered in
scripts/gaas/gaas_queue.txt above robomme_g400_arprop (12-13 18:3x, Opus; before its training and before any of its
episodes). Reads the A40's closed loops outputs/robomme/closed_loop/<label>/episodes.jsonl (robomme_eval_5090.sh through
the resident RoboMME client; RoboMME's official test set, 50 episodes per task):
  new = robomme_g400_arprop_<ep>_<Task>[_salt]   (dense_robomme_v1 + 400 generated PickXtimes + 400 generated BinFill
                                                 demonstrations, body record, 5 frame-epochs, export e5 MAIN / e3 described)
  ref = robomme_r2_arprop_e20_<Task>[_salt]      (card 43 R2's body-record arm, the same writer, official demos only,
                                                 A40 12-07 / 12-08: PickXtimes 26 / 100, BinFill 20 / 100)
  MAIN per task (e5): D = success(new) - success(ref), paired by (test episode, noise), default noise + MWAM_NOISE_SALT=r2
  = 100 pairs; paired bootstrap 95 % CI (10,000, seed 0, a1_verdict.paired_ci); smallest effect of interest +0.15 (plan
  v25 7): D >= +0.15 and CI lower > 0 -> COVERAGE HELPS; CI upper < +0.15 -> NO HELP; otherwise UNCERTAIN, then the
  pre-set extension (salt r3 for both; ref PickXtimes r3 exists from card 43's own extension, ref BinFill r3 is run by
  the A40 only when due) -> "UNCERTAIN at 100 pairs -> <word> at 150 pairs (pre-set extension)". Fewer pairs -> WAIT.
  Paper reading (plan v25 5.3, the user approved 12-12 14:38): PickXtimes reads COVERAGE HELPS and the new model's
  PickXtimes success rate over the same pairs is >= 0.45 (above pi0.5's self-reported 43) -> "COVERAGE TRANSFERS"
  (a RoboMME subsection, marked with the dagger, not compared with 16-task averages); otherwise "APPENDIX ONLY" (R2
  stays the RoboMME number). BinFill gets its own word, described beside.
  Written before the run (12-13, before any card 54 training): (a) PickXtimes reaches >= 45 with a chance of about
  four to five in ten (plan v25 5.3); (b) BinFill gains less than +0.15 (it shows its own count, the cubes stay in the
  bin; R2's BinFill record-vs-frames gap was +0.05); (c) e3 below e5 on PickXtimes; (d) the gain, if any, sits at N >= 2.
  Described: e3 (default noise), success by N, repetitions done x asked (closes - 1, as card 43), the self-reported bars.
  python3 scripts/robomme/robomme_c54_verdict.py                 -> outputs/fullft/V25_C54.json (+ printed), exit 0
  python3 scripts/robomme/robomme_c54_verdict.py --due r3 <Task>  -> exit 0 if that task's extension is due, else 3
  python3 scripts/robomme/robomme_c54_verdict.py --due ref-r3 BinFill -> exit 0 if due and the ref has no r3 rows, else 3
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[2]
CL = R / "outputs/robomme/closed_loop"
OUT = R / "outputs/fullft/V25_C54.json"
TASKS = ("PickXtimes", "BinFill")
SESOI = 0.15
BAR = 0.45
EPISODES = 50
RUN, MAIN_EP, DESC_EP = "robomme_g400_arprop", "e5", "e3"

spec = importlib.util.spec_from_file_location("robomme_r2_verdict", R / "scripts/robomme/robomme_r2_verdict.py")
r2v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r2v)
a1 = r2v.a1


def label(arm, task, salt="", ep=MAIN_EP):
    base = f"{RUN}_{ep}_{task}" if arm == "new" else f"robomme_r2_arprop_e20_{task}"
    return base + (f"_{salt}" if salt else "")


def rows(arm, task, salt="", ep=MAIN_EP):
    p = CL / label(arm, task, salt, ep) / "episodes.jsonl"
    out = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if ln.strip():
                r = json.loads(ln)
                out[int(r["episode"])] = r
    return out


def pairs(task, salts):
    a, b = [], []
    for s in salts:
        new, ref = rows("new", task, s), rows("ref", task, s)
        for ep in sorted(set(new) & set(ref)):
            a.append(bool(new[ep].get("success")))
            b.append(bool(ref[ep].get("success")))
    return a, b


def word(d, lo, hi):
    if d >= SESOI and lo > 0:
        return "COVERAGE HELPS"
    if hi < SESOI:
        return "NO HELP"
    return "UNCERTAIN"


def compare(a, b):
    if not a:
        return {"pairs": 0}
    d, lo, hi = a1.paired_ci(a, b)
    return {"pairs": len(a), "new": sum(a), "ref": sum(b), "new_rate": round(sum(a) / len(a), 4), "D": round(d, 4),
            "ci95": [round(lo, 4), round(hi, 4)], "only_new": sum(x and not y for x, y in zip(a, b)),
            "only_ref": sum(y and not x for x, y in zip(a, b))}


def task_verdict(task):
    a, b = pairs(task, ("", "r2"))
    out = {"main_100": compare(a, b)}
    if len(a) < 2 * EPISODES:
        out.update(verdict=f"WAIT ({len(a)} / {2 * EPISODES} pairs)", extension_due=False, final=None)
        return out
    m = out["main_100"]
    w = word(m["D"], *m["ci95"])
    if w != "UNCERTAIN":
        out.update(verdict=w, extension_due=False, final=(w, m["new_rate"]))
        return out
    a3, b3 = pairs(task, ("r3",))
    out["extension_due"] = len(a3) < EPISODES
    if len(a3) < EPISODES:
        out.update(verdict=f"UNCERTAIN at 100 pairs -> WAIT (r3: {len(a3)} / {EPISODES} pairs)", final=None)
        return out
    pooled = compare(a + a3, b + b3)
    w2 = word(pooled["D"], *pooled["ci95"])
    out.update(extension_150=pooled, verdict=f"UNCERTAIN at 100 pairs -> {w2} at 150 pairs (pre-set extension)",
               final=(w2, pooled["new_rate"]))
    return out


def described(task):
    out = {}
    for arm, ep, salts in (("new", MAIN_EP, ("", "r2", "r3")), ("new", DESC_EP, ("",)), ("ref", "e20", ("", "r2", "r3"))):
        for s in salts:
            rr = rows(arm, task, s, ep)
            if not rr:
                continue
            by_n = {}
            for r in rr.values():
                ok = by_n.setdefault(str(r2v.n_of(r.get("goal"))), [0, 0])
                ok[0] += bool(r.get("success"))
                ok[1] += 1
            key = f"{arm}_{ep}" + (f"_{s}" if s else "")
            out[key] = {"finished": len(rr), "success": sum(bool(r.get("success")) for r in rr.values()),
                        "status": dict(Counter(str(r.get("status")) for r in rr.values())),
                        "success_by_N": {k: f"{v[0]}/{v[1]}" for k, v in sorted(by_n.items())},
                        "asked_x_done (closes - 1)": asked_done(arm, task, s, ep, rr)}
    out["bars_self_reported"] = r2v.BARS[task]
    return out


def asked_done(arm, task, salt, ep, rr):
    p = CL / label(arm, task, salt, ep) / "decisions.jsonl"
    seq = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if ln.strip():
                d = json.loads(ln)
                seq.setdefault(int(d["episode"]), []).extend(float(x[-1]) for x in (d.get("normalised") or [])[:8])
    table = Counter()
    for e, g in seq.items():
        is_open, n = True, 0
        for x in g:
            if is_open and x < -0.3:
                is_open, n = False, n + 1
            elif not is_open and x > 0.3:
                is_open = True
        asked = r2v.n_of(rr[e].get("goal")) if e in rr else None
        if asked is not None:
            table[f"asked {asked} / done {max(0, n - 1)}"] += 1
    return dict(sorted(table.items()))


def main(argv):
    if argv[:1] == ["--due"]:
        if len(argv) != 3 or argv[1] not in ("r3", "ref-r3") or argv[2] not in TASKS:
            print(__doc__)
            return 2
        due = task_verdict(argv[2]).get("extension_due", False)
        if argv[1] == "ref-r3":
            due = due and len(rows("ref", argv[2], "r3")) < EPISODES
        print(f"C54 {argv[2]}: {argv[1]} {'DUE' if due else 'not due'}")
        return 0 if due else 3
    res = {"run": "plan v25 card 54 RoboMME coverage (robomme_g400_arprop e5 vs R2 body record e20)", "sesoi": SESOI,
           "bar_pick": BAR, "tasks": {}}
    for t in TASKS:
        res["tasks"][t] = task_verdict(t)
        res["tasks"][t]["described"] = described(t)
    words = {t: v["verdict"] for t, v in res["tasks"].items()}
    res["verdict"] = "; ".join(f"{t}: {w}" for t, w in words.items())
    fin = res["tasks"]["PickXtimes"]["final"]
    if fin is None:
        res["paper"] = "WAIT"
    else:
        res["paper"] = ("COVERAGE TRANSFERS" if fin[0] == "COVERAGE HELPS" and fin[1] >= BAR else "APPENDIX ONLY") + \
                       f" (PickXtimes {fin[0]}, success rate {fin[1]:.2f}, bar {BAR})"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res)[:3000])
    print(f"C54 VERDICT: {res['verdict']} | paper: {res['paper']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
