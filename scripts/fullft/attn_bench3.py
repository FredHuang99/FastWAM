#!/usr/bin/env python3
"""12-17 (Opus; writer request W-04, user 03:06 "可以"): the decision cost END TO END, through the serving path itself
(online.decide_encoded: history selection, per-frame K / V cache, re-rotation, eviction, the current frame's prefill
and 10 denoising steps), in the steady state of an episode (one decision every 8 frames), with and without the batched
prefill (MWAM_PREFETCH / decide_encoded(prefetch_next): the one history frame the next decision needs is prefilled in
the same pass as this decision's current frame, instead of a separate prefill before the next decision).
Descriptive. New H200 (the machine of E1 / H-19), bf16, the released RoboTwin base, text length 128 (H-19 measured
it in the caches), random latents. Run as a GaaS script run (scripts/gaas/script/attn_bench3) ->
outputs/fullft/ATTN_BENCH3_h200n.json.

Reading, written before the run: the paper's efficiency paragraph takes row "prefetch" at 3 history frames over row
"none" (no memory), 10 denoising steps, as the cost of the memory; row "separate" (the path every evaluation of the
paper ran) is reported beside it. Same table for 1 / 8 / 16 / 32 frames (anchor + recent frames every 8), 5 denoising
steps at 0 / 3 frames, and the full method's record (arprop, 32 entries) at 3 frames. Each row: median, min, p90 over
30 timed decisions after 6 warm-up decisions; peak memory; the largest action difference between "separate" and
"prefetch" on the same decision (bf16 batching only).
  PYTHONPATH=src python scripts/fullft/attn_bench3.py --out outputs/fullft/ATTN_BENCH3_h200n.json
"""
from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

import torch

from fastwam.fullft.history import HistoryRule
from fastwam.fullft.model import FullModel
from fastwam.fullft.online import FrameCache, decide_encoded

STRIDE = 8


def rule_for(n: int, variant: str = "ar", event_max: int = 32) -> HistoryRule:
    if n == 0:
        return HistoryRule("none")
    if n == 3:
        recent = (16, 32)
    else:
        recent = tuple(STRIDE * k for k in range(1, n))          # anchor + (n - 1) recent frames every 8
    return HistoryRule(variant, recent=recent, event_max=event_max) if variant == "arprop" else HistoryRule("ar", recent=recent)


def load(arch: str, base: str, dev: str, variant: str) -> FullModel:
    torch.manual_seed(0)
    if variant == "arprop":
        model = FullModel.from_release(arch, base, "arprop", event_slots=32)
    else:
        model = FullModel.from_release(arch, base, "ar")
    model.requires_grad_(False)
    model.to(device=dev, dtype=torch.bfloat16).eval()          # as online.load_export
    model.compute_dtype = None
    with torch.no_grad():
        model.hist_gate.copy_(0.05 * torch.randn_like(model.hist_gate))
        if model.ledger is not None:
            model.ledger.weight.normal_(0, 0.02)
    model.attn_merge = False
    return model


def episode(model, rule, encoded, text, noises, start, warm, reps, prefetch, steps, ledger=None):
    """Steady-state decisions every STRIDE frames from `start`; returns times (ms) of the timed ones, actions."""
    cache = FrameCache()
    times, actions = [], []
    for j in range(warm + reps):
        current = start + STRIDE * j
        a, b = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
        torch.cuda.synchronize()
        a.record()
        out = decide_encoded(model, rule, cache, encoded, current, text, noises[j], steps, [], ledger,
                             prefetch_next=(current + STRIDE) if prefetch else None)
        b.record()
        torch.cuda.synchronize()
        if j >= warm:
            times.append(a.elapsed_time(b))
            actions.append(out["normalised"].float())
    return times, actions


