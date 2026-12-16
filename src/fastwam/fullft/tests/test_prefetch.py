"""12-17 W-04 (batched prefill for serving speed): decide_encoded with prefetch_next gives the same chunks as without
it, the frames it prefills for later decisions equal prefill_frames, and in the steady state a decision runs no
separate history prefill. Tiny random models on CPU (float32), as the other fullft tests."""
from __future__ import annotations

import torch

from fastwam.fullft.data import ledger_tensor
from fastwam.fullft.history import HistoryRule, ledger_entries
from fastwam.fullft.online import FrameCache, decide_encoded
from fastwam.fullft.tests.test_fullft import TEXT, _model

EVENTS = [{"frame": 10, "arm": 0, "kind": "close", "confirmed": 12}, {"frame": 22, "arm": 1, "kind": "open", "confirmed": 24},
          {"frame": 35, "arm": 0, "kind": "bottom", "confirmed": 38}]


def _encoded(n=200, seed=5):
    g = torch.Generator().manual_seed(seed)
    return {i: (torch.randn(48, 1, 8, 6, generator=g), torch.randn(14, generator=g)) for i in range(n)}


class Counting:
    """Counts model.prefill_frames calls (the separate history prefill)."""

    def __init__(self, m):
        self.m, self.calls, self.orig = m, 0, m.prefill_frames

        def wrapped(*a, **k):
            self.calls += 1
            return self.orig(*a, **k)
        m.prefill_frames = wrapped


def _run(m, rule, encoded, text, currents, stride, prefetch, ledger_fn=None, seed=11):
    g = torch.Generator().manual_seed(seed)
    cache = FrameCache()
    outs = []
    for current in currents:
        noise = torch.randn(1, 32, 14, generator=g)
        ledger = ledger_fn(current) if ledger_fn else None
        out = decide_encoded(m, rule, cache, encoded, current, text, noise, 3, [], ledger,
                             prefetch_next=(current + stride) if prefetch else None)
        outs.append(out)
    return outs, cache


def test_prefetch_same_chunks_ar():
    m = _model("ar")
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
    encoded = _encoded()
    text = torch.randn(1, 5, TEXT, generator=torch.Generator().manual_seed(3))
    rule = HistoryRule("ar")
    currents = list(range(8, 120, 8))
    ref, _ = _run(m, rule, encoded, text, currents, 8, False)
    cnt = Counting(m)
    got, cache = _run(m, rule, encoded, text, currents, 8, True)
    for a, b in zip(ref, got):
        assert a["ids"] == b["ids"]
        assert torch.allclose(a["normalised"], b["normalised"], atol=1e-5), (a["ids"], (a["normalised"] - b["normalised"]).abs().max())
    # steady state (current >= 48: t-16 and t-32 exist): one frame prefetched per decision and, after a warm-up
    # decision, no separate history prefill at all
    steady = [o for c, o in zip(currents, got) if c >= 48]
    assert all(len(o["prefetched"]) == 1 for o in steady)
    cache2, g = FrameCache(), torch.Generator().manual_seed(12)
    for i, current in enumerate(range(48, 160, 8)):
        before = cnt.calls
        decide_encoded(m, rule, cache2, encoded, current, text, torch.randn(1, 32, 14, generator=g), 3,
                       prefetch_next=current + 8)
        if i >= 2:
            assert cnt.calls == before, current
    m.prefill_frames = cnt.orig


def test_prefetched_frames_equal_prefill_frames():
    m = _model("ar")
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
    encoded = _encoded()
    text = torch.randn(1, 5, TEXT, generator=torch.Generator().manual_seed(4))
    rule = HistoryRule("ar")
    _, cache = _run(m, rule, encoded, text, [64, 72, 80], 8, True)
    for i, (ks, vs) in cache.kv.items():
        k, v = m.prefill_frames(encoded[i][0][None], text, encoded[i][1][None])
        for l in range(m.num_layers):
            assert torch.allclose(ks[l], k[l][0], atol=1e-5) and torch.allclose(vs[l], v[l][0], atol=1e-5)


def test_prefetch_same_chunks_arprop_ledger():
    m = _model("arprop", event_slots=4)
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
        m.ledger.weight.normal_(0, 0.3)
    encoded = _encoded(seed=7)
    g = torch.Generator().manual_seed(9)
    text = torch.cat((torch.randn(1, 2, TEXT, generator=g), torch.zeros(1, 4, TEXT)), 1)
    rule = HistoryRule("arprop", event_max=4, lag=4)

    def ledger_fn(current):
        return ledger_tensor(rule, ledger_entries(rule, current, EVENTS), lambda f: encoded[f][1])
    currents = list(range(24, 104, 8))
    ref, _ = _run(m, rule, encoded, text, currents, 8, False, ledger_fn)
    got, _ = _run(m, rule, encoded, text, currents, 8, True, ledger_fn)
    for a, b in zip(ref, got):
        assert torch.allclose(a["normalised"], b["normalised"], atol=1e-5)


def test_wrong_stride_guess_is_harmless():
    m = _model("ar")
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
    encoded = _encoded()
    text = torch.randn(1, 5, TEXT, generator=torch.Generator().manual_seed(6))
    rule = HistoryRule("ar")
    currents = [40, 52, 60, 77, 85]                     # irregular strides; the guess is always +8
    ref, _ = _run(m, rule, encoded, text, currents, 8, False)
    got, _ = _run(m, rule, encoded, text, currents, 8, True)
    for a, b in zip(ref, got):
        assert torch.allclose(a["normalised"], b["normalised"], atol=1e-5)


def test_default_path_unchanged_without_prefetch():
    m = _model("ar")
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
    encoded = _encoded()
    text = torch.randn(1, 5, TEXT, generator=torch.Generator().manual_seed(8))
    rule = HistoryRule("ar")
    a, _ = _run(m, rule, encoded, text, [40, 48], 8, False)
    assert all("prefetched" not in o for o in a)
