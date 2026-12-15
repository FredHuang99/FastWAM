"""The gated history attention without attending the current keys twice (12-15, Opus; paper prep E1).

FullModel._attend (unchanged, the trained models' path) computes per layer l and head n
    base  = softmax(q K_b^T * c + M_b) V_b                           current keys (clip / action), released mask M_b
    mixed = softmax(q [K_h; K_b]^T * c + [M_h, M_b]) [V_h; V_b]      history keys in front, M_h = key validity only
    o     = base + g_ln * (mixed - base)
Both softmaxes share the current keys, and the mask is separable (M_h does not depend on the query and M_b does not
depend on the history). With each row's log-sum-exp over the current keys (lse_b) and over the history keys (lse_h),
and hist = softmax(q K_h^T * c + M_h) V_h,
    mixed = (exp(lse_b) * base + exp(lse_h) * hist) / (exp(lse_b) + exp(lse_h)) = base + w * (hist - base),
    w     = sigmoid(lse_h - lse_b),
so
    o = base + g_ln * w * (hist - base)                                                  (exact; no new parameter)
The current keys are attended once instead of twice, and neither part needs the materialised additive mask that the
old path builds (which keeps PyTorch off its fastest kernel). A row that sees no valid history key has lse_h = -inf,
w = 0, o = base (the old path's finite floor gives the same up to exp(-3e38)). Nothing is retrained: same weights,
same function; only floating-point rounding differs (tests/test_fastattn.py: float64 exact to 1e-12, bf16 within the
old path's own rounding).

attention_lse(q, k, v, mask, key_valid, backend) returns (out, lse):
  "flash"  torch.ops.aten._scaled_dot_product_flash_attention (CUDA, fp16 / bf16, no mask, every key valid): the
           kernel already returns the row log-sum-exp it uses internally;
  "math"   explicit scores in float32 (any mask; CPU and the reference of the tests);
  "auto"   flash when it applies, else math.
FullModel uses this only when model.attn_merge is True and no gradient is taken (inference); training is untouched.
"""
from __future__ import annotations

from typing import Optional, Tuple

import torch


def _math(q, k, v, mask: Optional[torch.Tensor], key_valid: Optional[torch.Tensor]) -> Tuple[torch.Tensor, torch.Tensor]:
    """q [B, H, S, D], k / v [B, H, K, D]; mask [S, K] bool; key_valid [B, K] bool -> out (q.dtype), lse float32."""
    acc = torch.float64 if q.dtype == torch.float64 else torch.float32
    scores = torch.matmul(q.to(acc), k.to(acc).transpose(-1, -2)) * (q.shape[-1] ** -0.5)
    allowed = None
    if mask is not None:
        allowed = mask[None, None]
    if key_valid is not None:
        kv = key_valid[:, None, None, :]
        allowed = kv if allowed is None else (allowed & kv)
    if allowed is not None:
        scores = scores.masked_fill(~allowed, float("-inf"))
    lse = torch.logsumexp(scores, dim=-1)                                         # -inf where a row sees nothing
    p = torch.exp(scores - lse.unsqueeze(-1).masked_fill(torch.isinf(lse).unsqueeze(-1), 0.0))
    out = torch.matmul(p, v.to(acc))
    return out.to(q.dtype), lse.to(torch.float32 if acc == torch.float32 else acc)


def _flash_ok(q, mask, key_valid) -> bool:
    """The flash kernel applies: CUDA, half precision, no mask (None = every key), every key valid (None)."""
    return q.is_cuda and q.dtype in (torch.float16, torch.bfloat16) and q.shape[-1] <= 256 and mask is None \
        and key_valid is None


def attention_lse(q, k, v, mask: Optional[torch.Tensor] = None, key_valid: Optional[torch.Tensor] = None,
                  backend: str = "auto") -> Tuple[torch.Tensor, torch.Tensor]:
    """(out [B, H, S, D], lse [B, H, S]) of softmax(q k^T / sqrt(D) + mask) v; see the module docstring."""
    if backend == "flash" or (backend == "auto" and _flash_ok(q, mask, key_valid)):
        r = torch.ops.aten._scaled_dot_product_flash_attention(q, k, v, 0.0, False, False)
        return r[0], r[1].float()
    if backend not in ("auto", "math"):
        raise ValueError(f"backend {backend!r}")
    return _math(q, k, v, mask, key_valid)


def merged_attend(qh, kh, vh, mask: Optional[torch.Tensor], hk, hv, valid: torch.Tensor, g: torch.Tensor,
                  backend: str = "auto", valid_all: Optional[bool] = None,
                  valid_any: Optional[bool] = None) -> torch.Tensor:
    """The old _attend's gated mixture, exactly, from one pass over the current keys and one over the history keys.
    qh [B, H, S, D]; kh / vh [B, H, S', D] current; mask [S, S'] bool or None (= every key); hk / hv [B, H, K, D]
    history; valid [B, K] bool; g [H] -> [B, H, S, D]. valid_all / valid_any: the caller's cached host booleans
    (each would otherwise be one device sync per layer)."""
    base, lse_b = attention_lse(qh, kh, vh, mask=mask, backend=backend)
    valid_all = bool(valid.all()) if valid_all is None else valid_all
    valid_any = (valid_all or bool(valid.any())) if valid_any is None else valid_any
    if not valid_any:
        return base
    if qh.shape[0] == 1 and not valid_all:                         # one sample: drop the invalid keys (flash applies)
        keep = valid[0]
        hk, hv, valid, valid_all = hk[:, :, keep], hv[:, :, keep], valid[:, keep], True
    hist, lse_h = attention_lse(qh, hk, hv, key_valid=None if valid_all else valid, backend=backend)
    w = torch.sigmoid(lse_h - lse_b)                                               # [B, H, S] float32, 0 if no key
    scale = (g.view(1, -1, 1).to(w.dtype) * w).unsqueeze(-1)
    return (base.to(w.dtype) + scale * (hist.to(w.dtype) - base.to(w.dtype))).to(base.dtype)