def stats(times):
    s = sorted(times)
    return {"median_ms": round(statistics.median(s), 3), "min_ms": round(s[0], 3), "p90_ms": round(s[int(0.9 * (len(s) - 1))], 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--warm", type=int, default=6)
    ap.add_argument("--frames", default="0,1,3,8,16,32")
    ap.add_argument("--text-len", type=int, default=128)
    ap.add_argument("--arch", default="/workspace/FastWAM-memory2/configs/model/fastwam.yaml")
    ap.add_argument("--base", default="/workspace/FastWAM/resources/base/robotwin_uncond_3cam_384.pt")
    a = ap.parse_args()
    dev = "cuda:0"
    torch.backends.cuda.enable_cudnn_sdp(False)                 # as training and online.load_export
    p = torch.cuda.get_device_properties(0)
    res = {"what": "12-17 W-04: one decision end to end through online.decide_encoded, steady state, separate vs "
                   "batched (prefetch) history prefill (descriptive)",
           "reading": "the paper takes prefetch @ 3 frames over none, 10 steps; separate (what the evaluations ran) "
                      "beside it", "gpu": p.name, "torch": torch.__version__, "cuda": torch.version.cuda,
           "time": time.strftime("%Y-%m-%d %H:%M:%S"), "reps": a.reps, "warm": a.warm, "stride": STRIDE,
           "text_len": a.text_len, "rows": {}}
    t0 = time.time()
    frames = [int(x) for x in a.frames.split(",")]
    start = STRIDE * (max(frames) + 1)                            # every recent frame exists from the first decision
    n_frames = start + STRIDE * (a.warm + a.reps) + 1
    g = torch.Generator(device="cpu").manual_seed(1)
    model = load(a.arch, a.base, dev, "ar")
    res["params_b"] = round(sum(x.numel() for x in model.parameters()) / 1e9, 4)
    pd = model.proprio_encoder.in_features
    encoded = {i: (torch.randn(48, 1, 24, 20, generator=g).to(dev, torch.bfloat16), torch.randn(pd, generator=g).to(dev))
               for i in range(n_frames)}
    text = torch.zeros(1, a.text_len, model.proprio_encoder.out_features, device=dev, dtype=torch.bfloat16)
    nd = model.action.action_encoder.in_features if hasattr(model.action, "action_encoder") else 14
    noises = [torch.randn(1, 32, nd, generator=g).to(dev) for _ in range(a.warm + a.reps)]

    def row(name, rule, steps, prefetch, mdl, ledger=None):
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        times, acts = episode(mdl, rule, encoded, text, noises, start, a.warm, a.reps, prefetch, steps, ledger)
        r = stats(times)
        r["peak_mem_gb"] = round(torch.cuda.max_memory_allocated() / 2 ** 30, 2)
        res["rows"][name] = r
        print(f"[bench3] {name}: {r} ({round(time.time() - t0)} s)", flush=True)
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
        return acts

    with torch.no_grad():
        for steps in (10, 5):
            row(f"none_steps{steps}", rule_for(0), steps, False, model)
            for n in (frames if steps == 10 else [3]):
                if not n:
                    continue
                sep = row(f"separate_f{n}_steps{steps}", rule_for(n), steps, False, model)
                pre = row(f"prefetch_f{n}_steps{steps}", rule_for(n), steps, True, model)
                diff = max(float((x - y).abs().max()) for x, y in zip(sep, pre))
                res["rows"][f"prefetch_f{n}_steps{steps}"]["max_abs_action_diff_vs_separate"] = round(diff, 5)
        base10 = res["rows"]["none_steps10"]["median_ms"]
        base5 = res["rows"]["none_steps5"]["median_ms"]
        res["share"] = {k: round(100 * (v["median_ms"] / (base5 if k.endswith("steps5") else base10) - 1), 2)
                        for k, v in res["rows"].items() if not k.startswith("none")}
        # the full method's record: arprop, 32 entries, at 3 frames (prefetch and separate)
        del model, sep, pre
        torch.cuda.empty_cache()
        mp = load(a.arch, a.base, dev, "arprop")
        rule = rule_for(3, "arprop", 32)
        from fastwam.fullft.history import ledger_dim
        f = ledger_dim(32)
        ledger = (torch.randn(32, f, generator=g).to(dev), torch.ones(32, dtype=torch.bool, device=dev))
        for pf, name in ((False, "separate_f3_record32_steps10"), (True, "prefetch_f3_record32_steps10")):
            row(name, rule, 10, pf, mp, ledger=ledger)
            res["share"][name] = round(100 * (res["rows"][name]["median_ms"] / base10 - 1), 2)
    res["seconds"] = round(time.time() - t0)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(f"[bench3] share over none: {res['share']}", flush=True)
    print(f"[bench3] wrote {a.out} in {res['seconds']} s", flush=True)


if __name__ == "__main__":
    main()
