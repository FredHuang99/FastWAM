"""H-29: two offline probes of a RoboMME 16-task export -- does the model read what we give it? 12-22 15:xx (Opus).
Registered (MemWAM_RoboMME_Decision_v2_20261217.md, row H-29; FableAnswer v34): after each exported checkpoint,
  (a) the demonstration segment's record (the ledger entries of phase "shown") replaced by ANOTHER episode's (same task),
  (b) the anchor frame (the history frame at row anchor_row, B3: row 16; frame 0 for a model with anchor_row 0)
      replaced by ANOTHER episode's anchor frame (same task),
and the change of the action loss. Change >= 2 % -> "reads" (the skeleton's E-06 line); below -> "does not read".
Tasks: all 16 are measured; the audit's "readable" ones are the ones the reading is about (H-22; the report lists
every task, nothing is dropped). DESCRIBED ONLY: no decision depends on it.

Data: the validation episodes of the run's OFFICIAL roots (dense_robomme_off_<Task>_v1, split "val"), the anchors of
data.val_anchors_per_task as in training's validation (val_items), the run's own rule / events / shown / shift
settings (train.build's construction), the same fixed noise draws in every condition (train.fixed_noise). The donor of
an episode is the next validation episode of the same task (cyclic). A model without a record (no "ledger" in its
samples, e.g. X) gets probe (b) only; an anchor whose history has no anchor-row slot yet (a <= anchor_row) is left out
of probe (b); a sample whose mixed record does not fit its text positions is left out of probe (a) (counted).

  PYTHONPATH=src python scripts/robomme/h29_probe.py --export outputs/fullft/robomme16_y0/export_e60000.pt \
      --out outputs/fullft/H29_robomme16_y0_e60000.json [--micro 4] [--noises 2] [--tasks BinFill,...]
"""
from __future__ import annotations

import argparse
import json
import statistics
import time
from collections import defaultdict
from dataclasses import replace
from pathlib import Path

import torch

DONOR = 10 ** 7          # donor frames are passed to proprio_of as frame + DONOR


def mix_shown(own, theirs, cap, registered):
    """probe (a): the sample's own record with its 'shown' entries replaced by the donor's (donor frames + DONOR);
    None when neither has a 'shown' entry (nothing to swap)."""
    from fastwam.fullft.history import registered_cut
    shown_d = [dict(x, frame=int(x["frame"]) + DONOR) for x in theirs if x.get("phase") == "shown"]
    if not shown_d and not any(x.get("phase") == "shown" for x in own):
        return None
    mixed = shown_d + [x for x in own if x.get("phase") != "shown"]
    return registered_cut(mixed, int(cap)) if registered else mixed[-int(cap):]


def two_proprio(own, theirs):
    """proprio_of for a mixed record: frames >= DONOR are the donor's."""
    return lambda f: theirs[f - DONOR] if f >= DONOR else own[f]


