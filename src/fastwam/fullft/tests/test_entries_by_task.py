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
