"""11-28 RoboMME step 2: robomme_norm.py on a fake dense root (stats from train only, held invalid actions, wrap stop)."""
import importlib.util
import json
import math
import sys
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("robomme_norm", HERE / "robomme_norm.py")
norm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(norm)


def make_root(tmp, wrap=False):
    recs = []
    for k, split in enumerate(("train", "train", "val")):
        eid = f"PickXtimes/episode_{k}"
        d = tmp / "cache" / eid.replace("/", "_")
        d.mkdir(parents=True)
        L = 6
        pr = torch.arange(L * 8, dtype=torch.float32).reshape(L, 8) / 10 + k
        ac = torch.arange(L * 7, dtype=torch.float32).reshape(L, 7) / 10 - k
        ac[:, 6] = torch.tensor([-1., -1, 1, 1, -1, 1])
        if wrap and k == 1:
            pr[3, 4] += 2 * math.pi
        valid = torch.ones(L, dtype=torch.bool)
        valid[2] = False
        ac[2] = 100.0                                   # an invalid action must not enter the stats
        torch.save({"latent": torch.zeros(L, 2), "proprio_raw": pr, "actions_raw": ac, "action_valid": valid}, d / "encodings.pt")
        (d / "COMPLETE.json").write_text("{}")
        recs.append({"episode_id": eid, "task": "PickXtimes", "split": split, "length": L})
    (tmp / "RECORDS.json").write_text(json.dumps(recs))
    return recs


def run(root, *args):
    old = sys.argv
    sys.argv = ["robomme_norm.py", "--root", str(root), *args]
    try:
        return norm.main()
    finally:
        sys.argv = old


def test_norm_writes_keys(tmp_path):
    make_root(tmp_path)
    assert run(tmp_path) == 0
    st = json.loads((tmp_path / "NORM_STATS.json").read_text())
    assert st["invalid_action_frames"] == 3 and st["stats"]["actions"]["frames"] == 10
    assert max(st["stats"]["actions"]["max"][:6]) < 100            # invalid action left out
    e = torch.load(tmp_path / "cache/PickXtimes_episode_0/encodings.pt", weights_only=True)
    assert e["proprio"].shape == (6, 8) and e["actions"].shape == (6, 7)
    assert torch.equal(e["actions"][2], e["actions"][1])           # held
    assert e["proprio"][:, 0].min() >= -1 - 1e-6 and float(e["actions"][:, 6].abs().max()) == 1.0
    assert torch.equal(e["proprio_raw"], torch.arange(48, dtype=torch.float32).reshape(6, 8) / 10)   # raw kept
    assert json.loads((tmp_path / "CACHE.json").read_text())["episodes"] == 3
    assert run(tmp_path) == 0                                        # second run skips
    v = torch.load(tmp_path / "cache/PickXtimes_episode_2/encodings.pt", weights_only=True)
    assert v["proprio"].max() > 1                                    # val outside the train range is not clipped to 1


def test_wrap_stops(tmp_path):
    make_root(tmp_path, wrap=True)
    assert run(tmp_path) == 1
    assert json.loads((tmp_path / "NORM_STATS.json").read_text())["angle_wrap_episodes"] == 1
    e = torch.load(tmp_path / "cache/PickXtimes_episode_0/encodings.pt", weights_only=True)
    assert "proprio" not in e and not (tmp_path / "CACHE.json").exists()


def test_stats_from_borrows(tmp_path):
    """12-14 card 54: --stats-from normalises with another root's statistics (same sha), keeps its own beside."""
    a, b = tmp_path / "official", tmp_path / "gen"
    a.mkdir(); b.mkdir()
    make_root(a)
    assert run(a) == 0
    sa = json.loads((a / "NORM_STATS.json").read_text())
    make_root(b)
    for k in range(3):                                   # shift the generated root's raw values
        f = b / f"cache/PickXtimes_episode_{k}/encodings.pt"
        e = torch.load(f, weights_only=True)
        e["proprio_raw"] = e["proprio_raw"] * 2
        torch.save(e, f)
    assert run(b, "--stats-from", str(a / "NORM_STATS.json")) == 0
    sb = json.loads((b / "NORM_STATS.json").read_text())
    assert sb["sha256"] == sa["sha256"] and sb["stats"] == sa["stats"]
    assert sb["own_stats"]["proprio"]["max"] != sa["stats"]["proprio"]["max"]
    assert sb["under_borrowed"]["proprio"]["share_outside_pm1"] > 0
    ea = torch.load(a / "cache/PickXtimes_episode_0/encodings.pt", weights_only=True)
    eb = torch.load(b / "cache/PickXtimes_episode_0/encodings.pt", weights_only=True)
    sc = torch.tensor(sa["stats"]["proprio"]["scale"]); of = torch.tensor(sa["stats"]["proprio"]["offset"])
    assert torch.allclose(eb["proprio"], torch.clamp(eb["proprio_raw"] * sc + of, -5, 5))
    assert torch.equal(ea["actions"], eb["actions"])     # same raw actions, same statistics -> same normalised actions
    assert json.loads((b / "CACHE.json").read_text())["norm_sha256"] == sa["sha256"]


def test_pool_official_roots(tmp_path):
    """12-18: robomme_norm_pool.py pools the official roots' own train-split min / max; robomme_norm.py --stats-from
    accepts the pooled file (same sha256 rule) for any root; a root with angle wraps stops the pooling."""
    pspec = importlib.util.spec_from_file_location("robomme_norm_pool", HERE / "robomme_norm_pool.py")
    pool = importlib.util.module_from_spec(pspec)
    pspec.loader.exec_module(pool)
    roots = []
    for i, shift in enumerate((0.0, 5.0)):
        r = tmp_path / f"off{i}"
        r.mkdir()
        make_root(r)
        for k in range(3):
            f = r / f"cache/PickXtimes_episode_{k}/encodings.pt"
            e = torch.load(f, weights_only=True)
            e["proprio_raw"] = e["proprio_raw"] + shift
            torch.save(e, f)
        assert run(r, "--stats-only") == 0
        roots.append(r)
    out = tmp_path / "NORM16_STATS.json"
    assert pool.main(["--roots", *map(str, roots), "--out", str(out)]) == 0
    p = json.loads(out.read_text())
    s0, s1 = (json.loads((r / "NORM_STATS.json").read_text())["stats"] for r in roots)
    assert p["stats"]["proprio"]["min"] == s0["proprio"]["min"] and p["stats"]["proprio"]["max"] == s1["proprio"]["max"]
    assert p["stats"]["proprio"]["frames"] == s0["proprio"]["frames"] + s1["proprio"]["frames"]
    assert p["set_by"]["proprio"]["max"][0] == "off1"
    g = tmp_path / "gen"
    g.mkdir()
    make_root(g)
    assert run(g, "--stats-from", str(out)) == 0
    sg = json.loads((g / "NORM_STATS.json").read_text())
    assert sg["sha256"] == p["sha256"] and json.loads((g / "CACHE.json").read_text())["norm_sha256"] == p["sha256"]
    e = torch.load(g / "cache/PickXtimes_episode_0/encodings.pt", weights_only=True)
    assert float(e["proprio"].min()) >= -1.0001                       # the pooled range covers both official roots
    w = tmp_path / "wrapped"
    w.mkdir()
    make_root(w, wrap=True)
    run(w, "--stats-only")
    assert pool.main(["--roots", str(roots[0]), str(w), "--out", str(tmp_path / "x.json")]) == 1
    assert not (tmp_path / "x.json").exists()
