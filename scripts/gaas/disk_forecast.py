#!/usr/bin/env python3
"""New H200 disk forecast (plan v23 automation item 1, 12-01 Opus). Read-only, seconds, no GPU; run by results_push.sh
(h200n_part) into the snapshot as report/DISK_FORECAST.txt. Prints:
  * free space of the home (df), our running trainings (metrics.jsonl written in the last 20 min, as the slot job's gate
    counts them), each one's own ETA (the trainer's "ETA x h" on its last progress line), its resume.pt / export_final.pt
    now, and whether AUTO_CLEAN will remove them at its end (no gaas_queue.txt line seeds from its resume.pt)
  * resume.pt / export_final.pt / *.partial of runs that are NOT training (kept files, candidates for the user's list)
  * the dense caches under outputs/memory_v2/press (sizes)
  * the next two hand-overs: when, free space expected, the gate (72 x (runs training + 1) + 40, at least 160, as
    gaas_run.pbs), and the margin. Assumptions printed with it: a finishing run frees resume.pt + export_final.pt
    (12 GB assumed when not written yet) if AUTO_CLEAN applies; each hand-over's new run writes one resume.pt (72 GB)
    before the next hand-over; caches the next run must fetch are not counted (listed if known).
    12-08 12:4x (Opus, round of 12:30): with --next RUN... (the slot lists' ready runs in order, as results_push.sh
    finds them) hand-over k's new run is the k-th of them, and the dense caches it must fetch from the cache relay
    (data.roots under outputs/memory_v2/press without .verified; gaas_run.pbs fetches them BEFORE its disk gate)
    are counted with their relay manifest's total_bytes. The first version left them out: card 47T's
    dense_swap_T_g400_v1 (~26 GB) turned 12-09's "passes, margin +15" into ~11 GB short. Every export_*.pt of a run
    not training, and the exports a kept run already holds, are listed too (the first version listed only resume.pt
    / export_final.pt / *.partial).
  Last line: "FORECAST OK" or "FORECAST BAD: ..." (the gate fails at a hand-over less than 6 h away) - the HEALTH report
  turns that into a BAD line, and the 4-hourly inspection tells the user (plan v23 notify item 3).
  python3 scripts/gaas/disk_forecast.py [--root ~/mwam/FastWAM-memory2] [--free-gb N  (drill: pretend this much free)]
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import time
from pathlib import Path

GB = 1024 ** 3
BJ = dt.timezone(dt.timedelta(hours=8))


def size(p):
    try:
        return p.stat().st_size
    except OSError:
        return 0


def tree_size(d):
    n = 0
    for root, _, files in os.walk(d):
        for f in files:
            try:
                n += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return n


def kept_by_line(queue, run):
    pat = re.compile(r"schedule\.resume_from=\S*/outputs/fullft/" + re.escape(run) + r"/resume\.pt")
    return any(pat.search(ln) for ln in queue if not ln.lstrip().startswith("#"))


def eta_of(log):
    """(time of the last progress line, hours left) from '[fullft] 12-01 16:58:06 u ... ETA 2.3 h'."""
    try:
        with open(log, "rb") as fh:
            fh.seek(max(0, size(log) - 20000))
            tail = fh.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return None, None
    for ln in reversed(tail):
        m = re.search(r"\[fullft\] (\d\d)-(\d\d) (\d\d):(\d\d):(\d\d) u (\d+)/(\d+).*?ETA ([\d.]+) h", ln)
        if m:
            mo, d, h, mi, s = (int(x) for x in m.groups()[:5])
            now = dt.datetime.now(BJ)
            t = dt.datetime(now.year, mo, d, h, mi, s, tzinfo=BJ)
            return t, float(m.group(8))
    return None, None


def roots_of(queue, run):
    """dense cache folder names of a gaas_queue.txt line's data.roots (outputs/memory_v2/press/dense_*)."""
    for ln in queue:
        if ln.lstrip().startswith("#") or "|" not in ln or ln.split("|")[0].strip() != run:
            continue
        m = re.search(r"data\.roots=\[([^\]]*)\]", ln)
        return [Path(x).name for x in (m.group(1).split(",") if m else [])
                if "/outputs/memory_v2/press/dense_" in x]
    return []


