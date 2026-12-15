#!/usr/bin/env python3
"""12-15 (Opus; paper skeleton v1.3 H-19, user 18:36 "测速补跑"): E1 again at the text length training and serving
actually use, plus what E1 did not measure. Descriptive (no verdict). Run on the new H200 as a script run
(scripts/gaas/script/attn_bench2) -> outputs/fullft/ATTN_BENCH2_h200n.json.

Reading, registered before the run (H-19, verbatim): "给出实际长度版的同一张表，只描述。如果'带记忆多出的比例'和 16.5%
差 3 个点以上，C.2、E-35 和提纲里的数跟着改" -- i.e. the table of C.2 at the real length; if the share memory adds
(decision with 3 frames over the decision without history, old path, 10 steps) differs from +16.5 % by more than
3 points, the paper's efficiency numbers are replaced by these.

(1) text length: E1 used 512 zero text tokens. Code and configs say 128 (configs/model/fastwam.yaml tokenizer_max_len
    128; the dense caches' text embeds are written as *.t5_len128.*; online.py / robomme_policy.py tokenise with
    seq_len=128). Checked again here on this machine: the first dense cache episode found under /workspace (its
    "text" tensor's length and how many of its rows are non-zero) -> that length is used; none found -> the
    configs' tokenizer_max_len. Then attn_bench.part_b (the same table as E1: 0 / 1 / 3 / 8 / 16 / 32 frames, old
    and merged path, prefill from scratch, peak memory) at that length.
(2) 5 denoising steps (MemE-WAM reports its 244 ms at 5 steps): one decision, old path, 0 and 3 frames.
(3) batched prefill: a decision also prefills one new history frame (frame t-16 is new every decision; t-32 and the
    first frame are cached). Measured: that prefill alone (1 frame) and 2 frames in one call; the current frame's
    prefill with a 3-frame history at batch 1 and batch 2 (the second row = the cost of putting the new history
    frame into the same call -- an upper bound, since that row would not need the history); and a whole decision
    followed by the separate one-frame prefill (what serving costs today without batching).
(4) breakdown of one decision (old path, 10 steps; 0 and 3 frames): the current frame's prefill, one denoising step
    (FullModel.velocity), the rest = decision - prefill - 10 x step; per step and per prefill the number of aten ops
    and CUDA kernels launched, and the summed kernel time against the wall time (how busy the GPU is: C.2's
    inference "time goes to small fixed per-op costs" becomes a measurement).
  PYTHONPATH=src python scripts/fullft/attn_bench2.py --out outputs/fullft/ATTN_BENCH2_h200n.json
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import time
from pathlib import Path

import torch
import yaml

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("attn_bench", HERE / "attn_bench.py")
ab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ab)
FullModel, History, rerotate, timed, ACT = ab.FullModel, ab.History, ab.rerotate, ab.timed, ab.ACT

ROOTS = ["/workspace/FastWAM/outputs", "/workspace/FastWAM-memory2/outputs", "/workspace/FastWAM-memory2/outputs/memory_v2"]


def probe_text_len(arch: str) -> dict:
    """The text length of the first dense cache episode found (RECORDS.json + cache/<id>/encodings.pt)."""
    out = {"configs_tokenizer_max_len": int(yaml.safe_load(Path(arch).read_text()).get("tokenizer_max_len", 0))}
    for root in ROOTS:
        for rec in sorted(glob.glob(f"{root}/*/RECORDS.json"))[:40]:
            try:
                rows = json.loads(Path(rec).read_text())
                eid = rows[0]["episode_id"]
                f = Path(rec).parent / "cache" / eid.replace("/", "_") / "encodings.pt"
                if not f.is_file():
                    continue
                e = torch.load(f, map_location="cpu", weights_only=True, mmap=True)
                t = e["text"]
                nz = int((t.float().abs().sum(-1) != 0).sum())
                out.update({"cache_file": str(f), "cache_text_shape": list(t.shape), "cache_text_nonzero_rows": nz})
                return out
            except Exception as ex:                                  # a half-written cache: try the next one
                out.setdefault("skipped", []).append(f"{rec}: {type(ex).__name__}")
    out["cache_file"] = None
    return out


def load(arch, base, dev):
    torch.manual_seed(0)
    model = FullModel.from_release(arch, base, "ar")
    model.requires_grad_(False)
    model.to(device=dev, dtype=torch.bfloat16).eval()
    model.compute_dtype = None
    with torch.no_grad():
        model.hist_gate.copy_(0.05 * torch.randn_like(model.hist_gate))
    model.attn_merge = False
    return model


def inputs(model, dev, text_len, b=1):
    text = torch.zeros(b, text_len, model.proprio_encoder.out_features, device=dev, dtype=torch.bfloat16)
    proprio = torch.zeros(b, model.proprio_encoder.in_features, device=dev)
    latent = torch.randn(1, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16).expand(b, -1, -1, -1, -1).contiguous()
    nd = model.action.action_encoder.in_features if hasattr(model.action, "action_encoder") else 14
    noise = torch.randn(1, ACT, nd, device=dev).expand(b, -1, -1).contiguous()
    return {"latent": latent, "text": text, "proprio": proprio}, noise


def history(model, dev, text_len, n, b=1):
    if not n:
        return None
    text = torch.zeros(n, text_len, model.proprio_encoder.out_features, device=dev, dtype=torch.bfloat16)
    lat = torch.randn(n, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
    keys, values = model.prefill_frames(lat, text, torch.zeros(n, model.proprio_encoder.in_features, device=dev))
    t = keys[0].shape[1]
    pos = -torch.arange(1, n + 1, device=dev, dtype=torch.float32)[None]
    ks = [rerotate(k.reshape(1, n, t, -1), pos, model.num_heads).reshape(1, n * t, -1).repeat(b, 1, 1) for k in keys]
    vs = [v.reshape(1, n * t, -1).repeat(b, 1, 1) for v in values]
    return History(ks, vs, torch.ones(b, n * t, dtype=torch.bool, device=dev))


def profile(fn) -> dict:
    """aten ops and CUDA kernels launched by one call of fn, their summed kernel time, and the wall time."""
    from torch.profiler import ProfilerActivity, profile as prof
    fn()
    torch.cuda.synchronize()
    with prof(activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA]) as p:
        a, b = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
        a.record()
        fn()
        b.record()
        torch.cuda.synchronize()
    wall = a.elapsed_time(b)
    aten, kernels, ktime = 0, 0, 0.0
    for e in p.events():
        dt = str(getattr(e, "device_type", ""))
        if dt.endswith("CUDA"):                                      # kernels, memcpy / memset on the GPU
            kernels += 1
            ktime += e.time_range.elapsed_us() / 1000.0
        elif e.name.startswith("aten::") and getattr(e, "cpu_parent", None) is None:
            aten += 1                                                # top-level aten ops only
    return {"wall_ms_profiled": round(wall, 3), "top_level_aten_ops": aten, "cuda_kernels": kernels,
            "kernel_time_ms": round(ktime, 3), "gpu_busy_share": round(ktime / wall, 3) if wall else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--frames", default="0,1,3,8,16,32")
    ap.add_argument("--arch", default="/workspace/FastWAM-memory2/configs/model/fastwam.yaml")
    ap.add_argument("--base", default="/workspace/FastWAM/resources/base/robotwin_uncond_3cam_384.pt")
    a = ap.parse_args()
    dev = "cuda:0"
    torch.backends.cuda.enable_cudnn_sdp(False)                    # as training and online.load_export
    p = torch.cuda.get_device_properties(0)
    res = {"what": "12-15 H-19: E1 at the real text length + 5 steps + batched prefill + breakdown (descriptive)",
           "reading": "H-19 (registered): the same table at the real length, described; if the share memory adds "
                      "differs from +16.5 % by more than 3 points, C.2 / E-35 / the outline take these numbers",
           "gpu": p.name, "torch": torch.__version__, "cuda": torch.version.cuda,
           "time": time.strftime("%Y-%m-%d %H:%M:%S"), "reps": a.reps}
    t0 = time.time()
    res["text_probe"] = probe_text_len(a.arch)
    tp = res["text_probe"]
    L = tp["cache_text_shape"][0] if tp.get("cache_file") else tp["configs_tokenizer_max_len"]
    res["text_len_used"] = L
    print(f"[bench2] text length {L} ({tp.get('cache_file') or 'configs'})", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")

    # (1) the E1 table at the real length
    os.environ["MWAM_BENCH_TEXT_LEN"] = str(L)
    frames = [int(x) for x in a.frames.split(",")]
    res["B_decision_real_len"] = ab.part_b(frames, a.reps, dev, a.arch, a.base, 10)
    b = res["B_decision_real_len"]
    base0 = b["frames_0"]["old"]["median_ms"]
    res["memory_share"] = {f"frames_{n}": round(100 * (b[f"frames_{n}"]["old"]["median_ms"] / base0 - 1), 2)
                           for n in frames if n}
    res["memory_share_3_vs_E1"] = round(res["memory_share"]["frames_3"] - 16.5, 2)
    print(f"[bench2] (1) done {round(time.time() - t0)} s; +{res['memory_share']['frames_3']} % at 3 frames", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    torch.cuda.empty_cache()

    model = load(a.arch, a.base, dev)
    with torch.no_grad():
        batch, noise = inputs(model, dev, L)
        h3 = history(model, dev, L, 3)
        # (2) 5 denoising steps
        five = {}
        for n, h in ((0, None), (3, h3)):
            five[f"frames_{n}"] = timed(lambda: model.sample(batch, noise, steps=5, history=h), a.reps)
        five["share_3"] = round(100 * (five["frames_3"]["median_ms"] / five["frames_0"]["median_ms"] - 1), 2)
        res["C_five_steps"] = five
        print(f"[bench2] (2) done {round(time.time() - t0)} s", flush=True)

        # (3) batched prefill
        text1 = batch["text"]
        one = torch.randn(1, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
        two = torch.randn(2, 48, 1, 24, 20, device=dev, dtype=torch.bfloat16)
        pz = torch.zeros(2, model.proprio_encoder.in_features, device=dev)
        d = {"history_frame_prefill_1": timed(lambda: model.prefill_frames(one, text1, pz[:1]), a.reps),
             "history_frame_prefill_2_in_one_call": timed(lambda: model.prefill_frames(two, text1.expand(2, -1, -1), pz),
                                                          a.reps)}
        batch2, _ = inputs(model, dev, L, b=2)
        h3b = history(model, dev, L, 3, b=2)
        d["current_prefill_3frames_batch1"] = timed(lambda: model.prefill_current(batch, h3), a.reps)
        d["current_prefill_3frames_batch2"] = timed(lambda: model.prefill_current(batch2, h3b), a.reps)

        def serve_today():
            model.sample(batch, noise, steps=10, history=h3)
            model.prefill_frames(one, text1, pz[:1])
        d["decision_3frames_plus_separate_new_frame_prefill"] = timed(serve_today, a.reps)
        d["decision_3frames"] = timed(lambda: model.sample(batch, noise, steps=10, history=h3), a.reps)
        d["added_by_second_row_ms"] = round(d["current_prefill_3frames_batch2"]["median_ms"]
                                            - d["current_prefill_3frames_batch1"]["median_ms"], 3)
        res["D_batched_prefill"] = d
        print(f"[bench2] (3) done {round(time.time() - t0)} s", flush=True)
        del batch2, h3b
        torch.cuda.empty_cache()

        # (4) breakdown and op counts
        e = {}
        for n, h in ((0, None), (3, h3)):
            keys, values, shared = model.prefill_current(batch, h)
            act = noise.to(shared[0].dtype).clone()                   # as FullModel.sample
            ts, _ = model.action_scheduler.build_inference_schedule(10, noise.device, act.dtype)
            row = {"decision": timed(lambda: model.sample(batch, noise, steps=10, history=h), a.reps),
                   "prefill_current": timed(lambda: model.prefill_current(batch, h), a.reps),
                   "one_step": timed(lambda: model.velocity(act, ts[0].expand(1), (keys, values), shared, h), a.reps)}
            row["rest_ms"] = round(row["decision"]["median_ms"] - row["prefill_current"]["median_ms"]
                                   - 10 * row["one_step"]["median_ms"], 3)
            row["prof_one_step"] = profile(lambda: model.velocity(act, ts[0].expand(1), (keys, values), shared, h))
            row["prof_prefill_current"] = profile(lambda: model.prefill_current(batch, h))
            e[f"frames_{n}"] = row
        res["E_breakdown"] = e
        print(f"[bench2] (4) done {round(time.time() - t0)} s", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    for n in frames:
        r = b[f"frames_{n}"]
        print(f"[bench2] L={L} frames {n}: decision old {r['old']['median_ms']} ms / merged {r['merged']['median_ms']} ms"
              + (f" (+{res['memory_share'][f'frames_{n}']} %)" if n else ""))
    print(f"[bench2] 5 steps: {five['frames_0']['median_ms']} / {five['frames_3']['median_ms']} ms (+{five['share_3']} %)")
    print(f"[bench2] batched prefill: {json.dumps({k: (v['median_ms'] if isinstance(v, dict) else v) for k, v in d.items()})}")
    for k, v in e.items():
        print(f"[bench2] {k}: decision {v['decision']['median_ms']}, prefill {v['prefill_current']['median_ms']}, step "
              f"{v['one_step']['median_ms']}, rest {v['rest_ms']} ms; step kernels {v['prof_one_step']['cuda_kernels']}, "
              f"GPU busy {v['prof_one_step']['gpu_busy_share']}")
    print(f"[bench2] wrote {a.out} in {round(time.time() - t0)} s")


if __name__ == "__main__":
    main()
