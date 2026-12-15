#!/usr/bin/env python3
"""12-15 (Opus; paper skeleton v1.3 H-02, user 18:36 "先做，再读 E2 和三臂对照"): RoboMME successes split by the count
K in the instruction, for the runs without null events. Zero GPU (reads episodes.jsonl). Registered before it runs.

Why: in PickXtimes' 50 test episodes K = 1 in 16 (32 %; Zhang & An table 29; recomputed here from RoboMME's test
metadata: seed and difficulty -> torch.Generator(seed), randint(min, max + 1) = K: 16 / 10 / 12 / 6 / 6 for K = 1..5);
our three arms succeed in 15-30 % of episodes, so their successes may all be K = 1 episodes ("do it once, press").

Reading (H-02, verbatim): "一张'臂 × K'的表。读法：某臂 K ≥ 2 的成功数 < 10/100，注明'这一臂基本只会做一次'，E2 对它只
描述；三臂都如此，RoboMME 在论文里只进附录，不支持任何关于计数或索引的句子".
  Applied to PickXtimes (E2's main task), arms ar / arprop / clock of card 43 (R2, e20), the 100 pairs = default
  noise + r2 on the 50 test episodes (r3, where it exists, reported beside, not counted): K >= 2 successes < 10 ->
  "BASICALLY DOES IT ONCE" (E2 described only for that arm); all three arms -> "ROBOMME APPENDIX ONLY". BinFill and
  card 54's run (robomme_g400_arprop, when its episodes exist) are tabled the same way, described.
K: PickXtimes from the goal string (RoboMME task_goal.py: "repeating this ... <word> times", no count = 1), checked
against the seed-derived K below (a mismatch is reported, the goal wins); BinFill = the sum of the counts in the goal
("put two red cubes and one blue cube into the bin ...").
  python3 scripts/robomme/robomme_k_strata.py            -> outputs/fullft/ROBOMME_K_STRATA.json (+ printed)
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parents[2]
CL = R / "outputs/robomme/closed_loop"
OUT = R / "outputs/fullft/ROBOMME_K_STRATA.json"
# PickXtimes test episodes 0-49: K from robomme env_metadata/test (seed, difficulty) and PickXtimes.py l.146-148
K_PICK_SEED = [3, 1, 1, 4, 2, 2, 1, 5, 2, 2, 1, 5, 3, 1, 1, 4, 1, 3, 2, 5, 2, 1, 3, 5, 3, 2, 3, 4, 2, 1, 1, 4, 3, 1, 1,
               4, 1, 3, 3, 4, 3, 1, 2, 5, 2, 1, 3, 5, 3, 1]          # K = 1: 16 of 50
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
RUN_RE = re.compile(r"^(robomme_r2_(ar|arprop|clock)_e20|robomme_g400_arprop_e\d+)_(PickXtimes|BinFill)(?:_(r2|r3))?$")


def k_of(task: str, goal: str):
    g = goal.lower()
    if task == "PickXtimes":
        m = re.search(r"repeating this [a-z-]+ (?:action )?(\w+) times", g)
        return WORDS.get(m.group(1), int(m.group(1)) if m and m.group(1).isdigit() else None) if m else 1
    if task == "BinFill":
        nums = re.findall(r"(\w+) (?:red|blue|green) cubes?", g)
        vals = [WORDS.get(x, int(x) if x.isdigit() else None) for x in nums]
        return sum(vals) if vals and None not in vals else None
    return None


def main():
    table = defaultdict(lambda: defaultdict(lambda: {"episodes": 0, "success": 0}))
    seen, issues = {}, []
    for d in sorted(CL.glob("robomme_*")):
        m = RUN_RE.match(d.name)
        f = d / "episodes.jsonl"
        if not m or not f.is_file():
            continue
        arm = m.group(2) or m.group(1)
        task, salt = m.group(3), m.group(4) or "default"
        rows = [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
        seen[d.name] = len(rows)
        for r in rows:
            if r.get("status") == "error":
                issues.append(f"{d.name} ep {r['episode']}: error row (counted as failure)")
            k = k_of(task, r.get("goal", ""))
            if k is None:
                issues.append(f"{d.name} ep {r['episode']}: K not parsed from {r.get('goal')!r}")
                continue
            ep = int(r["episode"])
            if task == "PickXtimes" and ep < len(K_PICK_SEED) and K_PICK_SEED[ep] != k:
                issues.append(f"{d.name} ep {ep}: goal K {k} != seed-derived {K_PICK_SEED[ep]}")
            for key in (f"{arm}|{task}|{salt}", f"{arm}|{task}|pairs100" if salt in ("default", "r2") else None):
                if key:
                    c = table[key][k]
                    c["episodes"] += 1
                    c["success"] += bool(r["success"])
    res = {"what": "H-02 RoboMME successes by the count K in the instruction (no null events)", "runs": seen,
           "issues": issues[:50], "table": {k: {str(kk): v for kk, v in sorted(t.items())} for k, t in table.items()}}
    verdict = {}
    for arm in ("ar", "arprop", "clock"):
        t = table.get(f"{arm}|PickXtimes|pairs100")
        if not t or sum(v["episodes"] for v in t.values()) < 100:
            verdict[arm] = "NOT AVAILABLE (fewer than 100 episodes default + r2)"
            continue
        k2 = sum(v["success"] for k, v in t.items() if k >= 2)
        k1 = t.get(1, {"success": 0})["success"]
        verdict[arm] = {"K1_success": k1, "K2plus_success": k2,
                        "word": "BASICALLY DOES IT ONCE (E2 described only)" if k2 < 10 else "COUNTS BEYOND ONE"}
    once = [a for a, v in verdict.items() if isinstance(v, dict) and v["word"].startswith("BASICALLY")]
    res["verdict"] = verdict
    res["paper"] = ("ROBOMME APPENDIX ONLY (no sentence on counting or indexing)" if len(once) == 3
                    else f"arms that basically do it once: {once or 'none'}")
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    for key in sorted(table):
        t = table[key]
        print(f"[k] {key:34s} " + "  ".join(f"K={k}: {v['success']}/{v['episodes']}" for k, v in sorted(t.items())))
    print(f"[k] verdict {json.dumps(verdict)}")
    print(f"[k] paper: {res['paper']}")
    if issues:
        print(f"[k] {len(issues)} issues, first: {issues[:3]}")
    print(f"[k] wrote {OUT}")


if __name__ == "__main__":
    main()
