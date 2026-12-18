"""12-19 (Opus): readiness of a RoboMME line that computes its events from the caches (data.events_rule; first user:
robomme16_y0 = H-25, the official-data model Y0), on THIS machine's data, CPU. gaas_run.pbs runs it in the container
(scripts/gaas/ready/<run>) instead of its automatic arprop checks, which look for outputs/fullft/events/events_<task>.json
-- a file such a line does not have.

With the training's own functions (DenseEpisodes, robomme_v41_events, check_ledger_slots), every episode of the line's
roots:
  1 (must pass) every episode has proprio_raw and is_video_demo (data.events_rule reads both);
  2 (must pass) the record's text positions are padding: Samples' own check with history.align=end, i.e. the last
    min(event_max, events) positions of the instruction (the longest instruction is 65 tokens, H100 12-19);
  3 (reported) events per episode by task, max / p99, next to the audit's second version on the H100 (AUDIT16_V2_NPZ.json,
    the same HDF5 rows; copied below from its log, 12-19 03:00) -- "same" or "DIFFERENT" per task; a difference is
    printed, not a failure (the audit's readings were made on the HDF5 rows, the model reads the caches);
  4 (reported) episodes whose record would need the registered deletion (> event_max) and episodes with shown rows.
Writes outputs/fullft/READY_arprop_<run> only if 1 and 2 pass.
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme16_y0_ready.py robomme16_y0 [--queue FILE] [--out DIR]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import numpy as np
import torch

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "src"))

# The audit's second version, events per episode (max / p99) by candidate, H100 12-19 03:00 (AUDIT2_npz.log, the
# body over 1,600 episodes; source check: v4 counts equal to the first version in 1600/1600 -> EQUIVALENT).
AUDIT2 = {
    "adj60": {"BinFill": (38, 36.02), "PickXtimes": (43, 42.01), "SwingXtimes": (21, 20.01), "StopCube": (4, 3.01),
              "VideoUnmask": (15, 11.04), "VideoUnmaskSwap": (17, 15.02), "ButtonUnmask": (18, 17.01),
              "ButtonUnmaskSwap": (24, 24.0), "PickHighlight": (30, 25.05), "VideoRepick": (36, 34.02),
              "VideoPlaceButton": (44, 42.02), "VideoPlaceOrder": (58, 56.02), "MoveCube": (14, 14.0),
              "InsertPeg": (18, 16.02), "PatternLock": (11, 11.0), "RouteStick": (11, 9.02)},
    "cum60": {"BinFill": (41, 38.03), "PickXtimes": (44, 43.01), "SwingXtimes": (21, 20.01), "StopCube": (4, 3.01),
              "VideoUnmask": (15, 12.03), "VideoUnmaskSwap": (18, 14.04), "ButtonUnmask": (18, 17.01),
              "ButtonUnmaskSwap": (25, 25.0), "PickHighlight": (29, 25.04), "VideoRepick": (36, 35.01),
              "VideoPlaceButton": (45, 43.02), "VideoPlaceOrder": (58, 55.03), "MoveCube": (16, 15.01),
              "InsertPeg": (19, 18.01), "PatternLock": (11, 11.0), "RouteStick": (39, 37.02)},
    "cum40": {"BinFill": (44, 42.02), "PickXtimes": (44, 44.0), "SwingXtimes": (23, 21.02), "StopCube": (4, 3.01),
              "VideoUnmask": (16, 12.04), "VideoUnmaskSwap": (18, 16.02), "ButtonUnmask": (18, 18.0),
              "ButtonUnmaskSwap": (27, 25.02), "PickHighlight": (31, 27.04), "VideoRepick": (37, 35.02),
              "VideoPlaceButton": (47, 45.02), "VideoPlaceOrder": (61, 59.02), "MoveCube": (21, 18.03),
              "InsertPeg": (24, 22.02), "PatternLock": (13, 13.0), "RouteStick": (43, 41.02)},
}


def line_of(queue: Path, run: str) -> str:
    for l in queue.read_text().splitlines():
        if l.startswith(f"{run} |"):
            return l.split("|")[1]
    raise SystemExit(f"[ready] no line {run!r} in {queue}")


def setting(sets: str, key: str, default: str = "") -> str:
    m = re.search(rf"(?:^|\s){re.escape(key)}=(\[[^\]]*\]|\S*)", sets)
    return m.group(1) if m else default


def as_list(v: str) -> list:
    return [x for x in v.strip("[]").split(",") if x]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run")
    ap.add_argument("--queue", default=str(R / "scripts/gaas/gaas_queue.txt"))
    ap.add_argument("--out", default=str(R / "outputs/fullft"))
    args = ap.parse_args()
    from fastwam.fullft.data import DenseEpisodes, check_ledger_slots, robomme_v41_events
    from fastwam.fullft.history import registered_cut

    sets = line_of(Path(args.queue), args.run)
    roots = [x.replace("/workspace/FastWAM-memory2", str(R)) for x in as_list(setting(sets, "data.roots"))]
    tasks = as_list(setting(sets, "data.tasks"))
    rule = setting(sets, "data.events_rule")
    shown = setting(sets, "data.shown")
    cap = int(setting(sets, "history.event_max", "32"))
    align = setting(sets, "history.align")
    shift = [x.replace("/workspace/FastWAM-memory2", str(R)) for x in as_list(setting(sets, "data.shift_roots"))]
    print(f"[ready] {args.run}: {len(roots)} roots, {len(tasks)} tasks, events {rule}, shown {shown!r}, event_max {cap}, "
          f"align {align!r}")
    if not rule:
        raise SystemExit("[ready] the line has no data.events_rule (use the automatic checks)")
    eps = DenseEpisodes(roots, tasks, shown=shown, shift_roots=shift)
    ok = True
    # 1: the two keys, every episode (the caches' own files, as robomme_v41_events reads them)
    missing = []
    for r in eps.records:
        e = torch.load(eps.folder(r) / "encodings.pt", map_location="cpu", weights_only=True, mmap=True)
        if "proprio_raw" not in e or "is_video_demo" not in e:
            missing.append(r["episode_id"])
    ok &= not missing
    if missing:
        print(f"[ready] 1 proprio_raw and is_video_demo missing in {len(missing)} / {len(eps.records)} episodes "
              f"{missing[:3]}")
        return finish(ok, args, "missing keys")
    events = robomme_v41_events(eps, rule)
    # 2: the text positions a record can fill (Samples' check)
    bad_text = []
    for r in eps.records:
        n = len(registered_cut(events.get(r["episode_id"], []), cap)) if align == "end" else cap
        most = min(cap, n)
        if most:
            try:
                check_ledger_slots(eps(r["episode_id"])["text"], most, r["episode_id"])
            except ValueError:
                bad_text.append(r["episode_id"])
    ok &= not bad_text
    # 3 + 4: per task, next to the audit's second version (printed first; gaas_run.pbs shows the last 8 lines)
    ref = AUDIT2.get(rule[len("v41_"):], {})
    report, differ, shown_tasks, over_all = [], [], [], 0
    for t in tasks:
        recs = [r for r in eps.records if r["task"] == t]
        counts = np.array([len(events.get(r["episode_id"], [])) for r in recs])
        over = int((counts > cap).sum())
        over_all += over
        with_shown = 0
        for r in recs:
            e = torch.load(eps.folder(r) / "encodings.pt", map_location="cpu", weights_only=True, mmap=True)
            with_shown += bool(e["is_video_demo"].bool().any())
        if with_shown:
            shown_tasks.append(f"{t}:{with_shown}")
        mx, p99 = int(counts.max()), round(float(np.percentile(counts, 99)), 2)
        want = ref.get(t)
        tag = "no reference" if want is None else ("same" if (mx, p99) == tuple(want) else f"DIFFERENT (audit {want})")
        if tag != "same":
            differ.append(f"{t} {mx}/{p99} vs {want}")
        report.append(f"[ready] 3 {t:17s} {len(recs):3d} eps  events max/p99 {mx}/{p99}  {tag};  over {cap}: {over}; "
                      f"with shown rows: {with_shown}")
    print("\n".join(report))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"ready_report_{args.run}.txt").write_text("\n".join(report) + "\n")
    print(f"[ready] 1 proprio_raw and is_video_demo: every episode ({len(eps.records)})")
    print(f"[ready] 2 record text positions are padding (align {align!r}): {len(eps.records) - len(bad_text)} / "
          f"{len(eps.records)} {bad_text[:3]}")
    print(f"[ready] 3 events per episode (max / p99) = the audit's second version in {len(tasks) - len(differ)} / "
          f"{len(tasks)} tasks (reported, not a condition){'; differ: ' + '; '.join(differ) if differ else ''}")
    print(f"[ready] 4 records over {cap} (registered deletion): {over_all} episodes; tasks with shown rows "
          f"(episodes): {', '.join(shown_tasks) or 'none'}")
    return finish(ok, args, f"rule {rule}, {len(eps.records)} episodes, text positions "
                  f"{'ok' if not bad_text else str(len(bad_text)) + ' episodes too long'}, audit-equal tasks "
                  f"{len(tasks) - len(differ)}/{len(tasks)}")


def finish(ok: bool, args, note: str) -> int:
    marker = Path(args.out) / f"READY_arprop_{args.run}"
    if ok:
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(note + "\n")
        print(f"[ready] READY -> {marker}")
        return 0
    print(f"[ready] NOT READY ({note})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
