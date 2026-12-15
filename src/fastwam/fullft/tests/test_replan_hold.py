"""12-15 paper skeleton v1.3 H-17 (Opus): ReplanDriver mode 'hold'. A fake session whose detector arm 0 is in a
downward stroke over given frame ranges. Checks: no stroke -> decisions at 0, 8, 16, ... exactly like 'off'; a stroke
open at a regular decision point -> the chunk keeps running until the stroke closes (bottom in the record), then the
decision; never beyond HOLD_CAP targets of one chunk; a stroke older than HOLD_FRESH frames or one already shown
provisionally does not hold; the executed targets always continue the old chunk; replan.jsonl logs each hold."""
import json
import types

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("torch")


class Arm:
    def __init__(self):
        self.direction, self.prov_frame = 0, None


class FakeSession:
    def __init__(self, down=(), prov=()):
        self.down, self.prov = [set(r) for r in down], set(prov)
        self.detector = types.SimpleNamespace(arms=[Arm(), Arm()])
        self.hide_after, self.calls = None, []

    def reset(self):
        self.calls = []

    def observe(self, request):
        f = int(request["current_id"])
        a = self.detector.arms[0]
        a.direction = -1 if any(f in r for r in self.down) else 1
        a.prov_frame = f if f in self.prov else None
        return []

    def decide(self, request):
        f = int(request["current_id"])
        self.calls.append(f)
        return np.tile((1000 * f + np.arange(32, dtype=np.float32))[:, None], (1, 14))


def run(sess, tmp_path, n=60):
    from fastwam.memory_v2.online import ReplanDriver
    d = ReplanDriver(sess, 8, "hold", tmp_path)
    ex = []
    for f in range(n):
        out = d.decide({"current_id": f, "observations": [{"frame_id": f}]})
        assert out.shape == (32, 14)
        ex.append(float(out[0, 0]))
    return d, ex


def test_no_stroke_is_off(tmp_path):
    s = FakeSession()
    _, ex = run(s, tmp_path, 40)
    assert s.calls == [0, 8, 16, 24, 32]
    assert ex == [1000 * (f // 8 * 8) + f % 8 for f in range(40)]
    assert not (tmp_path / "replan.jsonl").exists()


def test_hold_until_confirmed(tmp_path):
    s = FakeSession(down=[range(5, 13)])        # going down 5..12, bottom confirmed at 13
    _, ex = run(s, tmp_path, 40)
    assert s.calls == [0, 13, 21, 29, 37]       # the decision at 8 waits for 13
    assert ex[8:13] == [8.0, 9.0, 10.0, 11.0, 12.0]     # targets 8..12 of the chunk decided at 0
    rows = [json.loads(x) for x in (tmp_path / "replan.jsonl").read_text().splitlines()]
    assert rows == [{"frame": 13, "kind": "hold", "started": 8, "arms": [0], "used_at_start": 8, "used_at_end": 13,
                     "ended": "confirmed", "previous_decision": 0}]


def test_cap(tmp_path):
    from fastwam.memory_v2.online import HOLD_CAP
    s = FakeSession(down=[range(4, 45)])        # a long stroke (fresh at 8)
    _, ex = run(s, tmp_path, 40)
    assert s.calls[:2] == [0, HOLD_CAP]
    assert ex[HOLD_CAP - 1] == HOLD_CAP - 1.0 and ex[HOLD_CAP] == 1000.0 * HOLD_CAP
    row = json.loads((tmp_path / "replan.jsonl").read_text().splitlines()[0])
    assert row["ended"] == "cap" and row["used_at_end"] == HOLD_CAP


def test_stale_or_provisional_does_not_hold(tmp_path):
    from fastwam.memory_v2.online import HOLD_FRESH
    s = FakeSession(down=[range(0, 200)])       # an idle arm resting low from the start
    _, ex = run(s, tmp_path, HOLD_FRESH + 40)
    late = [c for c in s.calls if c > HOLD_FRESH + 8]
    assert late and all((c - s.calls[s.calls.index(c) - 1]) == 8 for c in late)   # regular again once stale
    s2 = FakeSession(down=[range(5, 13)], prov=range(7, 13))   # already in the record provisionally
    run(s2, tmp_path / "p", 24)
    assert s2.calls == [0, 8, 16]


def test_other_modes_ignore_hold(tmp_path):
    from fastwam.memory_v2.online import ReplanDriver
    s = FakeSession(down=[range(5, 13)])
    d = ReplanDriver(s, 8, "off", tmp_path)
    for f in range(20):
        d.decide({"current_id": f, "observations": [{"frame_id": f}]})
    assert s.calls == [0, 8, 16]
