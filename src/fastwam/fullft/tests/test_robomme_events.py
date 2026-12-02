"""12-02 plan v23 card 43 (RoboMME R2, the record arm): the one-arm event reading. The online stream (fed the way the
policy feeds it: frames in order, then the 8 executed actions of each decision) gives exactly the offline events of
the same episode; the command-in-force shift; check 30 on made-up records; the policy's arprop memory equals the
offline ledger."""
from types import SimpleNamespace

import numpy as np
import torch

from fastwam.fullft import robomme_policy as rp
from fastwam.fullft.events import EventRule, rule_for
from fastwam.fullft.history import HistoryRule, ledger_entries
from fastwam.fullft.robomme_events import V3C, EventStream, check30, episode_events, gripper_in_force


def pick_track(n=260, picks=3, start=20, period=70, grip=True):
    """A PickXtimes-like demo: `picks` times go down 0.06 m (15 frames), close, go up (15), open; x drifts.
    grip False: the same motion with the gripper left open (presses: bottoms and tops, no close)."""
    g = np.ones(n)
    z = np.full(n, 0.20)
    t = start
    for _ in range(picks):
        z[t:t + 15] = np.linspace(0.20, 0.14, 15)
        z[t + 15:t + 25] = 0.14
        z[t + 25:t + 40] = np.linspace(0.14, 0.20, 15)
        if grip:
            g[t + 18:t + 50] = -1.0
        t += period
    xyz = np.zeros((n, 3))
    xyz[:, 0] = np.linspace(0.0, 0.05, n)
    xyz[:, 2] = z
    return g, np.ones(n, bool), xyz


def key(e):
    return (int(e["frame"]), int(e["arm"]), e["kind"], int(e["confirmed"]))


def run_stream(g, xyz, execute=8):
    s = EventStream(V3C)
    upto = -1
    for current in range(0, len(g), execute):
        for j in range(upto + 1, current + 1):
            s.step(j, xyz[j])
        upto = current
        s.executed(current, list(g[current:current + execute]))
    for j in range(upto + 1, len(g)):
        s.step(j, xyz[j])
    return s


def test_gripper_in_force_is_the_last_executed_command():
    g = np.array([1.0, -1.0, -1.0, 1.0, 1.0])
    valid = np.array([True, True, False, True, True])
    assert gripper_in_force(g, valid).tolist() == [1.0, 1.0, 0.0, 0.0, 1.0]


def test_close_is_one_frame_after_the_command():
    g, valid, xyz = pick_track(picks=1)
    ev = episode_events(g, valid, xyz)
    closes = [e for e in ev if e["kind"] == "close"]
    opens = [e for e in ev if e["kind"] == "open"]
    assert [e["frame"] for e in closes] == [20 + 18 + 1] and [e["frame"] for e in opens] == [20 + 50 + 1]
    assert all(int(e["arm"]) == 0 for e in ev)


def test_stream_equals_offline():
    for grip in (True, False):
        g, valid, xyz = pick_track(grip=grip)
        off = sorted(key(e) for e in episode_events(g, valid, xyz))
        on = sorted(key(e) for e in run_stream(g, xyz).events)
        assert on == off and len(off) >= 5, grip
        if grip:
            assert sum(1 for k in off if k[2] == "close") == 3
        else:
            late = {k[:3]: k[3] for k in (key(e) for e in episode_events(g, valid, xyz, EventRule(
                delta=V3C.delta, min_path=V3C.min_path)))}
            bottoms = [k for k in off if k[2] == "bottom"]
            assert len(bottoms) == 3 and all(k[3] < late[k[:3]] for k in bottoms)    # the provisional write is earlier


def test_check30():
    recs, events = [], {}
    for i in range(20):
        n = 1 + i % 3
        eid = f"PickXtimes/episode_{i}"
        recs.append({"task": "PickXtimes", "episode_id": eid, "N": n})
        c = n + 1 if i else n + 2                                     # one demo off by one: 95 % -> matches
        events[eid] = [{"frame": k, "arm": 0, "kind": "close", "confirmed": k} for k in range(c)]
    out = check30(recs, events)["PickXtimes"]
    assert out["offset"] == 1 and out["share_at_offset"] == 0.95 and out["matches"]
    assert out["by_N"]["1"]["close"] == {2: 6, 3: 1}
    events["PickXtimes/episode_1"] = []                               # a second miss: 90 % -> no
    assert not check30(recs, events)["PickXtimes"]["matches"]


class StubNorm:
    def proprio(self, raw):
        return raw.float() * 0.5


def stub_policy(rule):
    pol = object.__new__(rp.RoboMMEPolicy)
    pol.rule, pol.task, pol.norm = rule, "PickXtimes", StubNorm()
    pol.model = SimpleNamespace(proprio_encoder=SimpleNamespace(in_features=8))
    pol.text = torch.zeros(1, 128, 16)
    pol.text[0, :20] = 1.0
    pol.decisions, pol.prop = 0, {}
    pol.stream = EventStream(rule_for(rule))
    return pol


def test_policy_memory_equals_offline_ledger():
    rule = HistoryRule(variant="arprop", event_max=16, ordinal=4, event_delta=0.012, event_min_path=0.015,
                       event_provisional=0.002)
    assert rule_for(rule) == V3C
    g, valid, xyz = pick_track()
    off = episode_events(g, valid, xyz)
    pol = stub_policy(rule)
    upto = -1
    for current in range(0, len(g), 8):
        for j in range(upto + 1, current + 1):
            pol.prop[j] = np.concatenate([xyz[j], np.zeros(3), [0.04, 0.04]])
            pol.stream.step(j, xyz[j])
        upto = current
        known, ledger, entries = pol._memory(current)
        want = ledger_entries(rule, current, off)
        assert [(e["frame"], e["kind"]) for e in entries] == [(e["frame"], e["kind"]) for e in want], current
        assert set(known) <= {e["frame"] for e in off if e["frame"] < current and e["confirmed"] <= current}
        feat, valid_slots = ledger
        assert int(valid_slots.sum()) == len(entries)
        pol.stream.executed(current, list(g[current:current + 8]))
        pol.decisions += 1
    assert len(entries) >= 6


def test_policy_memory_record_sizes_by_task():
    """card 42 record sizes (entries_by_task): the task's cap, its slots last, and the slot mask (as FullSession)."""
    rule = HistoryRule(variant="arprop", event_max=8, ordinal=4, event_delta=0.012, event_min_path=0.015,
                       event_provisional=0.002, entries_by_task=("PickXtimes:6", "BinFill:12"))
    g, valid, xyz = pick_track()
    pol = stub_policy(rule)
    for j in range(len(g)):
        pol.prop[j] = np.concatenate([xyz[j], np.zeros(3), [0.04, 0.04]])
        pol.stream.step(j, xyz[j])
        pol.stream.executed(j, [g[j]])
    known, ledger, entries = pol._memory(len(g) - 1)
    assert 0 < len(entries) <= 6 and len(ledger) == 3
    feat, valid_slots, mask = ledger
    assert feat.shape[0] == 12 and int(valid_slots[:6].sum()) == 0 and int(valid_slots.sum()) == len(entries)
