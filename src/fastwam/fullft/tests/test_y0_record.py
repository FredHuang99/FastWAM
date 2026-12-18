"""12-19 RoboMME official-data model Y0 (H-23 unit tests; FableAnswer v34 sections 3, 4 and 7.7; the user's 12-19
decisions 1-3). Every new switch off = bit-identical; with them: the source bit, the eight kinds, the anchor row, the
registered overflow order, the record at the end of the text, v4.1 events from the caches."""
import json
from dataclasses import replace

import numpy as np
import torch

from fastwam.fullft.data import (DenseEpisodes, Samples, collate, ledger_slot_mask, ledger_tensor, record_tensors,
                                 robomme_v41_events, train_items)
from fastwam.fullft.history import KINDS_ROBOMME_V41, HistoryRule, ledger_dim, ledger_entries, registered_cut, select
from fastwam.fullft import robomme_events_v4 as v4
from fastwam.fullft.tests.test_fullft import TEXT, _model

P8 = lambda f: torch.arange(8, dtype=torch.float32) * 0.01 + float(f) * 0.001      # an 8-number proprio by frame


def _entries(n, phase="done", kinds=("close", "open", "bottom", "top")):
    return [{"frame": 2 * k + 1, "confirmed": 2 * k + 2, "arm": 0, "kind": kinds[k % len(kinds)], "phase": phase}
            for k in range(n)]


def test_defaults_bit_identical():
    rule = HistoryRule(variant="arprop", event_max=8)
    assert rule.kind_list == ("close", "open", "bottom", "top") and rule.ledger_features == ledger_dim(8)
    new = replace(rule, anchor_row=0, kinds="", source_bit=False, overflow="", align="")
    assert new == rule
    ents = _entries(5)
    a = ledger_tensor(rule, ents, P8, proprio_dim=8)
    b = record_tensors(rule, ents, P8, 8)
    assert set(b) == {"ledger", "ledger_valid"} and torch.equal(a[0], b["ledger"]) and torch.equal(a[1], b["ledger_valid"])
    for t in (1, 5, 17, 40):                                           # anchor_row 0: frame 0, as before
        assert select(rule, t)[0][0] == 0


def test_source_bit_all_done_equals_without_it():
    base = HistoryRule(variant="arprop", event_max=8, kinds="robomme_v41")
    with_bit = replace(base, source_bit=True)
    assert with_bit.ledger_features == base.ledger_features + 1
    ents = _entries(6, "done", KINDS_ROBOMME_V41)
    f0, _ = ledger_tensor(base, ents, P8, proprio_dim=8)
    f1, _ = ledger_tensor(with_bit, ents, P8, proprio_dim=8)
    assert torch.equal(f1[:, :-1], f0) and torch.all(f1[:, -1] == 0)
    lin0 = torch.nn.Linear(f0.shape[-1], 16)
    lin1 = torch.nn.Linear(f1.shape[-1], 16)
    with torch.no_grad():
        lin1.weight[:, :-1] = lin0.weight
        lin1.weight[:, -1] = torch.randn(16)                            # whatever the bit's weights: no effect
        lin1.bias.copy_(lin0.bias)
    assert torch.equal(lin0(f0), lin1(f1))
    shown = _entries(3, "shown", KINDS_ROBOMME_V41)
    f2, _ = ledger_tensor(with_bit, shown, P8, proprio_dim=8)
    assert torch.all(f2[:3, -1] == 1) and torch.all(f2[3:, -1] == 0)


def test_eight_kinds():
    rule = HistoryRule(variant="arprop", event_max=10, kinds="robomme_v41")
    ents = _entries(8, "shown", KINDS_ROBOMME_V41)
    f, v = ledger_tensor(rule, ents, P8, proprio_dim=8)
    assert f.shape[-1] == ledger_dim(10, 0, 8, kinds=8) and int(v.sum()) == 8
    onehot = f[:8, 8:16]
    assert torch.equal(onehot, torch.eye(8))


