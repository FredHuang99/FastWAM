"""12-01 plan v23 card 42: history.entries_by_task (the record size per task in one model). Off = bit-identical
(slots = event_max, no mask key, the same tensors); on = each task keeps its own last N entries in its own last N slots,
the other slots masked (model.context adds nothing there, not even the encoder's bias)."""
import json

import pytest
import torch
from torch import nn

from fastwam.fullft.data import DenseEpisodes, Samples, collate, ledger_slot_mask, ledger_tensor, train_items
from fastwam.fullft.history import HistoryRule, ledger_entries
from fastwam.fullft.model import FullModel
from fastwam.fullft.tests.test_fullft import TEXT
from fastwam.fullft.tests.test_proprio_width import old_ledger_tensor

EVENTS = [{"frame": 3 * k + 2, "arm": k % 2, "kind": ("close", "open", "bottom", "top")[k % 4], "confirmed": 3 * k + 3}
          for k in range(15)]        # 15 events, frames 2..44


def _episodes(tmp_path, tasks=("put_back_block", "blocks_ranking_try")):
    root = tmp_path / "dense"
    records = []
    for k, task in enumerate(tasks):
        eid = f"{task}/episode_{k:07d}"
        n = 60
        folder = root / "cache" / eid.replace("/", "_")
        folder.mkdir(parents=True)
        g = torch.Generator().manual_seed(k)
        torch.save({"latent": torch.randn(n, 48, 1, 4, 4, generator=g), "video_latent": torch.randn(n, 48, 3, 4, 4, generator=g),
                    "video_valid": torch.ones(n, 9, dtype=torch.bool),
                    "text": torch.cat((torch.randn(3, TEXT, generator=g), torch.zeros(12, TEXT))),
                    "text_valid": torch.tensor([True] * 3 + [False] * 12),
                    "proprio": torch.arange(n, dtype=torch.float32)[:, None].repeat(1, 14),
                    "actions": torch.randn(n, 14, generator=g)}, folder / "encodings.pt")
        (folder / "COMPLETE.json").write_text("{}")
        records.append({"episode_id": eid, "task": task, "split": "train", "length": n})
    (root / "RECORDS.json").write_text(json.dumps(records))
    eps = DenseEpisodes([str(root)], list(tasks))
    return eps, train_items(eps), {r["episode_id"]: EVENTS for r in eps.records}


def test_rule_off_is_unchanged():
    r = HistoryRule("arprop", event_max=4, lag=4)
    assert r.entries_by_task == () and r.slots == 4 and r.event_slots == 4 and r.cap("anything") == 4
    assert r.ledger_features == HistoryRule("arprop", event_max=4, lag=4, ordinal=0).ledger_features
    ent = ledger_entries(r, 50, EVENTS)
    a, va = ledger_tensor(r, ent, lambda f: torch.full((14,), float(f)))
    b, vb = old_ledger_tensor(r, ent, lambda f: torch.full((14,), float(f)))
    assert torch.equal(a, b) and torch.equal(va, vb)


def test_samples_off_bit_identical(tmp_path):
    eps, items, events = _episodes(tmp_path)
    a = Samples(eps, items, HistoryRule("arprop", event_max=4, lag=4), events, "valid", augment=True, seed=17)
    b = Samples(eps, items, HistoryRule("arprop", event_max=4, lag=4, entries_by_task=()), events, "valid", augment=True, seed=17)
    for i in (0, 27, 50, 90):
        x, y = a[i], b[i]
        assert x.keys() == y.keys() and "ledger_slots" not in x
        for k in x:
            assert torch.equal(x[k], y[k]) if torch.is_tensor(x[k]) else x[k] == y[k], k


def test_rule_on_and_checks():
    r = HistoryRule("arprop", event_max=4, lag=4, entries_by_task=["blocks_ranking_try:9"])
    assert isinstance(r.entries_by_task, tuple)
    assert r.slots == 9 and r.event_slots == 9 and r.cap("blocks_ranking_try") == 9 and r.cap("put_back_block") == 4
    assert r.ledger_features == HistoryRule("arprop", event_max=9, lag=4).ledger_features
    for bad in (["x"], ["x:0"], ["x:3", "x:4"], ["x:a"]):
        with pytest.raises(ValueError):
            HistoryRule("arprop", event_max=4, entries_by_task=bad)
    with pytest.raises(ValueError):
        HistoryRule("ar", entries_by_task=["x:3"])


def test_samples_on_per_task(tmp_path):
    eps, items, events = _episodes(tmp_path)
    rule = HistoryRule("arprop", event_max=4, lag=4, entries_by_task=("blocks_ranking_try:9",))
    s = Samples(eps, items, rule, events, "valid", augment=False, seed=17)
    for i, (eid, a) in enumerate(items):
        x = s[i]
        task = eid.split("/")[0]
        cap = 9 if task == "blocks_ranking_try" else 4
        assert x["ledger"].shape[0] == 9 and x["ledger_slots"].tolist() == [False] * (9 - cap) + [True] * cap
        want = ledger_entries(HistoryRule("arprop", event_max=cap, lag=4), a, EVENTS)
        assert int(x["ledger_valid"].sum()) == len(want)
        assert not x["ledger_valid"][:9 - cap].any()              # nothing before the task's own slots
        single, sv = ledger_tensor(HistoryRule("arprop", event_max=cap, lag=4), want, lambda f: torch.full((14,), float(f)))
        # the same entries in the same order and ranks; only the slot offset and the rank one-hot width differ
        own = x["ledger"][9 - cap:][:, :14]
        assert torch.equal(own, single[:, :14]) and torch.equal(x["ledger_valid"][9 - cap:], sv)
    b = collate([s[0], s[len(s) - 1]])
    assert b["ledger_slots"].shape == (2, 9)


