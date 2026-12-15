#!/usr/bin/env python3
"""Plan v23 automation item 3 (12-01, Opus): checks run before every commit that touches a queue file (git pre-commit
hook: scripts/fullft/pre-commit.sh). A violation not in the baseline (scripts/fullft/check_queues_baseline.json, the
state of 12-01 when the check was introduced) blocks the commit.
  T1 every training line of gaas_queue.txt / h200_queue.txt / h100_queue.txt has a reading registered in the comment
     block above it ("Registered reading" / "registered" / "described only" / "Described"), smoke_* lines excepted
  T2 every training line that can start (no "placeholder" line: a line with schedule.resume_from and no go file / in no
     slot list is a keep-alive, exempt) has evaluation tasks: a queue5 task whose checkpoint is .../exports/<run>_<tag>/...
     or a q5090 line naming it (RoboMME runs are evaluated on the 5090)
  T3 no closed-loop task waits on another non-smoke closed-loop task through requires_pass (shards end DONE, never PASS:
     the waiting task would be skipped), and no shell task does either
  T4 one (output, label, task) never names two checkpoints or two environments (two arms would mix in one folder)
  T5 every A40 / A100 closed-loop task sets MWAM_TEXT_SOURCE=cache (the arms of one comparison read the same text)
  T6 every closed-loop shard of an id family (<prefix>-s<k>) has the same env and checkpoint as its siblings
  T7 (12-07, plan v24b 5.3) a closed-loop task's `after` names only what produces the data it reads -- a fetch, a prep /
     bank / check task, a smoke test, a gate -- never another evaluation (order between evaluations is set by file
     order, not by waiting: 12-05 an A40 waited 3 h idle on such an `after`); tasks present 12-07 are the baseline
  python3 scripts/fullft/check_queues.py            -> exit 0 (no new violation) / 1 (prints the new ones)
  python3 scripts/fullft/check_queues.py --write-baseline   (only when introducing the check)
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

import os
R = Path(os.environ.get("MWAM_CHECK_ROOT") or Path(__file__).resolve().parents[2])
QUEUES = [R / "scripts/gaas/gaas_queue.txt", R / "scripts/fullft/h200_queue.txt", R / "scripts/fullft/h100_queue.txt"]
YAML = R / "scripts/memory_v2/jobs/queue5_tasks.yaml"
BASE = R / "scripts/fullft/check_queues_baseline.json"
REG = re.compile(r"Registered reading|registered|described only|Described|reading registered", re.I)


def training_lines():
    for q in QUEUES:
        if not q.exists():
            continue
        lines = q.read_text().splitlines()
        block = []
        for ln in lines:
            if ln.lstrip().startswith("#"):
                block.append(ln)
                continue
            if not ln.strip():
                block = []
                continue
            if "|" not in ln:
                continue
            run = ln.split("|")[0].strip()
            # 12-15 (paper prep E1): a script run (scripts/gaas/script/<run>, gaas_run.pbs runs it instead of a
            # training) has no export to evaluate and no reading to register: not a training line
            if q.name == "gaas_queue.txt" and (R / "scripts/gaas/script" / run).exists():
                continue
            yield q.name, run, ln, "\n".join(block)
            # a block of comments covers the lines that follow it directly (several lines may share one reading)


def go_or_slot(run):
    if (R / "scripts/gaas/go" / run).exists():
        return True
    s = (R / "scripts/gaas/slots.txt")
    if s.exists() and re.search(r"(^|\s)" + re.escape(run) + r"(\s|$)", s.read_text()):
        return True
    return False


def check():
    out = []
    tasks = yaml.safe_load(YAML.read_text())
    tasks = tasks["tasks"] if isinstance(tasks, dict) else tasks
    by = {t["id"]: t for t in tasks}
    ck_runs = set()
    for t in tasks:
        m = re.search(r"/exports/([^/]+)_(e\d+|avg\d+|final)/", str(t.get("checkpoint", "")) + "/")
        if m:
            ck_runs.add(m.group(1))
        # 12-13 (card 54): a RoboMME closed loop on the A40 is a shell task (robomme_eval_5090.sh RUN=<run> TAG=<tag>)
        m = re.search(r"RUN=(\S+) TAG=\S+ .*robomme_eval_5090\.sh", str(t.get("command", "")))
        if m:
            ck_runs.add(m.group(1))
    for qname, run, ln, block in training_lines():
        if run.startswith("smoke_"):
            continue
        if not REG.search(block):
            out.append(f"T1 {qname}: {run}: no registered reading in the comment block above its line")
        placeholder = "schedule.resume_from=" in ln and not go_or_slot(run) and qname == "gaas_queue.txt"
        q5090 = (R / "scripts/fullft/q5090.txt").read_text() if (R / "scripts/fullft/q5090.txt").exists() else ""
        on_5090 = re.search(r"(RUN=|relay_has\.sh )" + re.escape(run) + r"(\b|_)", q5090) is not None
        if not placeholder and run not in ck_runs and not on_5090:
            out.append(f"T2 {qname}: {run}: no A40 / A100 task evaluates an export of it")
    smoke = {t["id"] for t in tasks if t.get("kind") == "closed_loop" and "pass_if" in t}
    loops = {t["id"] for t in tasks if t.get("kind") == "closed_loop"}
    for t in tasks:
        bad = [d for d in t.get("requires_pass") or [] if d in loops and d not in smoke]
        if bad:
            out.append(f"T3 {t['id']}: requires_pass on closed-loop shards {bad[:3]} (they end DONE, never PASS)")
    seen = defaultdict(set)
    for t in tasks:
        if t.get("kind") != "closed_loop":
            continue
        env = dict(t.get("env") or {})
        for task in t.get("tasks") or []:
            seen[(t.get("output"), t.get("label"), task)].add((str(t.get("checkpoint")), json.dumps(env, sort_keys=True)))
        if str(t.get("lane", "")).startswith(("a40", "a100")) and env.get("MWAM_TEXT_SOURCE") != "cache":
            out.append(f"T5 {t['id']}: no MWAM_TEXT_SOURCE=cache in env")
    for k, v in seen.items():
        if len(v) > 1:
            out.append(f"T4 {k}: {len(v)} different checkpoints / environments write here")
    data_like = re.compile(r"fetch|prep|smoke|gate|GATE|BANK|check\d|CHECK|bank|first|cache|finish|gen-", re.I)
    for t in tasks:
        if t.get("kind") != "closed_loop":
            continue
        for d in t.get("after") or []:
            dt = by.get(d)
            if dt is None:
                out.append(f"T7 {t['id']}: after {d}: no such task")
            elif dt.get("kind") == "closed_loop" and d not in smoke:
                out.append(f"T7 {t['id']}: after {d}: waits for another evaluation (order by file position instead)")
            elif dt.get("kind") != "closed_loop" and not data_like.search(d) and not data_like.search(str(dt.get("command", ""))):
                out.append(f"T7 {t['id']}: after {d}: not a task that produces data this one reads")
    fam = defaultdict(set)
    for t in tasks:
        m = re.match(r"(.+)-s\d+$", t["id"])
        if m and t.get("kind") == "closed_loop":
            fam[m.group(1)].add((str(t.get("checkpoint")), json.dumps(t.get("env") or {}, sort_keys=True)))
    for k, v in fam.items():
        if len(v) > 1:
            out.append(f"T6 {k}-s*: shards differ in checkpoint or env")
    return sorted(set(out))


def main():
    v = check()
    if "--write-baseline" in sys.argv:
        BASE.write_text(json.dumps({"note": "violations present when the check was introduced (12-01); new ones block "
                                            "a commit", "violations": v}, indent=1) + "\n")
        print(f"baseline written: {len(v)} violations")
        return 0
    base = set(json.loads(BASE.read_text())["violations"]) if BASE.exists() else set()
    new = [x for x in v if x not in base]
    for x in new:
        print("QUEUE CHECK:", x)
    print(f"QUEUE CHECK: {len(v)} violations, {len(new)} new" + ("" if not new else " -> commit blocked"))
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
