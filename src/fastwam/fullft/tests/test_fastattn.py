"""12-15 E1: the exact merge (fastattn.py) equals the old gated mixture of FullModel._attend."""
import types

import torch

from fastwam.fullft.fastattn import attention_lse, merged_attend
from fastwam.fullft.model import FullModel, History


def released_mask(video: int, action: int, tpf: int) -> torch.Tensor:
    return FullModel.base_mask(video, action, tpf, "cpu")


def old_formula(qh, kh, vh, mask, hk, hv, valid, g):
    """The old path written out in float64: base and the joint softmax over [history; current]."""
    c = qh.shape[-1] ** -0.5
    sb = (qh @ kh.transpose(-1, -2)) * c
    sb = sb.masked_fill(~mask[None, None], float("-inf"))
    base = torch.softmax(sb, -1) @ vh
    sh = (qh @ hk.transpose(-1, -2)) * c
    sh = sh.masked_fill(~valid[:, None, None, :], float("-inf"))
    mixed = torch.softmax(torch.cat((sh, sb), -1), -1) @ torch.cat((hv, vh), -2)
    return base + g.view(1, -1, 1, 1) * (mixed - base)


def test_merge_is_exact_float64():
    torch.manual_seed(0)
    b, h, d, tpf, video, action, k = 3, 4, 16, 6, 18, 5, 12
    s = video + action
    qh, kh, vh = (torch.randn(b, h, s, d, dtype=torch.float64) for _ in range(3))
    hk, hv = (torch.randn(b, h, k, d, dtype=torch.float64) for _ in range(2))
    valid = torch.ones(b, k, dtype=torch.bool)
    valid[1, 6:] = False                       # partly valid
    valid[2] = False                           # no history at all
    mask = released_mask(video, action, tpf)
    g = torch.randn(h, dtype=torch.float64)
    want = old_formula(qh, kh, vh, mask, hk, hv, valid, g)
    got = merged_attend(qh, kh, vh, mask, hk, hv, valid, g, backend="math")
    assert (got - want).abs().max().item() < 1e-12
    base, _ = attention_lse(qh, kh, vh, mask=mask, backend="math")
    assert torch.equal(got[2], base[2])        # a row without history is the base attention


def test_single_sample_drops_invalid_keys():
    torch.manual_seed(1)
    h, d, s, k = 2, 8, 7, 9
    qh, kh, vh = (torch.randn(1, h, s, d, dtype=torch.float64) for _ in range(3))
    hk, hv = (torch.randn(1, h, k, d, dtype=torch.float64) for _ in range(2))
    valid = torch.tensor([[True] * 4 + [False] * 5])
    g = torch.tensor([0.3, -0.7], dtype=torch.float64)
    full = torch.ones(s, s, dtype=torch.bool)
    want = old_formula(qh, kh, vh, full, hk, hv, valid, g)
    got = merged_attend(qh, kh, vh, None, hk, hv, valid, g, backend="math")
    assert (got - want).abs().max().item() < 1e-12


def test_model_attend_old_vs_merged():
    """FullModel._attend itself: the old path (attn_merge False) and the merged one agree in float32."""
    torch.manual_seed(2)
    layers, heads, d, b, video, action, tpf, k = 2, 4, 8, 2, 12, 4, 4, 8
    w = heads * d
    dummy = types.SimpleNamespace(num_heads=heads, hist_gate=torch.randn(layers, heads), attn_merge=False)
    q, kk, v = (torch.randn(b, video + action, w) for _ in range(3))
    hist = History([torch.randn(b, k, w) for _ in range(layers)], [torch.randn(b, k, w) for _ in range(layers)],
                   torch.tensor([[True] * k, [True] * 3 + [False] * (k - 3)]))
    mask = released_mask(video, action, tpf)
    with torch.no_grad():
        old = FullModel._attend(dummy, q, kk, v, mask, hist, 1)
        dummy.attn_merge = True
        new = FullModel._attend(dummy, q, kk, v, mask, hist, 1)
        full = torch.ones(video + action, video + action, dtype=torch.bool)
        dummy.attn_merge = False
        old_full = FullModel._attend(dummy, q, kk, v, full, hist, 0)
        dummy.attn_merge = True
        new_none = FullModel._attend(dummy, q, kk, v, None, History(hist.keys, hist.values, hist.valid), 0)
    assert (old - new).abs().max().item() < 1e-5
    assert (old_full - new_none).abs().max().item() < 1e-5
