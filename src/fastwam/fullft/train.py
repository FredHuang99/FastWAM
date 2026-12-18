"""Full fine-tuning trainer (single GPU; plan v10 A.3 / nodes N5, N7, N9, N11; 12-17: optional data parallel on one
node under torchrun, see dist.py -- without torchrun nothing changes).

    PYTHONPATH=src python -m fastwam.fullft.train train  --config configs/fullft/ar_2task.yaml [--set k=v ...]
    PYTHONPATH=src python -m fastwam.fullft.train smoke  --config ... [--updates 200]     (N5: 2 episodes, overfit)
    PYTHONPATH=src python -m fastwam.fullft.train probe  --config ... [--micro 4 8 16]   (memory / speed per batch)
    PYTHONPATH=src python -m fastwam.fullft.train export --config ... --resume <resume.pt> --out <weights.pt>

Weights fp32, compute bf16 (autocast), AdamW (fused), linear warmup + cosine to min_lr_ratio, gradient clipping;
each joint layer recomputed in backward (model.checkpoint_layers). Every frame of every train episode is an anchor;
one "frame-epoch" = every anchor once. Writes its own log: <run>/logs/train_<time>.txt, metrics to
<run>/metrics.jsonl, the single resume checkpoint <run>/resume.pt (overwritten), bf16 exports
<run>/export_e<epoch>.pt (what the closed loop loads) and <run>/SUMMARY.json at the end (queue verdicts read it).
<run>/STOP: save the resume checkpoint and exit at the next update.

    torchrun --standalone --nproc_per_node=4 -m fastwam.fullft.train train --config ...   (12-17, dist.py: same global
    batch, updates, schedule and exports as one GPU; accumulation must be a multiple of the GPU count)
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional

import numpy as np
import torch

from . import dist as ddp
from .config import RunConfig, load
from .data import (DenseEpisodes, Samples, collate, decision_weight, load_events, next_pose_target, train_items,
                   val_items, video_polarity)
from .model import FullModel

BJ = timezone(timedelta(hours=8))
ARM = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]


class Logger:
    def __init__(self, run_dir: Path, tag: str, echo: bool = True):
        (run_dir / "logs").mkdir(parents=True, exist_ok=True)
        self.path = run_dir / "logs" / f"{tag}_{datetime.now(BJ):%Y%m%d_%H%M}.txt"
        self.file = self.path.open("a", encoding="utf-8")
        self.echo = echo                               # 12-17: data-parallel ranks > 0 write their file only

    def __call__(self, *parts):
        line = f"[fullft] {datetime.now(BJ):%m-%d %H:%M:%S} " + " ".join(str(p) for p in parts)
        if self.echo:
            print(line, flush=True)
        self.file.write(line + "\n")
        self.file.flush()


def atomic_save(obj, path: Path) -> None:
    tmp = path.with_name(path.name + ".partial")
    torch.save(obj, tmp)
    os.replace(tmp, path)


def write_json(path: Path, value) -> None:
    tmp = path.with_name(path.name + ".partial")
    tmp.write_text(json.dumps(value, indent=1, allow_nan=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# ----------------------------------------------------------------------------- setup
def build(cfg: RunConfig, device: str, log, limit_episodes: int = 0):
    rule = cfg.rule
    episodes = DenseEpisodes(cfg.data.roots, cfg.data.tasks, capacity=cfg.data.episode_cache, shown=cfg.data.shown,
                             shift_roots=cfg.data.shift_roots)
    if limit_episodes:
        keep = []
        for task in cfg.data.tasks:
            keep += [r["episode_id"] for r in episodes.split("train") if r["task"] == task][:limit_episodes]
        items = [(e, a) for e, a in train_items(episodes) if e in set(keep)]
        vitems = items[:: max(1, len(items) // 64)][:64]                 # smoke: measure on the SAME anchors
    else:
        items, vitems = train_items(episodes), val_items(episodes, cfg.data.val_anchors_per_task)
    events = load_events(cfg.data.events, rule) if cfg.data.events else {}    # 11-16: rule thresholds checked
    if cfg.data.events_rule:                                       # 12-19 RoboMME Y0: v4.1 events from the caches
        from .data import robomme_v41_events
        events = robomme_v41_events(episodes, cfg.data.events_rule)
        log(f"events: rule {cfg.data.events_rule} computed from {len(events)} episodes' proprio_raw / is_video_demo "
            f"(max {max((len(v) for v in events.values()), default=0)} per episode)")
    polarity = video_polarity(episodes)
    train = Samples(episodes, items, rule, events, polarity, augment=True, seed=cfg.seed, decision=cfg.decision,
                    next_event=cfg.next_event_head, zoom_root=cfg.data.zoom_root, next_pose=cfg.next_pose,
                    text_table=cfg.data.text_table)
    val = Samples(episodes, vitems, rule, events, polarity, augment=False, seed=cfg.seed,
                  next_event=cfg.next_event_head, zoom_root=cfg.data.zoom_root,
                  next_pose=cfg.next_pose, text_table=cfg.data.text_table)   # validation losses stay unweighted
    log(f"data: {len(items)} train anchors ({len({e for e, _ in items})} episodes), {len(vitems)} val anchors; "
        f"tasks {cfg.data.tasks}; video_valid polarity '{polarity}'; history {rule}")
    if cfg.decision is not None:                                     # plan v19 3.2 (1)
        w = [decision_weight(train.events.get(e, []), a, *cfg.decision) for e, a in items]
        share = sum(x != 1.0 for x in w) / max(1, len(w))
        log(f"decision-point weighting {cfg.decision}: {share:.1%} of the train anchors weighted "
            f"(mean weight {sum(w) / max(1, len(w)):.3f})")
    if cfg.next_event_head:
        log(f"next-event head: loss weight {cfg.model.next_event_loss}")
    if cfg.next_pose is not None:                                    # 11-23 (2b)
        ok = [next_pose_target(train.events.get(e, []), a, episodes(e)["proprio"], cfg.next_pose)[1]
              for e, a in items[::max(1, len(items) // 2000)]]
        log(f"next-pose head: loss weight {cfg.model.next_pose_loss}, kinds {cfg.next_pose}; "
            f"{sum(ok) / max(1, len(ok)):.1%} of the train anchors have such an event ahead (sampled)")
    model = FullModel.from_release(cfg.model.architecture, cfg.model.base, rule.variant, rule.event_slots,
                                   cfg.model.video_shift, cfg.model.action_shift, rule.ledger_features,
                                   next_event=cfg.next_event_head, next_pose=cfg.next_pose is not None)
    model.set_trainable(cfg.model.train_video, cfg.model.lora_rank)
    if cfg.model.init_from:                       # 12-16 paper skeleton H-12: weights of another run's export
        st = torch.load(cfg.model.init_from, map_location="cpu", weights_only=False, mmap=True)
        from .config import RunConfig as _RC, _build as _b
        srule = _b(_RC, st["config"]).rule
        for k in ("variant", "event_slots", "ledger_features"):
            if getattr(srule, k) != getattr(rule, k):
                raise ValueError(f"model.init_from {cfg.model.init_from}: rule.{k} {getattr(srule, k)!r} != this run's "
                                 f"{getattr(rule, k)!r}")
        model.load_state_dict(st["weights"], strict=True)
        log(f"weights from {cfg.model.init_from} (strict; a fresh optimizer and schedule; a resume.pt, if any, "
            f"still takes precedence)")
        del st
    model.checkpoint_layers = cfg.model.checkpoint_layers
    model.compute_dtype = torch.bfloat16
    model.to(device=device, dtype=torch.float32)
    n_all = sum(p.numel() for p in model.parameters())
    n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
    log(f"model: {n_all / 1e9:.3f} B parameters, {n_train / 1e9:.3f} B trainable (train_video={cfg.model.train_video}); "
        f"base {cfg.model.base}")
    return model, train, val


def optimizer_for(model: FullModel, cfg: RunConfig):
    decay, no_decay, gates = [], [], []
    for name, p in model.named_parameters():
        if not p.requires_grad:
            continue
        if name == "hist_gate":
            gates.append(p)
        elif p.ndim < 2:
            no_decay.append(p)
        else:
            decay.append(p)
    o = cfg.optim
    groups = [{"params": decay, "weight_decay": o.weight_decay, "lr_scale": 1.0},
              {"params": no_decay, "weight_decay": 0.0, "lr_scale": 1.0},
              {"params": gates, "weight_decay": 0.0, "lr_scale": o.gate_lr_scale}]
    groups = [g for g in groups if g["params"]]
    try:
        return torch.optim.AdamW(groups, lr=o.lr, betas=tuple(o.betas), fused=True)
    except (RuntimeError, TypeError):
        return torch.optim.AdamW(groups, lr=o.lr, betas=tuple(o.betas))


def resume_source(run: Path, resume_from: str, smoke: bool = False) -> Optional[Path]:
    """Checkpoint a training run starts from: its own resume.pt if present; else schedule.resume_from (11-17 plan v13
    E7, a new run seeded from another run's resume.pt; a missing file is an error, never a silent fresh start); else
    None. Smoke runs always start fresh."""
    if smoke:
        return None
    own = Path(run) / "resume.pt"
    if own.is_file():
        return own
    if resume_from:
        seed = Path(resume_from)
        if not seed.is_file():
            raise FileNotFoundError(f"schedule.resume_from {seed} does not exist")
        return seed
    return None


def lr_at(update: int, total: int, cfg: RunConfig) -> float:
    o = cfg.optim
    if update < o.warmup_steps:
        return o.lr * (update + 1) / o.warmup_steps
    progress = min(1.0, (update - o.warmup_steps) / max(1, total - o.warmup_steps))
    return o.lr * (o.min_lr_ratio + (1 - o.min_lr_ratio) * 0.5 * (1 + math.cos(math.pi * progress)))


def to_device(batch: dict, device) -> dict:
    return {k: v.to(device, non_blocking=True) for k, v in batch.items()}


# ----------------------------------------------------------------------------- evaluation
def fixed_noise(i: int, shapes, model: FullModel, device) -> dict:
    g = torch.Generator().manual_seed(1_000_003 * (i + 1))
    out = {"video": torch.randn(shapes["video"], generator=g), "action": torch.randn(shapes["action"], generator=g)}
    for key, sched in (("t_video", model.video_scheduler), ("t_action", model.action_scheduler)):
        u = torch.rand((1,), generator=g)
        out[key] = sched._phi(u, sched.shift) * float(sched.num_train_timesteps)
    out["sample"] = torch.randn(shapes["action"], generator=g)
    return {k: v.to(device) for k, v in out.items()}


@torch.no_grad()
def evaluate(model: FullModel, val: Samples, device, micro: int, sample_windows: int = 32, steps: int = 10,
             normaliser=None) -> Dict[str, float]:
    model.eval()
    vids, acts, arm, arm8 = [], [], [], []
    nce, nacc, npose, nzero = [], [], [], []
    for start in range(0, len(val), micro):
        rows = [val[i] for i in range(start, min(len(val), start + micro))]
        batch = to_device(collate(rows), device)
        noises = [fixed_noise(start + j, {"video": tuple(r["video_latent"].shape), "action": tuple(r["actions"].shape)},
                              model, device) for j, r in enumerate(rows)]
        noise = {k: torch.stack([n[k] for n in noises]).squeeze(1) if k.startswith("t_") else
                 torch.stack([n[k] for n in noises]) for k in noises[0]}
        with torch.autocast("cuda", dtype=torch.bfloat16, enabled=batch["actions"].is_cuda, cache_enabled=False):
            history = model.history(batch)
            aux = {} if model.aux_heads else None
            v, a = model.loss(batch, noise, history, aux=aux)
            vids += v.float().tolist()
            acts += a.float().tolist()
            if aux and "next_event" in aux:
                nce += aux["next_event"].float().tolist()
                nacc += aux["next_event_correct"].float().tolist()
            if aux and "next_pose" in aux:
                ok = aux["next_pose_valid"].bool()
                npose += aux["next_pose"][ok].float().tolist()
                nzero += aux["next_pose_zero"][ok].float().tolist()
            if start < sample_windows:
                sample_batch = dict(batch, latent=batch["video_latent"][:, :, 0:1])
                pred = model.sample(sample_batch, noise["sample"], steps, history)
        if start < sample_windows and normaliser is not None:
            for j in range(len(rows)):
                p = normaliser.denormalize(pred[j].float().cpu())
                t = normaliser.denormalize(batch["actions"][j].float().cpu())
                valid = batch["action_valid"][j].cpu()
                err = (p - t)[valid][:, ARM]
                arm.append(float(err.square().mean().sqrt()))
                arm8.append(float(err[:8].square().mean().sqrt()))
    model.train()
    out = {"val_video": float(np.mean(vids)), "val_action": float(np.mean(acts))}
    if arm:
        out.update(val_arm_rmse=float(np.mean(arm)), val_arm_rmse_8=float(np.mean(arm8)))
    if nce:
        out.update(val_next_event=float(np.mean(nce)), val_next_event_acc=float(np.mean(nacc)))
    if npose:                                         # 11-23 (2b): error and the error of predicting "no motion"
        out.update(val_next_pose=float(np.mean(npose)), val_next_pose_zero=float(np.mean(nzero)))
    return out


def normaliser_for(cfg: RunConfig):
    try:
        from fastwam.memory_s1.common import ReleaseNormalizer
        return ReleaseNormalizer(cfg.model.stats)
    except Exception:                                      # noqa: BLE001 (metrics only)
        return None


# ----------------------------------------------------------------------------- training
def objective(cfg: RunConfig, v: torch.Tensor, a: torch.Tensor, batch: dict, aux: Optional[dict],
              accumulation: int) -> torch.Tensor:
    """The micro-batch loss. With every plan v19 3.2 part off (no 'loss_weight' in the batch, no aux) it is exactly
    the earlier expression (the off branch is that expression, verbatim)."""
    if "loss_weight" in batch:                             # (1) decision-point weighting: both losses multiplied
        w = batch["loss_weight"].to(v.dtype)
        loss = (cfg.model.video_loss * (w * v).mean() + cfg.model.action_loss * (w * a).mean()) / accumulation
    else:
        loss = (cfg.model.video_loss * v.mean() + cfg.model.action_loss * a.mean()) / accumulation
    if aux and "next_event" in aux:                        # (2) next-event head (cross entropy, not weighted)
        loss = loss + cfg.model.next_event_loss * aux["next_event"].mean() / accumulation
    if aux and "next_pose" in aux:                         # 11-23 (2b) next-pose head (0 where no event is left)
        loss = loss + cfg.model.next_pose_loss * aux["next_pose"].mean() / accumulation
    return loss


def train(cfg: RunConfig, args, smoke: bool = False) -> dict:
    world, rank, local_rank = ddp.env()               # 12-17: (1, 0, 0) without torchrun -> the single-GPU path
    if world > 1 and smoke:
        raise ValueError("smoke runs on one GPU (start it without torchrun)")
    ddp.init(world, local_rank)
    summary = _train(cfg, args, smoke, world, rank)
    ddp.finish(world)
    return summary


def _train(cfg: RunConfig, args, smoke: bool, world: int, rank: int) -> dict:
    device = "cuda"
    lead = rank == 0                                   # 12-17: rank 0 alone logs, evaluates, exports and saves
    run = cfg.run_dir
    run.mkdir(parents=True, exist_ok=True)
    log = Logger(run, ("smoke" if smoke else "train") + ("" if lead else f"_rank{rank}"), echo=lead)
    log(f"run {run}; config: {json.dumps(cfg.to_dict())}")
    if world > 1:
        log(f"data parallel: rank {rank} of {world} GPUs (dist.py)")
    torch.manual_seed(cfg.seed)
    random.seed(cfg.seed)
    torch.backends.cuda.matmul.allow_tf32 = True
    model, train_set, val_set = build(cfg, device, log, limit_episodes=1 if smoke else 0)
    if lead:
        write_json(run / "run_config.json", cfg.to_dict())
    opt = optimizer_for(model, cfg)
    s = cfg.schedule
    per_update = s.micro_batch * s.accumulation       # global samples per update (all ranks together)
    accum = ddp.rank_accumulation(s.accumulation, world)   # micro-batches per rank per update
    total = s.max_updates or math.ceil(s.frame_epochs * len(train_set) / per_update)
    if smoke:
        total = args.updates
        cfg.optim.warmup_steps = min(cfg.optim.warmup_steps, max(1, total // 10))
    state = {"update": 0, "epoch": 0, "position": 0}
    resume = run / "resume.pt"
    source = resume_source(run, s.resume_from, smoke)
    if source is not None:
        for r in range(world):                         # 12-17: one rank at a time (each copy is ~72 GB in host memory)
            if r == rank:
                ck = torch.load(source, map_location="cpu", weights_only=False)
                model.load_state_dict(ck["model"], strict=True)
                opt.load_state_dict(ck["optimizer"])
                state = ck["state"]
                del ck
            ddp.barrier(world)
        log(f"resumed from {source}: update {state['update']}, epoch {state['epoch']}, position {state['position']}")
        if source != resume:
            if state["update"] >= total:
                raise ValueError(f"seed {source} is at update {state['update']} >= this run's {total} updates: "
                                 "nothing to train (raise schedule.frame_epochs)")
            log(f"seeded from {source} (plan v13 E7): weights, optimizer, data position and done exports "
                f"{state.get('exports', [])} of that run; LR from this run's schedule: {lr_at(state['update'], total, cfg):.2e} "
                f"at update {state['update']} of {total}")
    if world > 1:                                      # 12-17: identical weights everywhere, then per-rank noise
        ddp.broadcast_params(model, world)
        torch.manual_seed(cfg.seed + 7919 * rank)
        random.seed(cfg.seed + 7919 * rank)
    normaliser = normaliser_for(cfg)
    exports = sorted(float(e) for e in s.export_at_epochs)
    done_exports = {float(x) for x in state.get("exports", [])}
    metrics_path = run / ("metrics_smoke.jsonl" if smoke else "metrics.jsonl")
    if smoke:
        start_check = step0_check(model, val_set, device, log)
        base = evaluate(model, val_set, device, s.micro_batch, 16, cfg.model.sample_steps, normaliser)
        log("smoke step-0 fixed-noise losses:", json.dumps(base))
    log(f"updates: {total} (micro {s.micro_batch} x accumulation {s.accumulation} = {per_update} samples / update; "
        f"{len(train_set)} anchors per frame-epoch)" + (f"; {world} GPUs, {accum} micro-batches each per update"
                                                       if world > 1 else ""))
    if s.noise_seed and not smoke and state["update"] == 0:
        torch.manual_seed(s.noise_seed + 7919 * rank)
        torch.cuda.manual_seed_all(s.noise_seed + 7919 * rank)
        log(f"noise_seed {s.noise_seed}: training random draws reseeded (data order, augmentation, init unchanged)")
    model.train()
    torch.cuda.reset_peak_memory_stats()
    t0 = time.monotonic()
    seen = 0
    running = []
    running_aux = []                                   # plan v19 3.2 (2): (cross entropy, accuracy) per micro-batch
    running_pose = []                                  # 11-23 (2b): (error sum, zero-prediction sum, valid count)
    grad_parts: Dict[str, float] = {}
    bad_steps = skipped = 0
    while state["update"] < total:
        train_set.epoch = state["epoch"]
        perm = np.random.default_rng(cfg.seed * 1000 + state["epoch"]).permutation(len(train_set))[state["position"]:]
        order = ddp.shard(perm.tolist(), s.micro_batch, world, rank)   # 12-17: the whole remaining order on one GPU
        loader = torch.utils.data.DataLoader(
            torch.utils.data.Subset(train_set, order), batch_size=s.micro_batch, shuffle=False,
            num_workers=cfg.data.num_workers, collate_fn=collate, pin_memory=True, drop_last=True,
            persistent_workers=False, prefetch_factor=4 if cfg.data.num_workers else None)
        micro = 0
        for batch in loader:
            batch = to_device(batch, device)
            with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                aux = {} if model.aux_heads else None
                v, a = model.loss(batch, aux=aux)
                loss = objective(cfg, v, a, batch, aux, s.accumulation)
            loss.backward()
            running.append((float(v.detach().mean()), float(a.detach().mean())))
            if aux and "next_event" in aux:
                running_aux.append((float(aux["next_event"].detach().mean()), float(aux["next_event_correct"].mean())))
            if aux and "next_pose" in aux:
                running_pose.append((float(aux["next_pose"].detach().sum()), float(aux["next_pose_zero"].sum()),
                                     float(aux["next_pose_valid"].sum())))
            micro += 1
            state["position"] += s.micro_batch * world       # global samples (the resume position)
            seen += s.micro_batch * world
            if micro % accum:
                continue
            ddp.sync_grads(model.parameters(), world)        # 12-17: summed over the ranks (no-op on one GPU)
            lr = lr_at(state["update"], total, cfg)
            for g in opt.param_groups:
                g["lr"] = lr * g["lr_scale"]
            if state["update"] == 0:
                grad_parts = grad_norms(model)
                log("first update gradient norms per part:", json.dumps(grad_parts))
            norm = torch.nn.utils.clip_grad_norm_([p for p in model.parameters() if p.requires_grad], cfg.optim.grad_clip)
            if torch.isfinite(norm):
                opt.step()
                bad_steps = 0
            else:                                          # never let a non-finite gradient reach the weights
                bad_steps += 1
                skipped += 1
                log(f"non-finite gradient norm at update {state['update'] + 1}: step skipped ({skipped} so far)")
                if bad_steps >= 5:
                    opt.zero_grad(set_to_none=True)
                    log("5 consecutive non-finite gradients: stopping (run the gradcheck command)")
                    if lead:
                        write_json(run / ("SMOKE.json" if smoke else "SUMMARY.json"),
                                   {"status": "nonfinite_gradients", "update": state["update"], "pass": False})
                    return {"status": "nonfinite_gradients", "pass": False}
            opt.zero_grad(set_to_none=True)
            state["update"] += 1
            u = state["update"]
            epoch_float = state["epoch"] + state["position"] / len(train_set)
            if not lead and (u % s.log_every == 0 or u == 1):    # 12-17: ranks > 0 keep no running means
                running, running_aux, running_pose = [], [], []
            if lead and (u % s.log_every == 0 or u == 1):
                el = time.monotonic() - t0
                vm, am = np.mean([r[0] for r in running]), np.mean([r[1] for r in running])
                row = {"update": u, "epoch": round(epoch_float, 4), "lr": lr, "loss_video": vm, "loss_action": am,
                       "grad_norm": float(norm), "samples_per_s": seen / el,
                       "peak_gib": torch.cuda.max_memory_allocated() / 2 ** 30,
                       "gate_abs_mean": float(model.hist_gate.detach().abs().mean())}
                extra = ""
                if running_aux:
                    row["loss_next_event"] = float(np.mean([r[0] for r in running_aux]))
                    row["next_event_acc"] = float(np.mean([r[1] for r in running_aux]))
                    extra = f" next {row['loss_next_event']:.3f} acc {row['next_event_acc']:.2f}"
                    running_aux = []
                if running_pose:
                    n = max(1.0, sum(r[2] for r in running_pose))
                    row["loss_next_pose"] = sum(r[0] for r in running_pose) / n
                    row["next_pose_zero"] = sum(r[1] for r in running_pose) / n
                    extra += f" pose {row['loss_next_pose']:.4f} (zero {row['next_pose_zero']:.4f})"
                    running_pose = []
                with metrics_path.open("a") as f:
                    f.write(json.dumps(row) + "\n")
                eta = (total - u) * per_update / max(1e-9, seen / el) / 3600
                log(f"u {u}/{total} ep {epoch_float:.3f} lr {lr:.2e} video {vm:.4f} action {am:.4f} gn {float(norm):.2f} "
                    f"{seen / el:.1f} samples/s peak {row['peak_gib']:.1f} GiB gate {row['gate_abs_mean']:.4f} "
                    f"ETA {eta:.1f} h{extra}")
                running = []
            if lead and ((u % s.eval_every == 0 and not smoke) or u == total):
                ev = evaluate(model, val_set, device, s.micro_batch, 32, cfg.model.sample_steps, normaliser)
                ev.update(update=u, epoch=round(epoch_float, 4))
                with metrics_path.open("a") as f:
                    f.write(json.dumps({"eval": ev}) + "\n")
                log("eval", json.dumps(ev))
            for e in exports:
                if e not in done_exports and epoch_float >= e and not smoke:
                    if lead:
                        export(model, run / f"export_e{int(e) if e == int(e) else e}.pt", cfg, state, log)
                    done_exports.add(e)
                    state["exports"] = sorted(done_exports)
            for n in s.export_at_updates:              # 12-18: exports at update counts (export_e<updates>.pt)
                if int(n) not in state.setdefault("exports_at_updates", []) and u >= int(n) and not smoke:
                    if lead:
                        export(model, run / f"export_e{int(n)}.pt", cfg, state, log)
                    state["exports_at_updates"] = sorted(state["exports_at_updates"] + [int(n)])
            stop = ddp.flag_from_rank0(lead and (run / "STOP").exists(), world, device)   # same update everywhere
            if lead and not smoke and (u % s.resume_every == 0 or stop or u == total):
                atomic_save({"model": model.state_dict(), "optimizer": opt.state_dict(), "state": dict(state)}, resume)
                log(f"resume checkpoint saved at update {u}")
            if stop:
                log("STOP found: exiting after saving")
                return {"status": "stopped", "update": u}
            if s.stop_after and u >= s.stop_after and not smoke:     # 11-17: H100 vs H200 parity run
                summary = {"status": "stopped_after", "updates": u, "epochs": epoch_float,
                           "samples_per_s": seen / (time.monotonic() - t0),
                           "peak_gib": torch.cuda.max_memory_allocated() / 2 ** 30, "skipped_steps": skipped}
                if lead:
                    write_json(run / "SUMMARY.json", summary)
                log("stop_after reached:", json.dumps(summary))
                return summary
            if u >= total:
                break
        if state["update"] < total:
            state["epoch"] += 1
            state["position"] = 0
    if not lead:                                       # 12-17: rank 0 evaluates, exports and writes SUMMARY.json
        return {"status": "complete", "rank": rank, "updates": state["update"]}
    summary = {"status": "complete", "updates": state["update"], "epochs": state["epoch"] + state["position"] / len(train_set),
               "samples_per_s": seen / (time.monotonic() - t0), "peak_gib": torch.cuda.max_memory_allocated() / 2 ** 30,
               "final_eval": evaluate(model, val_set, device, s.micro_batch, 32 if not smoke else 16,
                                      cfg.model.sample_steps, normaliser)}
    if smoke:
        summary["step0"] = start_check
        summary["step0_eval"] = base
        drop = 1 - summary["final_eval"]["val_action"] / max(1e-12, base["val_action"])
        summary["action_loss_drop"] = drop
        summary["first_grad_norms"] = grad_parts
        video_ok = cfg.model.train_video == "frozen" or grad_parts.get("video", 0.0) > 0
        ok = (start_check["max_abs_diff"] == 0.0 and summary["peak_gib"] <= 135 and drop >= 0.8 and video_ok
              and grad_parts.get("action", 0.0) > 0 and all(math.isfinite(x) for x in summary["final_eval"].values()))
        summary["pass"] = bool(ok)
        log(f"SMOKE {'PASS' if ok else 'FAIL'}: step-0 history == none: {start_check}; peak {summary['peak_gib']:.1f} GiB "
            f"(<= 135); {summary['samples_per_s']:.1f} samples/s; fixed-noise action loss drop {drop:.1%} (>= 80 %)")
    else:
        export(model, run / "export_final.pt", cfg, state, log)
    write_json(run / ("SMOKE.json" if smoke else "SUMMARY.json"), summary)
    log("summary", json.dumps(summary))
    return summary


@torch.no_grad()
def grad_norms(model: FullModel) -> Dict[str, float]:
    """L2 norm of the gradients per part (video / action / proprio / gate / extra): a part that should train must not be
    0 (11-11 smoke: autocast's weight-cast cache made the video expert's casts outside autograd)."""
    out: Dict[str, float] = {}
    for name, p in model.named_parameters():
        if p.grad is None:
            continue
        part = ("video" if name.startswith("mot.mixtures.video") else "action" if name.startswith("mot.mixtures.action")
                else name.split(".")[0])
        out[part] = out.get(part, 0.0) + float(p.grad.float().square().sum())
    return {k: v ** 0.5 for k, v in out.items()}


@torch.no_grad()
def step0_check(model: FullModel, val: Samples, device, log) -> dict:
    """Non-degenerate start: with every gate at 0 the history must not change the released model's output."""
    rows = [val[i] for i in range(min(4, len(val)))]
    batch = to_device(collate(rows), device)
    noise = [fixed_noise(i, {"video": tuple(r["video_latent"].shape), "action": tuple(r["actions"].shape)}, model, device)
             for i, r in enumerate(rows)]
    noise = {k: torch.stack([n[k] for n in noise]).squeeze(1) if k.startswith("t_") else torch.stack([n[k] for n in noise])
             for k in noise[0]}
    model.eval()
    with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
        h = model.history(batch)
        v1, a1 = model.loss(batch, noise, h)
        v0, a0 = model.loss(batch, noise, None)
    model.train()
    out = {"history_frames": int(batch["hist_valid"].sum()) if "hist_valid" in batch else 0,
           "max_abs_diff": float(max((v1 - v0).abs().max(), (a1 - a0).abs().max()))}
    log("step-0 check (gates 0): history vs none", json.dumps(out))
    return out


def export(model: FullModel, path: Path, cfg: RunConfig, state: dict, log) -> None:
    """bf16 inference weights (LoRA merged is not done: the online loader rebuilds the same structure)."""
    weights = {k: v.detach().to(torch.bfloat16).cpu() for k, v in model.state_dict().items()}
    atomic_save({"weights": weights, "config": cfg.to_dict(), "state": dict(state),
                 "variant": model.variant, "train_video": cfg.model.train_video}, path)
    log(f"exported {path} ({path.stat().st_size / 2 ** 30:.1f} GiB)")


# ----------------------------------------------------------------------------- probe (memory / speed)
def probe(cfg: RunConfig, args) -> None:
    device = "cuda"
    log = Logger(cfg.run_dir, "probe")
    model, train_set, _ = build(cfg, device, log, limit_episodes=1)
    opt = optimizer_for(model, cfg)
    model.train()
    report = []
    for micro in args.micro:
        try:
            torch.cuda.empty_cache()
            torch.cuda.reset_peak_memory_stats()
            times = []
            for k in range(args.steps):
                rows = [train_set[(k * micro + j) % len(train_set)] for j in range(micro)]
                batch = to_device(collate(rows), device)
                torch.cuda.synchronize()
                t = time.monotonic()
                with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                    v, a = model.loss(batch)
                    (v.mean() + a.mean()).backward()
                opt.step()
                opt.zero_grad(set_to_none=True)
                torch.cuda.synchronize()
                times.append(time.monotonic() - t)
            sec = float(np.median(times[1:] or times))
            row = {"micro": micro, "seconds_per_micro": sec, "samples_per_s": micro / sec,
                   "peak_gib": torch.cuda.max_memory_allocated() / 2 ** 30}
        except torch.OutOfMemoryError:
            row = {"micro": micro, "oom": True}
            opt.zero_grad(set_to_none=True)
        report.append(row)
        log("probe", json.dumps(row))
    write_json(cfg.run_dir / "PROBE.json", {"history": str(cfg.rule), "rows": report})


def gradcheck(cfg: RunConfig, args) -> None:
    """One micro batch, forward + backward under each setting; per-part gradient norms; for the first setting with a
    non-finite gradient, autograd anomaly mode names the operation that produced it."""
    device = "cuda"
    log = Logger(cfg.run_dir, "gradcheck")
    model, train_set, _ = build(cfg, device, log, limit_episodes=1)
    model.train()
    rows = [train_set[(97 * j) % len(train_set)] for j in range(args.micro[0])]
    batch = to_device(collate(rows), device)
    log(f"batch: anchors {batch['anchor'].tolist()}, history frames "
        f"{int(batch['hist_valid'].sum()) if 'hist_valid' in batch else 0}")
    settings = [("no history, recompute", False, True), ("history, recompute", True, True),
                ("no history, no recompute", False, False), ("history, no recompute", True, False)]
    first_bad = None
    for name, use_history, ckpt in settings:
        model.zero_grad(set_to_none=True)
        model.checkpoint_layers = ckpt
        torch.manual_seed(0)
        with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
            v, a = model.loss(batch, history="auto" if use_history else None)
            loss = v.mean() + a.mean()
        loss.backward()
        parts = grad_norms(model)
        bad = [k for k, x in parts.items() if not math.isfinite(x)]
        log(f"{name}: loss video {float(v.detach().mean()):.4f} action {float(a.detach().mean()):.4f} finite "
            f"{bool(torch.isfinite(loss))}; grads {json.dumps(parts)}; non-finite parts {bad}")
        if bad and first_bad is None:
            first_bad = (name, use_history, ckpt)
    if first_bad is not None:
        from torch.nn.attention import SDPBackend, sdpa_kernel
        name, use_history, ckpt = first_bad
        for label, backends in (("no cuDNN attention", [SDPBackend.EFFICIENT_ATTENTION, SDPBackend.MATH]),
                                ("math attention only", [SDPBackend.MATH])):
            model.zero_grad(set_to_none=True)
            model.checkpoint_layers = ckpt
            try:
                with sdpa_kernel(backends), torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                    v, a = model.loss(batch, history="auto" if use_history else None)
                    loss = v.mean() + a.mean()
                loss.backward()
                parts = grad_norms(model)
                log(f"{name}, {label}: grads {json.dumps(parts)}; non-finite parts "
                    f"{[k for k, x in parts.items() if not math.isfinite(x)]}")
            except RuntimeError as error:
                log(f"{name}, {label}: {str(error)[:300]}")
        log(f"anomaly mode on: {name} (no recompute, to name the forward op)")
        model.zero_grad(set_to_none=True)
        model.checkpoint_layers = False
        try:
            with torch.autograd.detect_anomaly(check_nan=True):
                with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                    v, a = model.loss(batch, history="auto" if use_history else None)
                (v.mean() + a.mean()).backward()
            log("anomaly mode: no error raised")
        except RuntimeError as error:
            import traceback
            log("anomaly:", str(error)[:600])
            log("".join(traceback.format_exc().splitlines(True)[-12:]))
    model.zero_grad(set_to_none=True)


def nanhunt(cfg: RunConfig, args) -> None:
    """Which training batches give non-finite gradients, with and without history, and which single samples cause
    it (11-11 smoke: ~70 % of updates non-finite at micro 8 although a 2-sample gradcheck was clean). No optimizer
    step: the weights stay the released ones throughout."""
    device = "cuda"
    log = Logger(cfg.run_dir, "nanhunt")
    model, train_set, _ = build(cfg, device, log, limit_episodes=1)
    model.train()
    micro = args.micro[0]
    perm = np.random.default_rng(cfg.seed * 1000).permutation(len(train_set)).tolist()

    def run(rows, use_history, anomaly=False):
        model.zero_grad(set_to_none=True)
        batch = to_device(collate(rows), device)
        torch.manual_seed(1234)
        ctx = torch.autograd.detect_anomaly(check_nan=True) if anomaly else torch.enable_grad()
        with ctx:
            with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                v, a = model.loss(batch, history="auto" if use_history else None)
                loss = v.mean() + a.mean()
            loss.backward()
        parts = grad_norms(model)
        return bool(torch.isfinite(loss)), [k for k, x in parts.items() if not math.isfinite(x)], float(loss)

    bad_batches = []
    for b in range(args.batches):
        rows = [train_set[i] for i in perm[b * micro:(b + 1) * micro]]
        res_h = run(rows, True)
        res_n = run(rows, False) if "hist_valid" in rows[0] else res_h
        anchors = [int(r["anchor"]) for r in rows]
        log(f"batch {b}: anchors {anchors}; history: loss finite {res_h[0]} non-finite grads {res_h[1]}; "
            f"no history: loss finite {res_n[0]} non-finite grads {res_n[1]}")
        if res_h[1] or res_n[1]:
            bad_batches.append((b, rows, bool(res_h[1]), bool(res_n[1])))
    log(f"non-finite batches: {len(bad_batches)} / {args.batches} "
        f"(with history {sum(x[2] for x in bad_batches)}, without {sum(x[3] for x in bad_batches)})")
    from torch.nn.attention import SDPBackend, sdpa_kernel

    def draws(batch):
        """The exact random draws model.loss makes after torch.manual_seed(1234) (same order, dtypes, devices)."""
        torch.manual_seed(1234)
        clean = batch["video_latent"].to(torch.bfloat16)
        actions = batch["actions"].to(torch.bfloat16)
        b = clean.shape[0]
        nv = torch.randn_like(clean)
        tv = model.video_scheduler.sample_training_t(b, clean.device, torch.bfloat16)
        na = torch.randn_like(actions)
        ta = model.action_scheduler.sample_training_t(b, actions.device, torch.bfloat16)
        return {"video": nv, "t_video": tv, "action": na, "t_action": ta}

    def run_noise(batch, noise, use_history, backends=None, ckpt=True, anomaly=False):
        model.zero_grad(set_to_none=True)
        model.checkpoint_layers = ckpt
        ctx = sdpa_kernel(backends) if backends else torch.enable_grad()
        actx = torch.autograd.detect_anomaly(check_nan=True) if anomaly else torch.enable_grad()
        with ctx, actx:
            with torch.autocast("cuda", dtype=torch.bfloat16, cache_enabled=False):
                v, a = model.loss(batch, noise, history="auto" if use_history else None)
                loss = v.mean() + a.mean()
            loss.backward()
        parts = grad_norms(model)
        model.checkpoint_layers = cfg.model.checkpoint_layers
        return [k for k, x in parts.items() if not math.isfinite(x)]

    for b, rows, with_h, without_h in bad_batches[:2]:
        batch = to_device(collate(rows), device)
        noise = draws(batch)
        log(f"batch {b}: t_video {[round(float(x), 2) for x in noise['t_video']]}; "
            f"t_action {[round(float(x), 2) for x in noise['t_action']]}")
        log(f"batch {b}, explicit draws (must reproduce): non-finite {run_noise(batch, noise, False)}")
        single = []
        for j in range(len(rows)):
            one = {k: v[j:j + 1] for k, v in batch.items()}
            nj = {k: v[j:j + 1] for k, v in noise.items()}
            bad = run_noise(one, nj, False)
            single.append(bad)
            if bad:
                log(f"batch {b} sample {j} (anchor {int(rows[j]['anchor'])}, t_video {float(noise['t_video'][j]):.2f}, "
                    f"t_action {float(noise['t_action'][j]):.2f}) ALONE with its own draws: non-finite {bad}")
        log(f"batch {b}: samples non-finite alone with their batch draws: {[j for j, x in enumerate(single) if x]}")
        for label, backends in (("efficient only", [SDPBackend.EFFICIENT_ATTENTION]), ("math only", [SDPBackend.MATH]),
                                ("cudnn only", [SDPBackend.CUDNN_ATTENTION])):
            try:
                log(f"batch {b}, {label}: non-finite {run_noise(batch, noise, False, backends)}")
            except RuntimeError as error:
                log(f"batch {b}, {label}: {str(error)[:200]}")
        log(f"batch {b}, no recompute: non-finite {run_noise(batch, noise, False, ckpt=False)}")
        culprit = next((j for j, x in enumerate(single) if x), None)
        if culprit is not None:
            one = {k: v[culprit:culprit + 1] for k, v in batch.items()}
            nj = {k: v[culprit:culprit + 1] for k, v in noise.items()}
            try:
                run_noise(one, nj, False, ckpt=False, anomaly=True)
                log("anomaly mode: no error raised")
            except RuntimeError as error:
                import traceback
                log("anomaly:", str(error)[:500])
                log("".join(traceback.format_exc().splitlines(True)[-14:]))
            break


def safe_attention_backends() -> None:
    """11-11 H200 (torch 2.10 nv25.11): the cuDNN attention backward returns NaN for some inputs
    (ScaledDotProductCudnnAttentionBackward0; nanhunt: a single sample at t_video 552 / t_action 892 fails with cuDNN,
    the same batch is finite with the efficient or the math kernel). The released FastWAM attention is plain SDPA, so
    disabling the cuDNN backend changes the kernel, not the computation."""
    torch.backends.cuda.enable_cudnn_sdp(False)


def main(argv: Optional[List[str]] = None) -> None:
    safe_attention_backends()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("train", "smoke", "probe", "export", "gradcheck", "nanhunt"))
    ap.add_argument("--batches", type=int, default=24, help="nanhunt: training micro batches to test")
    ap.add_argument("--config", required=True)
    ap.add_argument("--set", action="append", default=[], dest="overrides")
    ap.add_argument("--updates", type=int, default=200, help="smoke: number of updates")
    ap.add_argument("--micro", type=int, nargs="+", default=[4, 8, 16], help="probe: micro batches to try")
    ap.add_argument("--steps", type=int, default=4, help="probe: timed steps per micro batch")
    ap.add_argument("--resume", default="")
    ap.add_argument("--out", default="")
    args = ap.parse_args(argv)
    cfg = load(args.config, args.overrides)
    if args.command == "train":
        train(cfg, args)
    elif args.command == "smoke":
        s = train(cfg, args, smoke=True)
        sys.exit(0 if s.get("pass") else 1)
    elif args.command == "probe":
        probe(cfg, args)
    elif args.command == "gradcheck":
        gradcheck(cfg, args)
    elif args.command == "nanhunt":
        nanhunt(cfg, args)
    else:
        model = FullModel.from_release(cfg.model.architecture, cfg.model.base, cfg.rule.variant, cfg.rule.event_slots,
                                       ledger_features=cfg.rule.ledger_features, next_event=cfg.next_event_head,
                                       next_pose=cfg.next_pose is not None)
        model.set_trainable(cfg.model.train_video, cfg.model.lora_rank)
        if args.resume:
            ck = torch.load(args.resume, map_location="cpu", weights_only=False)
            model.load_state_dict(ck["model"], strict=True)
            export(model, Path(args.out), cfg, ck["state"], print)
        else:                                # 11-28 (RoboMME closed-loop plumbing smoke): the untrained base as an
            export(model, Path(args.out), cfg, {"update": 0, "note": "base weights, no training"}, print)   # export


if __name__ == "__main__":
    main()