def test_anchor_row():
    rule = HistoryRule(variant="arprop", event_max=8, anchor_row=16)
    assert select(rule, 0) == ([], [])
    assert select(rule, 1)[0] == [0]
    assert select(rule, 12)[0] == [11]                                   # before row 16: the latest frame
    assert select(rule, 16)[0] == [15]                                   # t-16 = 0: frame 0 is not shown
    assert select(rule, 17)[0] == [1, 16]
    assert select(rule, 60)[0] == [16, 28, 44]                          # row 16 + t-32 + t-16


def test_registered_overflow_order():
    shown = [{"frame": f, "kind": k, "phase": "shown"} for f, k in
             [(1, "close"), (2, "top"), (3, "turn_left"), (4, "bottom"), (5, "open"), (6, "demo_end")]]
    done = [{"frame": f, "kind": k, "phase": "done"} for f, k in
            [(10, "close"), (11, "top"), (12, "turn_right"), (13, "bottom"), (14, "reverse"), (15, "open"), (16, "bottom")]]
    full = shown + done                                                  # 13 entries
    cut = registered_cut(full, 11)                                       # the two tops go first
    assert [e["frame"] for e in cut] == [1, 3, 4, 5, 6, 10, 12, 13, 14, 15, 16]
    cut = registered_cut(full, 9)                                        # then the executed turns
    assert [e["frame"] for e in cut] == [1, 3, 4, 5, 6, 10, 13, 15, 16]
    cut = registered_cut(full, 7)                                        # then the executed bottoms
    assert [e["frame"] for e in cut] == [1, 3, 4, 5, 6, 10, 15]
    cut = registered_cut(full, 6)                                        # then the oldest executed entries
    assert [e["frame"] for e in cut] == [1, 3, 4, 5, 6, 15]
    assert all(e["phase"] == "shown" for e in registered_cut(full, 5))   # demonstration entries stay to the last
    rule = HistoryRule(variant="arprop", event_max=11, overflow="registered", kinds="robomme_v41")
    evs = [dict(e, arm=0, confirmed=e["frame"]) for e in full]
    assert [e["frame"] for e in ledger_entries(rule, 100, evs)] == [1, 3, 4, 5, 6, 10, 12, 13, 14, 15, 16]
    old = replace(rule, overflow="")
    assert [e["frame"] for e in ledger_entries(old, 100, evs)] == [e["frame"] for e in full][-11:]


def test_align_end():
    rule = HistoryRule(variant="arprop", event_max=8, kinds="robomme_v41", align="end")
    ents = _entries(3, "done", KINDS_ROBOMME_V41)
    r = record_tensors(rule, ents, P8, 8)
    assert r["ledger_valid"].tolist() == [False] * 5 + [True] * 3
    assert r["ledger_slots"].tolist() == [False] * 5 + [True] * 3
    assert torch.equal(r["ledger"][5:, 8 + 8 + 2:8 + 8 + 2 + 8][:, :3], torch.eye(3).flip(0))   # ranks 2, 1, 0
    empty = record_tensors(rule, [], P8, 8)
    assert not empty["ledger_slots"].any() and not empty["ledger_valid"].any()
    assert torch.equal(ledger_slot_mask(rule, 0), torch.zeros(8, dtype=torch.bool))


def test_align_end_context_touches_only_the_record_positions():
    rule = HistoryRule(variant="arprop", event_max=8, kinds="robomme_v41", align="end", source_bit=True)
    m = _model("arprop", 8, ledger_features=rule.ledger_features)
    torch.nn.init.normal_(m.ledger.weight)
    torch.nn.init.normal_(m.ledger.bias)
    n_text = 15
    text = torch.cat((torch.randn(1, 10, TEXT), torch.zeros(1, n_text - 10, TEXT)), 1)   # 10 instruction tokens
    r = record_tensors(rule, _entries(4, "shown", KINDS_ROBOMME_V41), lambda f: torch.zeros(14), 14)
    ctx, _ = m.context(text, torch.zeros(1, 14), None, (r["ledger"] * r["ledger_valid"][..., None])[None], r["ledger_slots"][None])
    assert torch.equal(ctx[0, :11], text[0, :11])                       # the instruction and the free padding untouched
    assert not torch.equal(ctx[0, 11:15], text[0, 11:15])                # the record's 4 positions


