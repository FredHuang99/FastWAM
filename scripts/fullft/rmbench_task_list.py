#!/usr/bin/env python3
"""12-15 (Opus; paper skeleton v1.3 H-13 (1), user 18:36): RTP (arXiv 2609.35439) gives its RMBench per-task results
only as R01-R09 and says (appendix) "R01-R09 follow RMBench-manifest order". This prints the order of the evaluation
task list in the RMBench copies on this machine (env_cfg/eval/all_tasks.yml), the README's M(1) / M(n) lines, the
task files under envs/, and the copy's commit if it is a git checkout. Read-only; zero GPU.
Registered reading (the user's 18:36 instruction, verbatim): "第一个如果是找同款，E-03 和 0 节里找同款'别人的最好'改成 63、
领先改成 26". Whatever the first task is, the whole order is reported (it also decides which RTP number is find-same).
  python3 scripts/fullft/rmbench_task_list.py   -> outputs/fullft/RMBENCH_TASK_LIST.json
"""
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[2]
CANDS = ["/workspace/FastWAM/resources/RMBench", "/workspace/FastWAM-memory2/resources/RMBench"]
RTP = [63, 83, 81, 82, 88, 86, 92, 95, 93]          # RTP table 9, R01-R09 (RTP column)


def main():
    res = {"what": "H-13 (1): RMBench evaluation task order on this machine", "copies": {}}
    for c in CANDS:
        p = Path(c)
        if not p.is_dir():
            continue
        row = {}
        f = p / "env_cfg/eval/all_tasks.yml"
        if f.is_file():
            row["all_tasks_yml"] = yaml.safe_load(f.read_text()).get("tasks")
            row["all_tasks_mtime"] = time.strftime("%F %T", time.localtime(f.stat().st_mtime))
        rd = p / "README.md"
        if rd.is_file():
            row["readme_task_lines"] = [ln.strip()[:300] for ln in rd.read_text(errors="replace").splitlines()
                                        if "M(1)" in ln or "M(n)" in ln][:6]
        row["envs"] = sorted(x.stem for x in (p / "envs").glob("*.py") if not x.stem.startswith("_"))
        try:
            row["git"] = subprocess.run(["git", "-C", c, "log", "-1", "--format=%H %ci"], capture_output=True,
                                        text=True, timeout=30).stdout.strip() or None
        except Exception as ex:
            row["git"] = f"no git ({type(ex).__name__})"
        tl = [t for t in (row.get("all_tasks_yml") or []) if t != "place_block_mat"]
        if len(tl) == 9:
            row["rtp_if_this_order"] = dict(zip(tl, RTP))
            row["first_task"] = tl[0]
        res["copies"][c] = row
    out = R / "outputs/fullft/RMBENCH_TASK_LIST.json"
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1)[:3000])


if __name__ == "__main__":
    main()