def relay_bytes(name):
    """total_bytes of a cache on the cache relay (its RELAY_MANIFEST.json), None if it cannot be read."""
    try:
        import json
        from huggingface_hub import hf_hub_download
        return json.load(open(hf_hub_download("hhyfred/memwam-caches", f"{name}/RELAY_MANIFEST.json",
                                              repo_type="model")))["total_bytes"]
    except Exception:                                                     # noqa: BLE001
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=os.path.expanduser("~/mwam/FastWAM-memory2"))
    ap.add_argument("--free-gb", type=float, default=None, help="drill: use this free space instead of df")
    ap.add_argument("--next", nargs="*", default=[], help="ready runs of the slot lists, in order (results_push.sh)")
    a = ap.parse_args()
    R = Path(a.root)
    F = R / "outputs/fullft"
    queue = (R / "scripts/gaas/gaas_queue.txt").read_text().splitlines() if (R / "scripts/gaas/gaas_queue.txt").exists() else []
    now = dt.datetime.now(BJ)
    free = a.free_gb if a.free_gb is not None else shutil.disk_usage(os.path.expanduser("~")).free / GB
    print(f"disk forecast (new H200), {now:%F %H:%M} Beijing time; home free {free:.0f} GB"
          + ("  [DRILL: --free-gb]" if a.free_gb is not None else ""))
    running = []
    for m in F.glob("*/metrics.jsonl"):
        if time.time() - m.stat().st_mtime < 20 * 60:
            run = m.parent.name
            t, h = eta_of(F / f"QUEUE_{run}.log")
            end = (t + dt.timedelta(hours=h)) if t else None
            res = size(m.parent / "resume.pt") + size(m.parent / "resume.pt.partial")
            fin = size(m.parent / "export_final.pt")
            clean = not kept_by_line(queue, run)
            freed = (size(m.parent / "resume.pt") + (fin or 12 * GB)) if clean else 0
            # 12-05 18:40: a kept run (AUTO_CLEAN=0) also keeps its exports - export_watch removes an uploaded export only
            # with AUTO_CLEAN=1 - so at its end the last export and export_final.pt (12 GB each when not written yet)
            # stay and take space; press_g400 (12-05) kept its e5 export and would add e10 + final, which the first
            # version left out (forecast short 6 GB, really ~30 GB)
            adds = 0 if clean else (0 if fin else 12 * GB) + 12 * GB
            running.append({"run": run, "end": end, "resume": res, "freed": freed, "clean": clean, "adds": adds})
    running.sort(key=lambda x: x["end"] or now + dt.timedelta(days=99))
    print(f"\nrunning ({len(running)}):")
    for x in running:
        print(f"  {x['run']:<24} ends ~{x['end']:%m-%d %H:%M}" if x["end"] else f"  {x['run']:<24} ends ?", end="")
        print(f" | resume now {x['resume'] / GB:.0f} GB | at its end: "
              + (f"AUTO_CLEAN frees ~{x['freed'] / GB:.0f} GB" if x["clean"] else
                 f"resume.pt KEPT (a line seeds from it); its exports stay too: +~{x['adds'] / GB:.0f} GB at its end"))
    names = {x["run"] for x in running}
    print("\nlarge files of runs not training (kept; candidates for the user's deletion list):")
    tot = 0
    kept_running = {x["run"] for x in running if not x["clean"]}
    for p in sorted(set(list(F.glob("*/resume.pt")) + list(F.glob("*/export_final.pt")) + list(F.glob("*/*.partial"))
                        + list(F.glob("*/export_e*.pt")))):
        if p.parent.name in names and not (p.parent.name in kept_running and p.name.startswith("export_")):
            continue
        s = size(p)
        tot += s
        why = "a line seeds from it" if p.name == "resume.pt" and kept_by_line(queue, p.parent.name) else ""
        print(f"  {s / GB:6.0f} GB  {p.parent.name}/{p.name}  {dt.datetime.fromtimestamp(p.stat().st_mtime, BJ):%m-%d %H:%M}  {why}")
    print(f"  total {tot / GB:.0f} GB")
    print("\ndense caches (outputs/memory_v2/press):")
    for d in sorted((R / "outputs/memory_v2/press").glob("dense_*")):
        if d.is_dir():
            print(f"  {tree_size(d) / GB:6.1f} GB  {d.name}")
    print("\nnext hand-overs (a finishing run's GPU goes to the next ready run of its slot list):")
    bad, f_now, picks = [], free, 0
    # 12-01 20:3x: a run that is training but has not written its first resume.pt yet (joint4p at 20:18, 0 GB) writes
    # one (~72 GB) long before the next hand-over; the first version left it out and showed ~72 GB too much margin
    unwritten = [x["run"] for x in running if x["resume"] < 60 * GB]
    fetched, fetch_notes = 0.0, []
    for k, x in enumerate(running[:2]):
        if not x["end"]:
            continue
        nxt = a.next[k] if k < len(a.next) else None
        if nxt:
            for c in roots_of(queue, nxt):
                if (R / "outputs/memory_v2/press" / c / ".verified").exists():
                    continue
                b = relay_bytes(c)
                fetched += (b or 0) / GB
                fetch_notes.append(f"hand-over {k + 1} ({nxt}) fetches {c}: "
                                   + (f"{b / GB:.1f} GB (relay manifest)" if b else "size unknown (manifest not read), NOT counted"))
        f_k = (f_now + sum(y["freed"] - y["adds"] for y in running[:k + 1]) / GB - 72 * picks
               - 72 * len(unwritten) - fetched)
        others = len(running) - 1
        need = max(160, 72 * (others + 1) + 40)
        hours = (x["end"] - now).total_seconds() / 3600
        ok = f_k >= need
        print(f"  {k + 1}. ~{x['end']:%m-%d %H:%M} ({hours:+.1f} h, after {x['run']}"
              + (f", picks {nxt}" if nxt else "") + f"): free ~{f_k:.0f} GB, gate {need} GB "
              f"({others} other runs training) -> {'passes' if ok else 'SHORT by %.0f GB' % (need - f_k)} (margin {f_k - need:+.0f})")
        if not ok and hours < 6:
            bad.append(f"hand-over {k + 1} at ~{x['end']:%m-%d %H:%M} short by {need - f_k:.0f} GB")
        picks += 1
    print("  assumptions: freed = resume.pt + export_final.pt (12 GB if not written yet) when AUTO_CLEAN applies; a run "
          "whose resume.pt is kept adds its last export + export_final.pt (12 GB each if not written yet); each "
          "new run writes one resume.pt (72 GB) before the next hand-over; the caches the picked run fetches (with "
          "--next) are counted, before the gate as gaas_run.pbs does.")
    for n in fetch_notes:
        print(f"  {n}")
    if unwritten:
        print(f"  counted as 72 GB each (training, no resume.pt written yet): {', '.join(unwritten)}")
    print("\nFORECAST " + ("OK" if not bad else "BAD: " + "; ".join(bad)))


if __name__ == "__main__":
    main()
