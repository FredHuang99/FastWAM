"""12-19 (Opus; 8-GPU 5090 stage B): does the policy image run our policy-side pieces on this GPU? Inside the
mwam-policy image, one GPU, the repository mounted at /workspace/FastWAM-memory2, the resources at /workspace/FastWAM.
  1 torch / CUDA / the GPU (name, capability, memory) and a bf16 matmul (TFLOP/s, a sanity number only)
  2 the VAE, the T5 text encoder and its tokenizer -- at the paths eval_roots/robomme16_lite/IDENTITY.json names --
    load through the same loader the policy server uses
    (_load_registered_model; it identifies each file by its hash, so a wrong or truncated file fails here)
  3 one goal string through T5 on the GPU (memory_s1.encode_text, the training call) and one 224 x 448 frame through
    the eager single-frame VAE (memory_s1.encode_latent), with times and peak memory
  4 the LIBERO base checkpoint opens (torch.load on the CPU, mmap) and its tensors are counted
Prints one JSON line at the end ([env-check] RESULT {...}); exit 0 only if every step ran.
  /opt/mwam/bin/python scripts/robomme/policy_env_check.py
"""
import json
import sys
import time
import traceback
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
RES = Path("/workspace/FastWAM/resources")
# the paths the 16-task evaluation root names (the H100 / H200 / A40 layout; stage B links them on the 5090)
PATHS = json.loads((Path(__file__).resolve().parent / "eval_roots/robomme16_lite/IDENTITY.json").read_text())["config"]["paths"]
OUT = {}


def step(name, fn):
    t = time.time()
    try:
        OUT[name] = fn()
        OUT[name + "_s"] = round(time.time() - t, 1)
        print(f"[env-check] {name}: ok ({OUT[name + '_s']} s) {OUT[name]}", flush=True)
        return True
    except Exception as e:  # noqa: BLE001
        OUT[name] = f"FAILED {type(e).__name__}: {e}"
        print(f"[env-check] {name}: FAILED", flush=True)
        traceback.print_exc()
        return False


def gpu():
    p = torch.cuda.get_device_properties(0)
    a = torch.randn(8192, 8192, device="cuda", dtype=torch.bfloat16)
    torch.cuda.synchronize()
    t = time.time()
    for _ in range(20):
        a @ a
    torch.cuda.synchronize()
    return {"torch": torch.__version__, "cuda": torch.version.cuda, "gpu": p.name, "capability": list(torch.cuda.get_device_capability(0)),
            "memory_gb": round(p.total_memory / 2**30, 1), "bf16_tflops": round(20 * 2 * 8192 ** 3 / (time.time() - t) / 1e12, 1)}


def load():
    from fastwam.models.wan22.helpers.loader import _load_registered_model
    from fastwam.models.wan22.wan_video_text_encoder import HuggingfaceTokenizer
    g = globals()
    g["vae"] = _load_registered_model(PATHS["vae"], "wan_video_vae", torch.bfloat16, "cuda").eval()
    g["t5"] = _load_registered_model(PATHS["t5"], "wan_video_text_encoder", torch.bfloat16, "cuda").eval()
    g["tok"] = HuggingfaceTokenizer(PATHS["tokenizer"], seq_len=128, clean="whitespace", local_files_only=True)
    return {"vae": type(vae).__name__, "t5": type(t5).__name__, "gpu_gb": round(torch.cuda.memory_allocated() / 2**30, 1)}


def run():
    from fastwam.memory_s1.model import encode_latent, encode_text
    torch.cuda.reset_peak_memory_stats()
    with torch.no_grad():
        f, valid = encode_text(t5, tok, "pick up the red cube three times", "cuda")
        z = encode_latent(vae, torch.zeros(1, 3, 224, 448, device="cuda"))
    torch.cuda.synchronize()
    return {"text": list(f.shape), "tokens": int(valid.sum()), "latent": list(z.shape), "finite": bool(torch.isfinite(z).all()),
            "peak_gb": round(torch.cuda.max_memory_allocated() / 2**30, 1)}


def base():
    sd = torch.load(RES / "base/libero_optional_idm_2cam224.pt", map_location="cpu", weights_only=False, mmap=True)
    sd = sd.get("model", sd.get("state_dict", sd)) if isinstance(sd, dict) else sd
    n = sum(v.numel() for v in sd.values() if torch.is_tensor(v)) if isinstance(sd, dict) else -1
    return {"entries": len(sd) if isinstance(sd, dict) else -1, "parameters_b": round(n / 1e9, 2)}


ok = step("gpu", gpu)
ok = step("load", load) and ok
ok = ok and step("encode", run)
ok = step("base", base) and ok
print("[env-check] RESULT " + json.dumps({"ok": ok, **OUT}, default=str), flush=True)
sys.exit(0 if ok else 1)
