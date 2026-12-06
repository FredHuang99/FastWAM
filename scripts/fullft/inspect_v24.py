#!/usr/bin/env python3
"""Plan v24 inspection helper (12-07, Opus; v24b part 5 sections 3 and 5.3), run where the six results-* snapshots are
unpacked (Opus's workspace): one screen per inspection. Read-only.
  * each snapshot's age (> 75 min -> STALE) and every BAD line of its HEALTH.txt
  * self-check 2 (v24b 5.3): A40 GPUs idle while the A40 itself has pending / held tasks, or the A100 has a backlog of
    descriptive work the A40 could take (A100 tasks not started, beyond what its GPUs finish in 12 h)
  * per machine: what trains / evaluates now and the trainer ETAs (TRAINING.txt), the new H200's slot-list line
    ("slot lists: ready now ...") and the disk forecast
  python3 scripts/fullft/inspect_v24.py <snapshot dir with a40/ a100/ h100/ h200n/ h200o/ g5090/>
"""
from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

MACHINES = ("a40", "a100", "h100", "h200n", "h200o", "g5090")


def read(p: Path) -> str:
    return p.read_text(errors="replace") if p.exists() else ""


def snap_time(health: str):
    m = re.search(r"at (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)", health)
    return datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S") if m else None


def states(p: Path):
    rows = []
    for ln in read(p).splitlines():
        f = ln.split("\t")
        if len(f) >= 2:
            rows.append((f[0], f[1]))
    return rows


def main():
    root = Path(sys.argv[1])
    now = datetime.utcnow() + timedelta(hours=8)
    print(f"inspection helper, Beijing {now:%m-%d %H:%M}")
    for m in MACHINES:
        rep = root / m / "snap/report"
        h = read(rep / "HEALTH.txt")
        t = snap_time(h)
        age = int((now - t).total_seconds() // 60) if t else None
        flag = "STALE" if age is None or age > 75 else "ok"
        print(f"\n== {m}: snapshot {t:%m-%d %H:%M} ({age} min) {flag}" if t else f"\n== {m}: no snapshot")
        for ln in h.splitlines():
            if ln.startswith("BAD") or "slot lists" in ln or ln.startswith("idle"):
                print("   " + ln[:160])
        tr = read(rep / "TRAINING.txt")
        for ln in tr.splitlines():
            if "FINISHED" not in ln and "last write" in ln:
                mm = re.search(r"last write\s+(\d+) min", ln)
                if mm and int(mm.group(1)) <= 1440:
                    print("   train " + re.sub(r"\s+", " ", ln)[:150])
        if m in ("a40", "a100"):
            st = states(rep / "STATES.tsv")
            run = [i for i, s in st if s == "running" and "fetch" not in i and "autoprune" not in i.lower()]
            pend = [i for i, s in st if s in ("pending", "ready")]
            print(f"   tasks: {len(run)} running (not fetch), {len(pend)} pending / ready")
            idle = len(re.findall(r"^idle\s+GPU", h, re.M))
            if m == "a40":
                a40_idle = idle
                a40_pend = len(pend)
            else:
                a100_pend = [i for i in pend if i.startswith("A100-") and not re.search(r"fetch|prep|desc|DESC|report", i)]
    try:
        cap = 2 * 12 * 60 // 50                 # A100: 2 GPUs x 12 h / ~50 min per 10-episode shard
        if a40_idle and (a40_pend or len(a100_pend) > cap):
            print(f"\nSELF-CHECK 2: A40 {a40_idle} GPU(s) idle with {a40_pend} A40 task(s) pending and "
                  f"{len(a100_pend)} A100 evaluation task(s) not started (> {cap} = 12 h of A100 work: move some to the A40)")
        else:
            print(f"\nself-check 2 ok: A40 idle {a40_idle}; A40 pending {a40_pend}; A100 evaluations waiting {len(a100_pend)}")
    except NameError:
        print("\nself-check 2: a snapshot is missing")
    fc = read(root / "h200n/snap/report/DISK_FORECAST.txt")
    if fc:
        print("\nnew H200 disk forecast:\n   " + "\n   ".join(fc.strip().splitlines()[:8]))


if __name__ == "__main__":
    main()