def _episode(tmp_path, n=50, demo=20):
    root = tmp_path / "dense"
    eid = "RouteStick/episode_0000000"
    folder = root / "cache" / eid.replace("/", "_")
    folder.mkdir(parents=True)
    xs = np.concatenate([np.linspace(0, 0.2, demo), np.linspace(0, 0.2, n - demo)])
    raw = np.zeros((n, 8))
    raw[:, 0], raw[:, 2], raw[:, 6], raw[:, 7] = xs, 0.1, 0.04, 0.04
    g = torch.Generator().manual_seed(0)
    torch.save({"latent": torch.randn(n, 48, 1, 4, 4, generator=g), "video_latent": torch.randn(n, 48, 3, 4, 4, generator=g),
                "video_valid": torch.ones(n, 9, dtype=torch.bool),
                "text": torch.cat((torch.randn(3, TEXT, generator=g), torch.zeros(12, TEXT))),
                "text_valid": torch.tensor([True] * 3 + [False] * 12),
                "proprio": torch.zeros(n, 8), "proprio_raw": torch.tensor(raw, dtype=torch.float32),
                "actions": torch.randn(n, 7, generator=g), "is_video_demo": torch.arange(n) < demo}, folder / "encodings.pt")
    (folder / "COMPLETE.json").write_text("{}")
    (root / "RECORDS.json").write_text(json.dumps([{"episode_id": eid, "task": "RouteStick", "split": "train", "length": n}]))
    return str(root), eid, raw


def test_v41_events_from_the_cache(tmp_path):
    root, eid, raw = _episode(tmp_path)
    eps = DenseEpisodes([root], ["RouteStick"], shown="keep")
    got = robomme_v41_events(eps, "v41_adj60")[eid]
    want = v4.detect_v4(raw[:, 6] + raw[:, 7], raw[:, :3], np.arange(50) < 20, v4.V41_CANDIDATES["adj60"])
    want = [dict(e, arm=0) for e in json.loads(json.dumps(want))]
    assert json.loads(json.dumps(got)) == want
    assert [e["kind"] for e in got] == ["demo_end"] and got[0]["frame"] == 19   # a straight replay: no turn, the end


def test_samples_with_the_y0_record(tmp_path):
    root, eid, raw = _episode(tmp_path)
    eps = DenseEpisodes([root], ["RouteStick"], shown="keep")
    rule = HistoryRule(variant="arprop", event_max=6, kinds="robomme_v41", source_bit=True, overflow="registered",
                       align="end", anchor_row=16)
    events = robomme_v41_events(eps, "v41_adj60")
    items = train_items(eps)
    assert min(a for _, a in items) >= 20                               # anchors only on executed rows (keep)
    s = Samples(eps, items, rule, events, "all_true")
    b = collate([s[0], s[len(s) - 1]])
    assert b["ledger"].shape[-1] == rule.ledger_features + 8 - 14 and b["ledger_slots"].shape == (2, 6)   # model: + pd - 14
    assert int(b["ledger_valid"][0].sum()) == 1 and bool(b["ledger"][0, -1, -1] == 1)   # demo_end, from the demo
    assert b["hist_ids"][0].tolist()[:2] == [4, 16]                     # anchor 20: t-16 = 4 and the anchor row 16