def test_context_mask_drops_the_bias_outside_the_task_slots():
    torch.manual_seed(0)
    m = FullModel.__new__(FullModel)
    nn.Module.__init__(m)
    F, D, S = 30, 8, 6
    m.ledger = nn.Linear(F, D)
    nn.init.normal_(m.ledger.bias)                    # a trained (non-zero) bias
    m.proprio_encoder = nn.Linear(14, D)
    m.extra = None
    text, proprio = torch.zeros(2, 10, D), torch.zeros(2, 14)
    led = torch.zeros(2, S, F)
    c0, _ = m.context(text, proprio, None, led)                              # as before: bias everywhere
    mask = torch.tensor([[False] * 2 + [True] * 4, [True] * 6])
    c1, _ = m.context(text, proprio, None, led, mask)
    assert torch.equal(c0[1], c1[1])                                          # full mask = unchanged
    assert torch.equal(c1[0, 4:6], torch.zeros(2, D))                         # masked slots add nothing
    assert torch.equal(c1[0, 6:10], c0[0, 6:10])
    assert torch.equal(ledger_slot_mask(HistoryRule("arprop", event_max=4, entries_by_task=("t:6",)), 4), mask[0])


def test_session_decide_per_task(tmp_path):
    """Online (FullSession.decide) with entries_by_task: the episode's task size picks the entries, their slots and the
    mask; equals decide_encoded on the same (features, valid, mask); the text check uses the task's size."""
    import sys
    import types
    import numpy as np
    try:
        import h5py  # noqa: F401
    except ImportError:
        sys.modules["h5py"] = types.ModuleType("h5py")
    from fastwam.fullft.events import detect
    from fastwam.fullft.online import FrameCache, FullSession, decide_encoded
    from fastwam.fullft.tests.test_fullft import _model
    from fastwam.memory_s1.common import seed_for
    from fastwam.memory_s1.sim_bridge import diagnostic_action_noise
    rule = HistoryRule("arprop", event_max=4, lag=4, entries_by_task=("blocks_ranking_try:6",))
    m = _model("arprop", event_slots=rule.event_slots, ledger_features=rule.ledger_features)
    with torch.no_grad():
        m.hist_gate.fill_(0.5)
        m.ledger.weight.normal_(0, 0.3)
        m.ledger.bias.normal_(0, 0.3)                  # a non-zero bias: the mask must keep it off the real text
    g = torch.Generator().manual_seed(3)
    lat = {i: torch.randn(48, 1, 8, 6, generator=g) for i in range(80)}
    text = torch.cat((torch.randn(1, 2, TEXT, generator=g), torch.zeros(1, 4, TEXT)), 1)   # 4 padding positions
    identity = types.SimpleNamespace(normalize=lambda x, kind: x, denormalize=lambda x: x)
    policy = types.SimpleNamespace(rule=rule, model=m, normaliser=identity, device=torch.device("cpu"),
                                   dense_cfg={"seed": 42}, encode_text=lambda s: (text, None))
    session = FullSession(policy, tmp_path, "on", 3, 1.0, False, tag="t", limit=80)

    def fake_encode(ids):
        for i in ids:
            r = session.raw[i]
            session.encoded[i] = (lat[i], torch.tensor(r["proprio"], dtype=torch.float32))
    session._encode = fake_encode
    grip = np.ones(80)
    grip[12:] = 0.0
    pos = np.zeros((80, 2, 3))
    pos[:, 0, 0] = np.arange(80) * 0.01
    obs = []
    for i in range(80):
        p = [0.1 * (i % 7)] * 14
        p[6], p[13] = float(grip[i]), 1.0
        obs.append({"frame_id": i, "proprio": p, "endpose": {"left": list(pos[i, 0]) + [1, 0, 0, 0],
                                                            "right": list(pos[i, 1]) + [1, 0, 0, 0]}})
    ref_cache, ref_encoded, last = FrameCache(), {}, -1
    r4 = HistoryRule("arprop", event_max=4, lag=4)
    for current in (0, 16, 40):
        req = {"current_id": current, "instruction": "x", "episode_seed": 5, "task": "put_back_block",
               "observations": obs[last + 1:current + 1]}
        last = current
        out = session.decide(req)
        noise = diagnostic_action_noise(seed_for(42, 5, current, "closed-loop-noise")).to(torch.bfloat16).float()
        for i in range(current + 1):
            ref_encoded.setdefault(i, (lat[i], torch.tensor(obs[i]["proprio"], dtype=torch.float32)))
        evs = detect(np.stack([grip[:current + 1], np.ones(current + 1)], 1), pos[:current + 1])
        feat, valid = ledger_tensor(rule, ledger_entries(r4, current, evs, lambda f: ref_encoded[f][1]),
                                    lambda f: ref_encoded[f][1], cap=4)
        assert feat.shape[0] == 6 and not valid[:2].any()
        ref = decide_encoded(m, rule, ref_cache, ref_encoded, current, text, noise, 3, [],
                             (feat, valid, ledger_slot_mask(rule, 4)))
        want = ref["normalised"].clone()
        want[:, [6, 13]] = want[:, [6, 13]].clamp(0, 1)
        assert np.allclose(out, want.numpy(), atol=1e-5)
