"""12-18 (RoboMME decision v2, H-25 / H-26): data.shown on --keep-video caches.
  ""     -> exactly as before (every row an anchor, nothing sliced);
  "drop" -> X: every per-frame entry starts at the first executed row; RECORDS' length shrinks by the shown rows;
            sample k of the cut episode == row D + k of the full one (same latent, clip, proprio, actions);
  "keep" -> Y0: rows kept; anchors only at D .. L-1; the frame-0 history slot is row 0 (the video's first frame).
A cache whose shown rows are not one leading block is refused."""
import json

import pytest
import torch

from fastwam.fullft.data import DenseEpisodes, Samples, shown_rows, train_items, val_items
from fastwam.fullft.history import HistoryRule


def make_root(tmp_path, shown=(5, 0, 3), length=(20, 12, 16), bad=False):
    root = tmp_path / "root"
    rows = []
    g = torch.Generator().manual_seed(0)
    for k, (d, n) in enumerate(zip(shown, length)):
        eid = f"T/episode_{k:07d}"
        f = root / "cache" / eid.replace("/", "_")
        f.mkdir(parents=True)
        demo = torch.zeros(n, dtype=torch.bool)
        demo[:d] = True
        if bad and k == 0:
            demo = torch.zeros(n, dtype=torch.bool)
            demo[3] = True
        torch.save({"latent": torch.randn(n, 2, 1, 3, 2, generator=g),
                    "video_latent": torch.randn(n, 2, 3, 3, 2, generator=g),
                    "video_valid": torch.ones(n, 3, dtype=torch.bool),
                    "text": torch.randn(7, 4, generator=g), "text_valid": torch.ones(7, dtype=torch.bool),
                    "proprio": torch.randn(n, 8, generator=g), "actions": torch.randn(n, 7, generator=g),
                    "action_valid": ~demo, "is_video_demo": demo}, f / "encodings.pt")
        (f / "COMPLETE.json").write_text("{}")
        rows.append({"episode_id": eid, "task": "T", "split": "val" if k == 2 else "train", "length": n})
    (root / "RECORDS.json").write_text(json.dumps(rows))
    return root


def samples(eps, items):
    return Samples(eps, items, HistoryRule(variant="ar"), {}, "real", augment=False, seed=0)


def test_shown_modes(tmp_path):
    root = make_root(tmp_path)
    old = DenseEpisodes([str(root)], ["T"])
    drop = DenseEpisodes([str(root)], ["T"], shown="drop")
    keep = DenseEpisodes([str(root)], ["T"], shown="keep")
    # "" : as before
    assert len(train_items(old)) == 20 + 12 and [r["length"] for r in old.records] == [20, 12, 16]
    # drop: shorter episodes, frame k = row D + k
    assert [r["length"] for r in drop.records] == [15, 12, 13] and len(train_items(drop)) == 15 + 12
    full = old("T/episode_0000000")
    cut = drop("T/episode_0000000")
    for key in ("latent", "video_latent", "proprio", "actions", "action_valid", "is_video_demo"):
        assert torch.equal(cut[key], full[key][5:])
    assert torch.equal(cut["text"], full["text"])
    assert not bool(cut["is_video_demo"].any())
    s_cut, s_full = samples(drop, [("T/episode_0000000", 0)])[0], samples(old, [("T/episode_0000000", 5)])[0]
    for key in ("video_latent", "proprio", "actions"):
        assert torch.equal(s_cut[key], s_full[key])
    # keep: rows kept, anchors only on executed rows, history frame 0 = row 0 (P-b)
    assert [r["length"] for r in keep.records] == [20, 12, 16]
    tk = train_items(keep)
    assert len(tk) == 15 + 12 and min(a for e, a in tk if e.endswith("0")) == 5
    assert all(a >= 3 for e, a in val_items(keep, 100))
    s = samples(keep, [("T/episode_0000000", 5)])[0]       # the frame-0 slot shows row 0 (the video's start)
    assert int(s["hist_ids"][0]) == 0 and torch.equal(s["hist_latent"][0], full["latent"][0])
    s = samples(drop, [("T/episode_0000000", 3)])[0]       # X: the frame-0 slot is the first executed row
    assert int(s["hist_ids"][0]) == 0 and torch.equal(s["hist_latent"][0], full["latent"][5])


def test_shown_block_checked(tmp_path):
    root = make_root(tmp_path, bad=True)
    with pytest.raises(ValueError, match="one block"):
        DenseEpisodes([str(root)], ["T"], shown="drop")
    assert shown_rows({"latent": torch.zeros(3)}) == 0
    with pytest.raises(ValueError, match="shown"):
        DenseEpisodes([str(root)], ["T"], shown="cut")
