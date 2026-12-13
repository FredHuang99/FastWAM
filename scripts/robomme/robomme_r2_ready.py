#!/usr/bin/env python3
"""RoboMME R2 (plan v23 card 43) readiness on the new H200, CPU only (12-04 08:08, Opus). Run by
scripts/gaas/ready/robomme_r2_<arm> inside the training job before the GPU is used; gaas_run.pbs then needs
outputs/fullft/READY_arprop_<run> (the name gaas_run.pbs reads for a run with its own readiness script, whatever the arm).
Checks, with the run's own line of scripts/gaas/gaas_queue.txt on top of configs/fullft/base_2task.yaml (= the trainer's
configuration, fastwam.fullft.config.load):
  1 the LIBERO base file is there with its .ok marker (gaas_run.pbs prepare_data fetched and checked it)
  2 the dense root has PickXtimes and BinFill episodes (RECORDS.json) and the history rule is the arm's
  3 record / clock arms: the last event_max text positions are padding in every episode (the trainer's own check)
  4 record arm: every episode has its event list; the events file was written with the line's thresholds (load_events
    with the rule, as the trainer); re-deriving the events from this machine's dense root (robomme_events.episode_events,
    V3C) gives the same lists, and no episode has more events than event_max
  5 the training samples build: the trainer's own Samples over the train anchors, 48 spread samples read (finite values;
    record arm: some samples carry entries)
On failure: outputs/fullft/READY_FAILED_<run> (the reason; the run's go file then skips it, so the slot jobs pass to the
next candidate instead of re-picking it) and exit 1. On success: READY_arprop_<run> (JSON) and exit 0.
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_r2_ready.py robomme_r2_arprop
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import torch

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "src"))
F = R / "outputs/fullft"
BASE_OK = Path("/workspace/FastWAM/resources/base/libero_optional_idm_2cam224.pt.ok")
ARMS = {"robomme_r2_ar": "ar", "robomme_r2_arprop": "arprop", "robomme_r2_clock": "arclk"}
# 12-13 (Opus; plan v25 card 54): the same checks for the body-record run on dense_robomme_v1 + the two generated roots
ARMS["robomme_g400_arprop"] = "arprop"


def queue_sets(run: str) -> list:
    for ln in (R / "scripts/gaas/gaas_queue.txt").read_text().splitlines():
        if ln.lstrip().startswith("#") or "|" not in ln:
            continue
        if ln.split("|")[0].strip() == run:
            return ln.split("|")[1].split()
    raise SystemExit(f"no line {run} in scripts/gaas/gaas_queue.txt")


def check(run: str) -> dict:
    from fastwam.fullft.config import load
    from fastwam.fullft.data import (DenseEpisodes, Samples, check_ledger_slots, load_events, train_items,
                                     video_polarity)
    out = {"run": run}
    want = ARMS.get(run)
    if want is None:
        raise ValueError(f"{run} is not one of {sorted(ARMS)}")
    cfg = load(str(R / "configs/fullft/base_2task.yaml"), [f"name={run}"] + queue_sets(run))
    rule = cfg.rule
    if rule.variant != want:
        raise ValueError(f"history variant {rule.variant}, the arm needs {want}")
    if not BASE_OK.exists() or Path(cfg.model.base) != BASE_OK.with_suffix(""):
        raise ValueError(f"LIBERO base not checked here ({BASE_OK} missing) or model.base is {cfg.model.base}")
    out["config"] = {"variant": rule.variant, "event_max": rule.event_max, "frame_epochs": cfg.schedule.frame_epochs,
                     "exports": list(cfg.schedule.export_at_epochs), "seed": cfg.seed, "tasks": list(cfg.data.tasks)}
    episodes = DenseEpisodes(cfg.data.roots, cfg.data.tasks)
    ids = [r["episode_id"] for r in episodes.records]
    per_task = {t: sum(1 for r in episodes.records if r["task"] == t) for t in cfg.data.tasks}
    if set(cfg.data.tasks) != {"PickXtimes", "BinFill"} or min(per_task.values()) == 0:
        raise ValueError(f"tasks {cfg.data.tasks}, episodes per task {per_task}")
    out["episodes"] = per_task
    if want in ("arprop", "arclk"):
        bad = []
        for i in ids:
            try:
                check_ledger_slots(episodes(i)["text"], rule.event_max, i)
            except ValueError:
                bad.append(i)
        if bad:
            raise ValueError(f"the last {rule.event_max} text positions are not padding in {len(bad)} episodes, "
                             f"e.g. {bad[:3]}")
        out["text_padding"] = f"last {rule.event_max} positions padding in {len(ids)} / {len(ids)} episodes"
    events = {}
    if want == "arprop":
        events = load_events(cfg.data.events, rule)                 # thresholds checked against the line's rule
        missing = [i for i in ids if i not in events]
        if missing:
            raise ValueError(f"no event list for {len(missing)} episodes, e.g. {missing[:3]}")
        from fastwam.fullft.robomme_events import V3C, episode_events
        roots = [Path(x) for x in cfg.data.roots]
        differ, longest = [], 0
        for i in ids:
            f = next((r / "cache" / i.replace("/", "_") / "encodings.pt" for r in roots
                      if (r / "cache" / i.replace("/", "_") / "encodings.pt").exists()), None)
            if f is None:
                raise ValueError(f"no encodings.pt for {i}")
            e = torch.load(f, map_location="cpu", weights_only=True, mmap=True)
            a = e["actions_raw"].numpy().astype(np.float64)
            valid = e["action_valid"].numpy().astype(bool)
            xyz = e["proprio_raw"].numpy().astype(np.float64)[:, :3]
            again = episode_events(a[:, -1], valid, xyz, V3C)
            norm = lambda xs: [(int(x["frame"]), int(x["arm"]), str(x["kind"]), int(x.get("confirmed", x["frame"])))
                               for x in xs]
            if norm(again) != norm(events[i]):
                differ.append(i)
            longest = max(longest, len(events[i]))
        if differ:
            raise ValueError(f"events re-derived from this dense root differ in {len(differ)} episodes, e.g. {differ[:3]}")
        if longest > rule.event_max:
            raise ValueError(f"an episode has {longest} events > event_max {rule.event_max}")
        out["events"] = (f"{len(ids)} episodes, every list equal to the one re-derived here (V3C); at most {longest} "
                         f"events per episode (event_max {rule.event_max})")
    items = train_items(episodes)
    train = Samples(episodes, items, rule, events, video_polarity(episodes), augment=True, seed=cfg.seed)
    pick = list(range(0, len(items), max(1, len(items) // 48)))[:48]
    with_entries = 0
    for k in pick:
        s = train[k]
        for name, v in s.items():
            if torch.is_tensor(v) and v.is_floating_point() and not bool(torch.isfinite(v).all()):
                raise ValueError(f"sample {k}: {name} is not finite")
        name = "hist_valid" if want == "ar" else "ledger_valid"     # data.Samples: frames / record or clock tokens
        if name in s and torch.is_tensor(s[name]) and bool(s[name].any()):
            with_entries += 1
    if want == "arprop" and with_entries == 0:
        raise ValueError("none of the read samples carries a record entry")
    upd = math.ceil(len(items) * cfg.schedule.frame_epochs / (cfg.schedule.micro_batch * cfg.schedule.accumulation))
    out["samples"] = {"train_anchors": len(items), "read": len(pick), "with_history_entries": with_entries,
                      "updates_about": upd}
    return out


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    run = argv[0]
    F.mkdir(parents=True, exist_ok=True)
    try:
        res = check(run)
    except Exception as e:                                           # noqa: BLE001 (any failure = not ready)
        (F / f"READY_FAILED_{run}").write_text(f"{type(e).__name__}: {e}\n")
        print(f"[r2-ready] {run}: NOT READY: {type(e).__name__}: {e}")
        return 1
    (F / f"READY_arprop_{run}").write_text(json.dumps(res) + "\n")
    (F / f"READY_FAILED_{run}").unlink(missing_ok=True)
    print(f"[r2-ready] {run}: READY {json.dumps(res)[:600]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
