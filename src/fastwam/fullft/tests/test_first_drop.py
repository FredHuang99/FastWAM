"""12-07 plan v24 card 49: history.first_drop_p / first_drop_tasks (training only). 0 = bit-identical; 1 = every
eligible sample (a 'close' of each arm written at the anchor) shows the current frame in the frame-0 slot, the same
input as the test-time first-frame mask (online.mask_history 'first'); validation / online never drop."""
import json

import pytest
import torch

from fastwam.fullft.data import DenseEpisodes, Samples, train_items
from fastwam.fullft.history import HistoryRule, first_drop_eligible, mask_first_frame, select
from fastwam.fullft.online import mask_history
from fastwam.fullft.tests.test_fullft import TEXT

EV = [{"frame": 10, "arm": 0, "kind": "close", "confirmed": 10},
      {"frame": 20, "arm": 1, "kind": "close", "confirmed": 20},
      {"frame": 30, "arm": 0, "kind": "open", "confirmed": 30},
      {"frame": 40, "arm": 1, "kind": "bottom", "confirmed": 45}]


def _episodes(tmp_path, tasks=("swap_T", "put_back_block")):
    root = tmp_path / "dense"
    records = []
    for k, task in enumerate(tasks):
        eid = f"{task}/episode_{k:07d}"
        n = 60
        folder = root / "cache" / eid.replace("/", "_")
        folder.mkdir(parents=True)
        g = torch.Generator().manual_seed(k)
        torch.save({"latent": torch.randn(n, 48, 1, 4, 4, generator=g),
                    "video_latent": torch.randn(n, 48, 3, 4, 4, generator=g),
                    "video_valid": torch.ones(n, 9, dtype=torch.bool),
                    "text": torch.cat((torch.randn(3, TEXT, generator=g), torch.zeros(4, TEXT))),
                    "text_valid": torch.tensor([True] * 3 + [False] * 4),
                    "proprio": torch.arange(n, dtype=torch.float32)[:, None].repeat(1, 14),
                    "actions": torch.randn(n, 14, generator=g)}, folder / "encodings.pt")
        (folder / "COMPLETE.json").write_text("{}")
        records.append({"episode_id": eid, "task": task, "split": "train", "length": n})
    (root / "RECORDS.json").write_text(json.dumps(records))
    eps = DenseEpisodes([str(root)], list(tasks))
    return eps, train_items(eps), {r["episode_id"]: EV for r in eps.records}


def _same(a, b):
    assert a.keys() == b.keys()
    for k in a:
        if torch.is_tensor(a[k]):
            assert torch.equal(a[k], b[k]), k
        else:
            assert a[k] == b[k], k


def rule(**kw):
    return HistoryRule("arprop", event_max=4, lag=4, **kw)


def test_zero_is_bit_identical(tmp_path):
    eps, items, events = _episodes(tmp_path)
    old = Samples(eps, items, rule(), events, "valid", augment=True, seed=17)
    new = Samples(eps, items, rule(first_drop_p=0.0), events, "valid", augment=True, seed=17)
    for i in range(0, len(items), 7):
        _same(old[i], new[i])


def test_one_masks_exactly_like_the_test_time_mask(tmp_path):
    eps, items, events = _episodes(tmp_path)
    base = Samples(eps, items, rule(), events, "valid", augment=True, seed=17)
    drop = Samples(eps, items, rule(first_drop_p=1.0), events, "valid", augment=True, seed=17)
    lat = {r["episode_id"]: eps(r["episode_id"])["latent"] for r in eps.records}
    seen_eligible = seen_not = 0
    for i, (eid, a) in enumerate(items):
        b, d = base[i], drop[i]
        ok = first_drop_eligible(rule(), a, EV)
        assert ok == (a >= 24)                       # arm 1's close (frame 20) is written at 20 + lag 4
        if not ok or b["hist_ids"][0] != 0:
            _same(b, d)                              # nothing to drop: unchanged
            seen_not += 1
            continue
        seen_eligible += 1
        ids, _ = select(rule(), a, [])
        want = mask_history(ids, a, "first")          # the test-time mask
        assert want == mask_first_frame(ids, a)
        got = [int(x) for x in d["hist_ids"] if int(x) >= 0]
        assert got == want, (a, got, want)
        assert torch.equal(d["hist_latent"][0], lat[eid][a]) and torch.equal(d["hist_proprio"][0], torch.full((14,), float(a)))
        assert torch.equal(d["hist_pos"], b["hist_pos"])                     # positions unchanged
        for k in d:                                   # only the frame-0 slot changes
            if k not in ("hist_latent", "hist_proprio", "hist_ids") and torch.is_tensor(d[k]):
                assert torch.equal(d[k], b[k]), k
        assert torch.equal(d["hist_latent"][1:], b["hist_latent"][1:])
    assert seen_eligible > 0 and seen_not > 0
    val = Samples(eps, items, rule(first_drop_p=1.0), events, "valid", augment=False, seed=17)
    vb = Samples(eps, items, rule(), events, "valid", augment=False, seed=17)
    for i in range(0, len(items), 5):
        _same(val[i], vb[i])                         # validation / online never drop


def test_tasks_filter(tmp_path):
    eps, items, events = _episodes(tmp_path)
    base = Samples(eps, items, rule(), events, "valid", augment=True, seed=17)
    drop = Samples(eps, items, rule(first_drop_p=1.0, first_drop_tasks=["swap_T"]), events, "valid", augment=True, seed=17)
    changed = {eid.split("/")[0] for i, (eid, a) in enumerate(items)
               if not torch.equal(base[i]["hist_latent"], drop[i]["hist_latent"])}
    assert changed == {"swap_T"}


def test_rule_checks():
    with pytest.raises(ValueError):
        HistoryRule("ar", first_drop_p=0.5)
    with pytest.raises(ValueError):
        rule(first_drop_p=1.5)
    with pytest.raises(ValueError):
        rule(first_drop_tasks=["swap_T"])               # tasks without a probability
    r = rule(first_drop_p=0.5, first_drop_tasks=["swap_T"])
    assert r.first_drop_tasks == ("swap_T",) and r.first_drop_p == 0.5
    assert mask_first_frame([0, 12, 28], 44) == [44, 12, 28]
