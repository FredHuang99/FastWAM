#!/usr/bin/env python3
"""12-15 (Opus; paper prep E1): inference cost of the gated history attention, old path vs the exact merge
(src/fastwam/fullft/fastattn.py), and how it grows with the number of history frames. Descriptive (no verdict).

A. one attention call at the real shapes (FullModel._attend; 24 heads x 128; the current frame = 120 tokens, the
   action chunk = 32 tokens; each history frame = 120 keys), per variant:
     none_old   no history, the old call (an all-true mask tensor is passed, as the code does)
     none_fast  no history, mask None (the merge mode's call)
     old        history, the old gated mixture (current keys attended twice, materialised additive mask)
     merged     history, the exact merge (one pass over the current keys, one over the history keys, LSE merge)
   for the prefill call (120 queries x 120 current keys) and the denoising call (32 queries x 152 current keys).
B. the real model (released RoboTwin base, variant ar, gates set to small random values so the history path runs;
   weights do not change the timing): one decision = prefill of the current frame + 10 denoising steps
   (FullModel.sample), per number of history frames and per path; plus the prefill of one new history frame (what a
   decision adds with the online frame cache) and of all n frames from scratch (a design without a cache); the
   largest difference between the two paths' sampled actions from the same noise (bf16).
Timing: CUDA events, warm-up first, median of --reps. Writes --out (JSON) and prints a short table.
  python scripts/fullft/attn_bench.py --out outputs/fullft/ATTN_BENCH_h200n.json [--frames 0,1,3,8,16,32] [--reps 30]
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
import time
import types
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from fastwam.fullft.model import FullModel, History, rerotate  # noqa: E402

TPF, ACT, HEADS, HD = 120, 32, 24, 128


def timed(fn, reps: int, warm: int = 5) -> dict:
    for _ in range(warm):
        fn()
    torch.cuda.synchronize()
    out = []
    for _ in range(reps):
        a, b = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
        a.record()
        fn()
        b.record()
        torch.cuda.synchronize()
        out.append(a.elapsed_time(b))
    return {"median_ms": round(statistics.median(out), 4), "min_ms": round(min(out), 4),
            "p90_ms": round(sorted(out)[int(0.9 * (len(out) - 1))], 4)}


def part_a(frames, reps, dev):
    w = HEADS * HD
    dummy = types.SimpleNamespace(num_heads=HEADS, hist_gate=(0.05 * torch.randn(1, HEADS)).to(dev, torch.bfloat16),
                                  attn_merge=False)
    res = {}
    for call, (s, cur) in {"prefill": (TPF, TPF), "denoise": (ACT, TPF + ACT)}.items():
        q, k, v = (torch.randn(1, s, w, device=dev, dtype=torch.bfloat16) for _ in range(3))
        k, v = (torch.randn(1, cur, w, device=dev, dtype=torch.bfloat16) for _ in range(2))
        full = torch.ones(s, cur, dtype=torch.bool, device=dev)
        row = {}
        with torch.no_grad():
            dummy.attn_merge = False
            row["none_old"] = timed(lambda: FullModel._attend(dummy, q, k, v, full, None, 0), reps)
            dummy.attn_merge = True
            row["none_fast"] = timed(lambda: FullModel._attend(dummy, q, k, v, None, None, 0), reps)
            for n in frames:
                if n == 0:
                    continue
                hk, hv = (torch.randn(1, n * TPF, w, device=dev, dtype=torch.bfloat16) for _ in range(2))
                valid = torch.ones(1, n * TPF, dtype=torch.bool, device=dev)
                dummy.attn_merge = False
                old = timed(lambda: FullModel._attend(dummy, q, k, v, full, History([hk], [hv], valid), 0), reps)
                dummy.attn_merge = True
                hist = History([hk], [hv], valid)
                new = timed(lambda: FullModel._attend(dummy, q, k, v, None, hist, 0), reps)
                ref = FullModel._attend(types.SimpleNamespace(**{**vars(dummy), "attn_merge": False}), q, k, v, full,
                                        History([hk], [hv], valid), 0).float()
                got = FullModel._attend(dummy, q, k, v, None, History([hk], [hv], valid), 0).float()
                row[f"frames_{n}"] = {"old": old, "merged": new, "max_abs_diff_bf16": float((ref - got).abs().max()),
                                      "ref_abs_max": float(ref.abs().max())}
        res[call] = {"queries": s, "current_keys": cur, **row}
    return res


def part_b(frames, reps, dev, arch, base, steps):
    torch.manual_seed(0)
    model = FullModel.from_release(arch, base, "ar")
    model.requires_grad_(False)
    model.to(device=dev, dtype=torch.bfloat16).eval()              # as online.load_export
    model.compute_dtype = None
    with torch.no_grad():
        model.hist_gate.copy_(0.05 * torch.randn_like(model.hist_gate))
    text_len = int(os.environ.get("MWAM_BENCH_TEXT_LEN", "512"))
    text = torch.zeros(1, text_len, model.proprio_encoder.out_features, device=dev, dtype=torch.bfloat16)
    proprio = torch.zeros(1, model.proprio_encoder.in_features, device=dev)
    latent = torch.randn(1, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
    noise = torch.randn(1, ACT, model.action.action_encoder.in_features if hasattr(model.action, "action_encoder")
                        else 14, device=dev)
    batch = {"latent": latent, "text": text, "proprio": proprio}
    out = {"params_b": round(sum(p.numel() for p in model.parameters()) / 1e9, 3), "denoise_steps": steps,
           "text_len": text_len}
    with torch.no_grad():
        one = torch.randn(1, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
        out["prefill_one_frame"] = timed(lambda: model.prefill_frames(one, text, proprio), reps)
        for n in frames:
            row = {}
            hist = None
            if n:
                lat = torch.randn(n, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
                row["prefill_all_frames_from_scratch"] = timed(
                    lambda: model.prefill_frames(lat, text.expand(n, -1, -1), proprio.expand(n, -1)), max(5, reps // 3))
                keys, values = model.prefill_frames(lat, text.expand(n, -1, -1), proprio.expand(n, -1))
                t = keys[0].shape[1]                                     # tokens per frame (part A assumes 120)
                out["tokens_per_frame"] = t
                pos = -torch.arange(1, n + 1, device=dev, dtype=torch.float32)[None]
                ks = [rerotate(kl.reshape(1, n, t, -1), pos, model.num_heads).reshape(1, n * t, -1) for kl in keys]
                vs = [vl.reshape(1, n * t, -1) for vl in values]
                valid = torch.ones(1, n * t, dtype=torch.bool, device=dev)
            for path in ("old", "merged"):
                model.attn_merge = path == "merged"
                h = History(ks, vs, valid) if n else None
                row[path] = timed(lambda: model.sample(batch, noise, steps=steps, history=h), reps)
                torch.cuda.reset_peak_memory_stats()
                acts = model.sample(batch, noise, steps=steps, history=History(ks, vs, valid) if n else None)
                row[path]["peak_mem_gb"] = round(torch.cuda.max_memory_allocated() / 2 ** 30, 2)
                row[path + "_actions"] = acts
            row["max_abs_action_diff"] = float((row.pop("old_actions") - row.pop("merged_actions")).abs().max())
            out[f"frames_{n}"] = row
        model.attn_merge = False
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--frames", default="0,1,3,8,16,32")
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--steps", type=int, default=10)
    ap.add_argument("--arch", default="/workspace/FastWAM-memory2/configs/model/fastwam.yaml")
    ap.add_argument("--base", default="/workspace/FastWAM/resources/base/robotwin_uncond_3cam_384.pt")
    ap.add_argument("--skip-model", action="store_true")
    a = ap.parse_args()
    frames = [int(x) for x in a.frames.split(",")]
    dev = "cuda:0"
    torch.backends.cuda.enable_cudnn_sdp(False)                    # as training and online.load_export
    p = torch.cuda.get_device_properties(0)
    res = {"what": "12-15 E1 attention cost, old path vs exact merge (descriptive)", "gpu": p.name,
           "sms": p.multi_processor_count, "torch": torch.__version__, "cuda": torch.version.cuda,
           "time": time.strftime("%Y-%m-%d %H:%M:%S"), "frames": frames, "reps": a.reps}
    t0 = time.time()
    res["A_attention_call"] = part_a(frames, a.reps, dev)
    print("[bench] part A done", round(time.time() - t0), "s", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    if not a.skip_model:
        res["B_decision"] = part_b(frames, a.reps, dev, a.arch, a.base, a.steps)
        print("[bench] part B done", round(time.time() - t0), "s", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    for call in ("prefill", "denoise"):
        r = res["A_attention_call"][call]
        print(f"[bench] A {call}: none_old {r['none_old']['median_ms']} ms, none_fast {r['none_fast']['median_ms']} ms; "
              + "; ".join(f"{k}: old {v['old']['median_ms']} / merged {v['merged']['median_ms']}"
                          for k, v in r.items() if k.startswith("frames_")))
    if "B_decision" in res:
        for k, v in res["B_decision"].items():
            if k.startswith("frames_"):
                print(f"[bench] B {k}: decision old {v['old']['median_ms']} ms / merged {v['merged']['median_ms']} ms; "
                      f"actions diff {v['max_abs_action_diff']:.2e}")
    print(f"[bench] wrote {a.out}")


if __name__ == "__main__":
    main()
