#!/usr/bin/env python3
"""Plan v23 card 43 (RoboMME R2) verdict, as registered in scripts/gaas/gaas_queue.txt above robomme_r2_arprop (12-04
08:08, Opus; before any R2 training). Reads the 5090's closed loops outputs/robomme/closed_loop/<label>/episodes.jsonl,
label = robomme_r2_<arm>_e20_<Task> (default noise), ..._r2 (MWAM_NOISE_SALT=r2), ..._r3 (the pre-set extension's third
salt), arm in ar / arprop / clock, Task in PickXtimes / BinFill (50 official test episodes each).
  MAIN per task: D = success(arprop) - success(ar), paired by (test episode, noise); paired bootstrap 95 % CI (10,000,
  seed 0, a1_verdict.paired_ci); SESOI +0.15: CI lower > +0.15 -> DEED RECORD HELPS; CI upper < +0.15 -> NO HELP;
  otherwise UNCERTAIN, then the pre-set extension (r3 for both arms, 150 pairs, the same rule) -> "UNCERTAIN at 100
  pairs -> <word> at 150 pairs (pre-set extension)". Fewer than all 100 pairs -> WAIT (nothing is read early).
  Described: the clock arm (success per noise, D against ar); status counts; success by N (N read from the goal text);
  repetitions done x asked from decisions.jsonl (gripper closes in the executed actions minus the last one -- check 30:
  every demo ends with one unlifted close at the end-button press); the self-reported bars.
  Switch-back condition 3 of plan v23 ("RoboMME R2: the body record reads DEED RECORD HELPS on neither task") is flagged
  once both tasks have their final word.
  python3 scripts/robomme/robomme_r2_verdict.py              -> outputs/fullft/V23_C43.json (+ printed), exit 0
  python3 scripts/robomme/robomme_r2_verdict.py --due r3 <Task>  -> exit 0 if that task's extension is due, else 3
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[2]
CL = R / "outputs/robomme/closed_loop"
OUT = R / "outputs/fullft/V23_C43.json"
TASKS = ("PickXtimes", "BinFill")
SESOI = 0.15
EPISODES = 50
BARS = {"PickXtimes": {"pi0.5": 43, "best non-oracle": 87, "SimpleMemVLA": 100},
        "BinFill": {"pi0.5": 30, "best non-oracle": 40, "SimpleMemVLA": 78}}
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "once": 1, "twice": 2, "thrice": 3}

spec = importlib.util.spec_from_file_location("a1_verdict", R / "scripts/fullft/a1_verdict.py")
a1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a1)


def label(arm, task, salt=""):
    return f"robomme_r2_{arm}_e20_{task}" + (f"_{salt}" if salt else "")


def rows(arm, task, salt=""):
    p = CL / label(arm, task, salt) / "episodes.jsonl"
    out = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if ln.strip():
                r = json.loads(ln)
                out[int(r["episode"])] = r
    return out


def n_of(goal):
    g = str(goal or "").lower()
    m = re.search(r"\b(\d+)\s*(?:times|time)\b", g)
    if m:
        return int(m.group(1))
    for w, n in WORDS.items():
        if re.search(rf"\b{w}\b", g):
            return n
    return None


def closes_done(arm, task, salt=""):
    """episode -> gripper closes in the executed actions (decisions.jsonl: the first EXECUTE of each decision's
    normalised chunk, gripper column; RoboMME's gripper -1 close / +1 open, robomme_norm maps it onto itself)."""
    p = CL / label(arm, task, salt) / "decisions.jsonl"
    seq = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if not ln.strip():
                continue
            d = json.loads(ln)
            chunk = d.get("normalised") or []
            seq.setdefault(int(d["episode"]), []).extend(float(a[-1]) for a in chunk[:8])
    out = {}
    for ep, g in seq.items():
        is_open, n = True, 0
        for x in g:
            if is_open and x < -0.3:
                is_open, n = False, n + 1
            elif not is_open and x > 0.3:
                is_open = True
        out[ep] = n
    return out


def pairs(task, salts):
    a, b = [], []
    for s in salts:
        new, ref = rows("arprop", task, s), rows("ar", task, s)
        for ep in sorted(set(new) & set(ref)):
            a.append(bool(new[ep].get("success")))
            b.append(bool(ref[ep].get("success")))
    return a, b


def word(lo, hi):
    if lo > SESOI:
        return "DEED RECORD HELPS"
    if hi < SESOI:
        return "NO HELP"
    return "UNCERTAIN"


def compare(a, b):
    if not a:
        return {"pairs": 0}
    d, lo, hi = a1.paired_ci(a, b)
    return {"pairs": len(a), "new": sum(a), "ref": sum(b), "D": round(d, 4), "ci95": [round(lo, 4), round(hi, 4)],
            "only_new": sum(x and not y for x, y in zip(a, b)), "only_ref": sum(y and not x for x, y in zip(a, b))}


def task_verdict(task):
    a, b = pairs(task, ("", "r2"))
    out = {"main_100": compare(a, b)}
    if len(a) < 2 * EPISODES:
        out["verdict"] = f"WAIT ({len(a)} / {2 * EPISODES} pairs)"
        out["extension_due"] = False
        return out
    w = word(*out["main_100"]["ci95"])
    if w != "UNCERTAIN":
        out["verdict"], out["extension_due"] = w, False
        return out
    a3, b3 = pairs(task, ("r3",))
    out["extension_due"] = len(a3) < EPISODES
    if len(a3) < EPISODES:
        out["verdict"] = f"UNCERTAIN at 100 pairs -> WAIT (r3: {len(a3)} / {EPISODES} pairs)"
        return out
    pooled = compare(a + a3, b + b3)
    out["extension_150"] = pooled
    out["verdict"] = f"UNCERTAIN at 100 pairs -> {word(*pooled['ci95'])} at 150 pairs (pre-set extension)"
    return out


def described(task):
    out = {}
    for arm in ("ar", "arprop", "clock"):
        for s in ("", "r2", "r3"):
            rr = rows(arm, task, s)
            if not rr:
                continue
            key = f"{arm}{'_' + s if s else ''}"
            by_n = {}
            for r in rr.values():
                n = n_of(r.get("goal"))
                ok = by_n.setdefault(str(n), [0, 0])
                ok[0] += bool(r.get("success"))
                ok[1] += 1
            done = closes_done(arm, task, s)
            table = Counter()
            for ep, r in rr.items():
                n = n_of(r.get("goal"))
                if ep in done and n is not None:
                    table[f"asked {n} / done {max(0, done[ep] - 1)}"] += 1
            out[key] = {"finished": len(rr), "success": sum(bool(r.get("success")) for r in rr.values()),
                        "status": dict(Counter(str(r.get("status")) for r in rr.values())),
                        "success_by_N": {k: f"{v[0]}/{v[1]}" for k, v in sorted(by_n.items())},
                        "asked_x_done (closes - 1)": dict(sorted(table.items()))}
    a, b = [], []
    for s in ("", "r2"):
        new, ref = rows("clock", task, s), rows("ar", task, s)
        for ep in sorted(set(new) & set(ref)):
            a.append(bool(new[ep].get("success")))
            b.append(bool(ref[ep].get("success")))
    out["clock_minus_ar"] = compare(a, b)
    out["bars_self_reported"] = BARS[task]
    return out


def main(argv):
    if argv[:1] == ["--due"]:
        if len(argv) != 3 or argv[1] != "r3" or argv[2] not in TASKS:
            print(__doc__)
            return 2
        due = task_verdict(argv[2]).get("extension_due", False)
        print(f"C43 {argv[2]}: r3 extension {'DUE' if due else 'not due'}")
        return 0 if due else 3
    res = {"run": "card 43 RoboMME R2 (body record vs three frames; PickXtimes + BinFill trained together, e20)",
           "sesoi": SESOI, "tasks": {}}
    for t in TASKS:
        res["tasks"][t] = task_verdict(t)
        res["tasks"][t]["described"] = described(t)
    words = {t: v["verdict"] for t, v in res["tasks"].items()}
    final = all(not w.startswith("WAIT") and "-> WAIT" not in w for w in words.values())
    res["verdict"] = "; ".join(f"{t}: {w}" for t, w in words.items())
    res["switch_back_3"] = final and not any("DEED RECORD HELPS" in w for w in words.values())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res)[:3000])
    print(f"C43 VERDICT: {res['verdict']}" + ("  [plan v23 switch-back 3: notify the user]" if res["switch_back_3"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
