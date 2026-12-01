"""Plan v23 diagnostic 15(b) (claude/MemWAM_Tonight_20261201.md 6.5), written 12-01 (Opus) before any of these numbers
is measured. 5090, one GPU (~20 GB at --micro 2), read-only, DESCRIBED ONLY (no verdict word).
Question: in the countdown model (card 31, press_cd e30), which segment reads the countdown? Closed loop (CD_CHECK.json,
12-01) the first button stops at zero (24/30 exact) and the second does not (slope -0.15).
  Demos: the press_button demos of the dense cache's 'val' split (5 demos no training used; training reads 'train').
  Events: press_cd's own events file (data.events = events_press_button_v3d.json: every press entry carries 'button' and
    'remaining' = the countdown, annotate_remaining), the instruction from its own text table (the told sentence).
  Segments per demo (b = 1 left, 2 middle, 3 check; 'bottom' entries of that file):
    segment 1 = from the frame the first button-1 press enters the record (confirmed + lag) to the frame before the
      first button-2 press; segment 2 = from the frame the first button-2 press enters the record to the frame of the
      first check-button press. 9 anchors evenly in each.
      12-01 22:50 fix (the 20:34 run gave segment 2 no anchors): the events file never holds a check-button press --
      the expert ends the demo AT the check press, with no rise, so rule A cannot confirm it (events.py v2 / v3 note,
      11-03; per_demo "3": 0 in all 5 demos). The frame of the check press is then the demo's last frame (n - 1);
      the JSON says which end each demo used. Definition otherwise unchanged; nothing measured was chosen from.
  Conditions per segment of button b: the true countdown; every button-b entry's countdown replaced by 0; replaced by 5
    (the other button's entries untouched; the same anchors and the same fixed noise draws in all three).
  Per anchor: the action loss (mean over --noises fixed draws, train.fixed_noise), as diagnostic 7(c) / obs_probe.
  Report: per segment the mean action loss under each condition and the relative change ((replaced - true) / true),
    the share of anchors where the replaced loss is higher; per demo the same.
  Written before measuring (6.5): segment 1 changes by >= 10 %; segment 2 by < 2 % ("the second segment does not read
    the countdown"). Status records the numbers beside it; nothing is chosen from them.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/diag15b_5090.py [--item press_cd:e30] [--noises 2] [--micro 2]
Writes outputs/fullft/DIAG_V23_DIAG15B.json.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import statistics
import subprocess
from pathlib import Path

import torch

R = Path("/workspace/FastWAM-memory2")
F = R / "outputs/fullft"
TASK = "press_button"
HFPY = "/opt/hf-tools/bin/python" if Path("/opt/hf-tools/bin/python").exists() else "/opt/mwam/bin/python"


def evenly(lo: int, hi: int, n: int):
    if hi < lo:
        return []
    if hi == lo or n == 1:
        return [lo]
    return sorted({round(lo + (hi - lo) * k / (n - 1)) for k in range(n)})


def locate(run: str, tag: str):
    name = f"{run}_{tag}"
    for d in (F / "exports" / name, F / "exports_hf_backup/exports" / name, Path("/mnt/hf/relay_mirror/memwam-fullft/exports") / name):
        if (d / f"export_{tag}.pt").exists():
            return d
    r = subprocess.run([HFPY, str(R / "scripts/memory_v2/migrate/relay.py"), "ls", "--prefix", f"exports/{name}",
                        "--repo", "hhyfred/memwam-fullft"], capture_output=True, text=True, cwd=str(R))
    if f"export_{tag}.pt.sha256 " not in r.stdout:
        return None
    subprocess.run(["bash", str(R / "scripts/fullft/export_fetch.sh")], cwd=str(R),
                   env={**os.environ, "RUN": run, "TAG": tag, "POLL": "60"})
    d = F / "exports" / name
    return d if (d / f"export_{tag}.pt").exists() else None


def first_bottom(evs, b):
    xs = [e for e in evs if e.get("kind") == "bottom" and e.get("button") == b]
    return min(xs, key=lambda e: int(e["frame"])) if xs else None


def replaced(events, eids, b, value):
    out = dict(events)
    for eid in eids:
        evs = copy.deepcopy(events[eid])
        for e in evs:
            if e.get("button") == b and e.get("remaining") is not None:
                e["remaining"] = int(value)
        out[eid] = evs
    return out


def losses(model, cfg, episodes, items, events, noises, micro, device):
    from fastwam.fullft.data import Samples, collate, video_polarity
    from fastwam.fullft.train import fixed_noise, to_device
    samples = Samples(episodes, items, cfg.rule, events, video_polarity(episodes), augment=False, seed=cfg.seed,
                      next_event=cfg.next_event_head, zoom_root=cfg.data.zoom_root, next_pose=cfg.next_pose,
                      text_table=cfg.data.text_table)
    loss = [[] for _ in items]
    with torch.no_grad():
        for start in range(0, len(samples), micro):
            idx = list(range(start, min(len(samples), start + micro)))
            rows = [samples[i] for i in idx]
            batch = to_device(collate(rows), device)
            for k in range(noises):
                nz = [fixed_noise(1000 * k + i, {"video": tuple(r["video_latent"].shape), "action": tuple(r["actions"].shape)},
                                  model, device) for i, r in zip(idx, rows)]
                noise = {key: torch.stack([n[key] for n in nz]).squeeze(1) if key.startswith("t_") else
                         torch.stack([n[key] for n in nz]) for key in nz[0]}
                with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                    _, act = model.loss(batch, noise, model.history(batch))
                for j, i in enumerate(idx):
                    loss[i].append(float(act[j].float()))
    return [statistics.mean(v) for v in loss]


def summary(true, alt):
    n = len(true)
    if not n:
        return {"anchors": 0}
    mt, ma = statistics.mean(true), statistics.mean(alt)
    return {"anchors": n, "loss_true": round(mt, 6), "loss_replaced": round(ma, 6),
            "relative_change_pct": round(100.0 * (ma - mt) / mt, 2) if mt else None,
            "higher_at": sum(a > t for a, t in zip(alt, true))}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--item", default="press_cd:e30")
    ap.add_argument("--noises", type=int, default=2)
    ap.add_argument("--micro", type=int, default=2)
    ap.add_argument("--anchors", type=int, default=9)
    a = ap.parse_args()
    from fastwam.fullft.data import DenseEpisodes, load_events
    from fastwam.fullft.online import load_export
    outp = F / "DIAG_V23_DIAG15B.json"
    run, tag = a.item.split(":")
    d = locate(run, tag)
    if d is None:
        print(f"[d15b] STOP: {a.item} not on this machine and not on the relay")
        return 1
    sha = d / f"export_{tag}.pt.sha256"
    if sha.exists() and subprocess.run(["sha256sum", "-c", "--quiet", sha.name], cwd=str(d)).returncode != 0:
        print(f"[d15b] STOP: sha256 mismatch at {d}")
        return 1
    device = "cuda"
    model, cfg, _ = load_export(str(d / f"export_{tag}.pt"), device)
    if getattr(cfg.rule, "count_mode", "") != "remaining":
        print(f"[d15b] STOP: {a.item} has no countdown (history count_mode {cfg.rule.count_mode!r})")
        return 1
    for root in cfg.data.roots:
        if not (Path(root) / ".verified").exists():
            print(f"[d15b] {Path(root).name} not verified here: fetching it from the cache relay", flush=True)
            subprocess.run([HFPY, str(R / "scripts/fullft/cache_relay.py"), "get", "--name", Path(root).name, "--dest",
                            str(Path(root).parent)], cwd=str(R))
    for p in cfg.data.events:
        if not Path(p).exists():
            print(f"[d15b] STOP: events file {p} missing")
            return 1
    episodes = DenseEpisodes(cfg.data.roots, cfg.data.tasks, capacity=cfg.data.episode_cache)
    recs = [r for r in episodes.records if r["task"] == TASK and r.get("split") == "val"]
    events = load_events(cfg.data.events)
    lag = int(cfg.rule.lag)
    seg_items = {1: [], 2: []}
    per_demo = {}
    for r in recs:
        eid, n = r["episode_id"], int(r["length"])
        evs = events.get(eid, [])
        b1, b2, b3 = (first_bottom(evs, b) for b in (1, 2, 3))
        row = {"length": n, "first_press_frame": {str(b): (None if e is None else int(e["frame"])) for b, e in
                                                   ((1, b1), (2, b2), (3, b3))},
               "presses": {str(b): sum(1 for e in evs if e.get("kind") == "bottom" and e.get("button") == b) for b in (1, 2, 3)}}
        if b1 is not None and b2 is not None:
            s = int(b1.get("confirmed", b1["frame"])) + lag
            seg_items[1] += [(eid, x) for x in evenly(max(1, s), min(n - 1, int(b2["frame"]) - 1), a.anchors)]
        row["segment_2_end"] = "first check-button event" if b3 is not None else "last frame (the check press ends the demo)"
        if b2 is not None:
            s = int(b2.get("confirmed", b2["frame"])) + lag
            end2 = int(b3["frame"]) if b3 is not None else n - 1
            seg_items[2] += [(eid, x) for x in evenly(max(1, s), min(n - 1, end2), a.anchors)]
        per_demo[eid] = row
    rep = {"run": "plan v23 diagnostic 15(b): press_cd e30, countdown replaced per segment, held-out demos (described)",
           "item": a.item, "from": str(d), "history": str(cfg.rule), "events": list(cfg.data.events),
           "val_demos": [r["episode_id"] for r in recs], "noises": a.noises, "per_demo": per_demo, "segments": {}}
    for b in (1, 2):
        items = seg_items[b]
        seg = {"anchors": len(items)}
        if not items:
            rep["segments"][str(b)] = seg
            continue
        eids = sorted({e for e, _ in items})
        true = losses(model, cfg, episodes, items, events, a.noises, a.micro, device)
        for v in (0, 5):
            alt = losses(model, cfg, episodes, items, replaced(events, eids, b, v), a.noises, a.micro, device)
            seg[f"replaced_by_{v}"] = summary(true, alt)
            seg[f"replaced_by_{v}"]["per_demo"] = {
                e: summary([t for (x, _), t in zip(items, true) if x == e], [q for (x, _), q in zip(items, alt) if x == e])
                for e in eids}
            print(f"[d15b] segment {b}, countdown -> {v}: {json.dumps({k: w for k, w in seg[f'replaced_by_{v}'].items() if k != 'per_demo'})}",
                  flush=True)
        rep["segments"][str(b)] = seg
        outp.write_text(json.dumps(rep, indent=1) + "\n")
    rep["expectation_written_before"] = "segment 1: change >= 10 %; segment 2: change < 2 % (does not read the countdown)"
    rep["verdict"] = "DESCRIBED" if all(rep["segments"].get(str(b), {}).get("anchors") for b in (1, 2)) else "PARTIAL"
    outp.write_text(json.dumps(rep, indent=1) + "\n")
    print(f"DIAG 15B {rep['verdict']} -> {outp}")
    return 0 if rep["verdict"] == "DESCRIBED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