def test_policy_server_record_equals_training(tmp_path):
    """H-23: the policy server (robomme_policy, v4.1 online, the demonstration's frames sent first) builds the same
    record as training (data.robomme_v41_events + ledger_entries + record_tensors) at every decision."""
    from types import SimpleNamespace
    from fastwam.fullft import robomme_policy as rp
    from fastwam.fullft.data import record_tensors
    root, eid, raw = _episode(tmp_path, n=60, demo=25)
    eps = DenseEpisodes([root], ["RouteStick"], shown="keep")
    rule = HistoryRule(variant="arprop", event_max=6, kinds="robomme_v41", source_bit=True, overflow="registered",
                       align="end", anchor_row=16)
    off = robomme_v41_events(eps, "v41_cum60")[eid]
    pol = object.__new__(rp.RoboMMEPolicy)
    pol.rule, pol.task = rule, "RouteStick"
    pol.norm = SimpleNamespace(proprio=lambda x: x[:8].float())
    pol.model = SimpleNamespace(proprio_encoder=SimpleNamespace(in_features=8))
    pol.text = torch.zeros(1, 128, 16)
    pol.text[0, :65] = 1.0                                              # the longest instruction (65 tokens)
    pol.decisions, pol.prop = 0, {}
    pol.v41, pol.v41_events = v4.DetectorV4(v4.V41_CANDIDATES["cum60"]), []
    upto = -1
    for current in range(25, 60, 8):
        for j in range(upto + 1, current + 1):
            eef, grip = raw[j, :6], raw[j, 6:8]
            pol.prop[j] = np.concatenate([eef, grip])
            pol.v41_events += [dict(e, arm=0) for e in pol.v41.step(j, float(grip.sum()), eef[:3], "shown" if j < 25 else "done")]
        upto = current
        known, ledger, entries = pol._memory(current)
        want = ledger_entries(rule, current, off)
        assert [(e["frame"], e["kind"], e["phase"]) for e in entries] == [(e["frame"], e["kind"], e["phase"]) for e in want]
        r = record_tensors(rule, want, lambda f: torch.tensor(raw[f], dtype=torch.float32), 8)
        assert torch.equal(ledger[0], r["ledger"]) and torch.equal(ledger[1], r["ledger_valid"]) and torch.equal(ledger[2], r["ledger_slots"])
        pol.decisions += 1
    assert any(e["kind"] == "demo_end" for e in entries)


def test_keep_set_holds_the_anchor_row():
    from fastwam.fullft.online import keep_set
    rule = HistoryRule(variant="arprop", event_max=6, anchor_row=16)
    assert 16 in keep_set(rule, 200, []) and 0 in keep_set(rule, 200, [])
    assert keep_set(HistoryRule(variant="ar"), 200, []) == {0} | set(range(168, 201))


def test_shift_roots_move_the_pictures_one_row(tmp_path):
    """12-19 (FableAnswer 1.9; the H100 check): a generated root (row r = the picture before action r) is read with
    the official convention (row r = the picture after action r): picture / state keys from row r + 1, actions from row r,
    phase of row r + 1 (see data.PICTURE_KEYS); RECORDS' length one less; v4.1 events from the shifted rows."""
    root, eid, raw = _episode(tmp_path, n=50, demo=20)
    f = tmp_path / "dense" / "cache" / eid.replace("/", "_") / "encodings.pt"
    e = torch.load(f)
    e["latent"] = torch.arange(50, dtype=torch.float32)[:, None, None, None, None].expand(50, 48, 1, 4, 4).clone()
    e["actions"] = torch.arange(50, dtype=torch.float32)[:, None].expand(50, 7).clone()
    torch.save(e, f)
    plain = DenseEpisodes([root], ["RouteStick"], shown="keep")
    moved = DenseEpisodes([root], ["RouteStick"], shown="keep", shift_roots=[root])
    a, b = plain(eid), moved(eid)
    assert b["latent"].shape[0] == 49 and int(moved.records[0]["length"]) == 49
    assert torch.equal(b["latent"][:, 0, 0, 0, 0], a["latent"][1:, 0, 0, 0, 0])
    assert torch.equal(b["actions"], a["actions"][:-1]) and torch.equal(b["is_video_demo"], a["is_video_demo"][1:])
    assert torch.equal(b["proprio_raw"], a["proprio_raw"][1:])
    ev = robomme_v41_events(moved, "v41_adj60")[eid]                  # the jump stays at the phase switch: no false event
    assert [x["kind"] for x in ev] == ["demo_end"] and ev[0]["frame"] == 18
    import pytest
    e["mystery"] = torch.zeros(50)
    torch.save(e, f)
    with pytest.raises(ValueError):
        DenseEpisodes([root], ["RouteStick"], shown="keep", shift_roots=[root])