def swap_anchor(row, anchor_row, donor_latent):
    """probe (b): a copy of the sample with the history slot of frame anchor_row holding donor_latent; None if the
    sample's history has no such slot (anchor <= anchor_row)."""
    if "hist_ids" not in row:
        return None
    hit = (row["hist_ids"] == int(anchor_row)).nonzero(as_tuple=False).flatten()
    if not len(hit):
        return None
    out = dict(row)
    hl = row["hist_latent"].clone()
    hl[hit] = donor_latent.to(hl)
    out["hist_latent"] = hl
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--micro", type=int, default=4)
    ap.add_argument("--noises", type=int, default=2)
    ap.add_argument("--tasks", default="", help="comma list; default all tasks of the run")
    ap.add_argument("--all-roots", action="store_true", help="use every root of the run, not only the official ones")
    args = ap.parse_args()

    from fastwam.fullft.data import (DenseEpisodes, Samples, collate, record_tensors, check_ledger_slots,
                                     val_items, video_polarity, load_events)
    from fastwam.fullft.history import ledger_entries
    from fastwam.fullft.online import load_export
    from fastwam.fullft.train import fixed_noise, to_device

    t0 = time.time()
    device = "cuda"
    model, cfg, _ = load_export(args.export, device)
    model.eval()
    rule = cfg.rule
    roots = list(cfg.data.roots) if args.all_roots else [r for r in cfg.data.roots if "_off_" in Path(r).name]
    if not roots:
        raise SystemExit(f"no official root among {cfg.data.roots}")
    shift = [r for r in (getattr(cfg.data, "shift_roots", None) or []) if r in roots]
    tasks = [t for t in (args.tasks.split(",") if args.tasks else cfg.data.tasks) if t]
    episodes = DenseEpisodes(roots, tasks, capacity=cfg.data.episode_cache, shown=cfg.data.shown, shift_roots=shift)
    if cfg.data.events_rule:
        from fastwam.fullft.data import robomme_v41_events
        events = robomme_v41_events(episodes, cfg.data.events_rule)
    else:
        events = load_events(cfg.data.events, rule) if cfg.data.events else {}
    items = val_items(episodes, cfg.data.val_anchors_per_task)
    samples = Samples(episodes, items, rule, events, video_polarity(episodes), augment=False, seed=cfg.seed,
                      text_table=cfg.data.text_table)
    task_of = {r["episode_id"]: r["task"] for r in episodes.records}
    length = {r["episode_id"]: int(r["length"]) for r in episodes.records}
    by_task = defaultdict(list)
    for eid, _ in items:
        if eid not in by_task[task_of[eid]]:
            by_task[task_of[eid]].append(eid)
    donor = {}
    for t, eids in by_task.items():
        for k, eid in enumerate(eids):
            donor[eid] = eids[(k + 1) % len(eids)] if len(eids) > 1 else None
    anchor_row = int(getattr(rule, "anchor_row", 0))
    has_record = rule.variant == "arprop"
    print(f"[h29] {cfg.name}: {Path(args.export).name}; {len(items)} val anchors over {sum(map(len, by_task.values()))} "
          f"episodes of {len(by_task)} tasks; roots {len(roots)}; anchor_row {anchor_row}; record {has_record}", flush=True)

    def mixed_record(eid, a):
        """the sample's record with its 'shown' entries replaced by the donor's (None if impossible)"""
        d = donor.get(eid)
        if d is None:
            return None
        e, ed = episodes(eid), episodes(d)
        per_task = bool(rule.entries_by_task)
        cap = rule.cap(task_of[eid]) if per_task else None
        rule_e = replace(rule, event_max=cap) if per_task else rule
        own = ledger_entries(rule_e, a, events.get(eid, []), lambda f: e["proprio"][f])
        theirs = ledger_entries(rule_e, length[d], events.get(d, []), lambda f: ed["proprio"][f])
        mixed = mix_shown(own, theirs, rule_e.event_max, getattr(rule, "overflow", "") == "registered")
        if mixed is None:
            return None                                   # nothing to swap at this anchor
        return mixed, two_proprio(e["proprio"], ed["proprio"]), int(e["proprio"].shape[-1]), cap

    stats = defaultdict(lambda: defaultdict(list))        # task -> cond -> per-anchor mean loss
    skipped = defaultdict(lambda: defaultdict(int))
    with torch.no_grad():
        for start in range(0, len(samples), args.micro):
            idx = list(range(start, min(len(samples), start + args.micro)))
            rows = [samples[i] for i in idx]
            # (b) anchor frame swapped
            rows_b, ok_b = [], []
            for i, r in zip(idx, rows):
                eid, a = items[i]
                d = donor.get(eid)
                rb = swap_anchor(r, anchor_row, episodes(d)["latent"][min(anchor_row, length[d] - 1)]) \
                    if (d is not None and a > anchor_row) else None
                ok = rb is not None
                rb = rb if ok else dict(r)
                if not ok:
                    skipped[task_of[eid]]["anchor"] += 1
                rows_b.append(rb)
                ok_b.append(ok)
            # (a) demonstration record swapped
            rows_a, ok_a = [], []
            for i, r in zip(idx, rows):
                eid, a = items[i]
                ra = dict(r)
                ok = False
                if has_record and "ledger" in r:
                    m = mixed_record(eid, a)
                    if m is not None:
                        mixed, prop, pdim, cap = m
                        try:
                            if getattr(rule, "align", "") == "end" and mixed:
                                check_ledger_slots(r["text"], len(mixed), f"in {eid}")
                            ra.update(record_tensors(rule, mixed, prop, pdim, cap=cap))
                            ok = True
                        except ValueError:
                            skipped[task_of[eid]]["record_fit"] += 1
                if not ok:
                    skipped[task_of[eid]]["record"] += 1
                rows_a.append(ra)
                ok_a.append(ok)
            batch = to_device(collate(rows), device)
            batch_a = to_device(collate(rows_a), device) if any(ok_a) else None
            batch_b = to_device(collate(rows_b), device) if any(ok_b) else None
            per = defaultdict(lambda: defaultdict(list))
            for k in range(args.noises):
                noises = [fixed_noise(1000 * k + i, {"video": tuple(r["video_latent"].shape),
                                                     "action": tuple(r["actions"].shape)}, model, device)
                          for i, r in zip(idx, rows)]
                noise = {key: torch.stack([n[key] for n in noises]).squeeze(1) if key.startswith("t_") else
                         torch.stack([n[key] for n in noises]) for key in noises[0]}
                with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                    _, at = model.loss(batch, noise, model.history(batch))
                    aa = model.loss(batch_a, noise, model.history(batch_a))[1] if batch_a is not None else None
                    ab = model.loss(batch_b, noise, model.history(batch_b))[1] if batch_b is not None else None
                for j, i in enumerate(idx):
                    per[i]["true"].append(float(at[j].float()))
                    if aa is not None and ok_a[j]:
                        per[i]["record"].append(float(aa[j].float()))
                    if ab is not None and ok_b[j]:
                        per[i]["anchor"].append(float(ab[j].float()))
            for i in idx:
                t = task_of[items[i][0]]
                for c, v in per[i].items():
                    stats[t][c + ":" + str(i)] = statistics.mean(v)
            if start % (args.micro * 50) == 0:
                print(f"  {start}/{len(samples)} ({time.time() - t0:.0f} s)", flush=True)

    report = {"export": args.export, "run": cfg.name, "rule": str(rule), "roots": roots, "anchor_row": anchor_row,
              "noises": args.noises, "line": 0.02, "tasks": {}}
    for t in sorted(stats):
        s = stats[t]
        row = {"anchors": sum(1 for k in s if k.startswith("true:")), "skipped": dict(skipped[t])}
        for probe in ("record", "anchor"):
            keys = [k.split(":", 1)[1] for k in s if k.startswith(probe + ":")]
            if not keys:
                row[probe] = None
                continue
            tr = statistics.mean(s["true:" + i] for i in keys)
            sw = statistics.mean(s[probe + ":" + i] for i in keys)
            up = sum(s[probe + ":" + i] > s["true:" + i] for i in keys)
            rel = sw / tr - 1 if tr > 0 else float("nan")
            row[probe] = {"anchors": len(keys), "action_true": tr, "action_swapped": sw, "change": rel,
                          "higher_at": up, "reading": "reads (>= 2 %)" if rel >= 0.02 else "does not read (< 2 %)"}
        report["tasks"][t] = row
        msg = " ".join(f"{p} {100 * row[p]['change']:+.1f} % ({row[p]['anchors']})" if row[p] else f"{p} -"
                       for p in ("record", "anchor"))
        print(f"[h29] {t:18s} {msg}", flush=True)
    report["seconds"] = round(time.time() - t0)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(report, indent=1) + "\n")
    print(f"[h29] -> {args.out} ({report['seconds']} s)")


if __name__ == "__main__":
    main()
