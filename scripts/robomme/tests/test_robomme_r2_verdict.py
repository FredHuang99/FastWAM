"""12-04 (card 43): robomme_r2_verdict.py on synthetic closed loops -- every branch of the registered reading (WAIT with no
or partial pairs, DEED RECORD HELPS, NO HELP, UNCERTAIN -> r3 due -> the 150-pair word), the described items and the
switch-back flag."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("robomme_r2_verdict", HERE / "robomme_r2_verdict.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def write(cl, arm, task, salt, succ, n_episodes=50):
    d = cl / v.label(arm, task, salt)
    d.mkdir(parents=True, exist_ok=True)
    with (d / "episodes.jsonl").open("w") as f:
        for ep in range(n_episodes):
            f.write(json.dumps({"task": task, "episode": ep, "goal": f"pick up the cube {1 + ep % 3} times",
                                "success": bool(succ(ep)), "status": "success" if succ(ep) else "fail", "steps": 10}) + "\n")
    with (d / "decisions.jsonl").open("w") as f:      # two closes per episode -> done 1
        for ep in range(n_episodes):
            f.write(json.dumps({"task": task, "episode": ep, "normalised": [[0] * 6 + [1]] * 2 + [[0] * 6 + [-1]] * 2
                                + [[0] * 6 + [1]] * 2 + [[0] * 6 + [-1]] * 2}) + "\n")


def run(tmp, monkeypatch):
    monkeypatch.setattr(v, "CL", tmp / "cl")
    monkeypatch.setattr(v, "OUT", tmp / "V23_C43.json")
    assert v.main([]) == 0
    return json.loads((tmp / "V23_C43.json").read_text())


def test_wait_with_nothing(tmp_path, monkeypatch):
    res = run(tmp_path, monkeypatch)
    assert res["tasks"]["PickXtimes"]["verdict"] == "WAIT (0 / 100 pairs)"
    assert res["switch_back_3"] is False


def test_helps_no_help_and_described(tmp_path, monkeypatch):
    cl = tmp_path / "cl"
    for s in ("", "r2"):
        write(cl, "arprop", "PickXtimes", s, lambda ep: ep % 10 < 8)      # 80 %
        write(cl, "ar", "PickXtimes", s, lambda ep: ep % 10 < 2)          # 20 %
        write(cl, "arprop", "BinFill", s, lambda ep: ep % 10 < 3)
        write(cl, "ar", "BinFill", s, lambda ep: ep % 10 < 3)
        write(cl, "clock", "PickXtimes", s, lambda ep: ep % 10 < 4)
    res = run(tmp_path, monkeypatch)
    assert res["tasks"]["PickXtimes"]["verdict"] == "DEED RECORD HELPS"
    assert res["tasks"]["BinFill"]["verdict"] == "NO HELP"
    assert res["switch_back_3"] is False
    d = res["tasks"]["PickXtimes"]["described"]
    assert d["arprop"]["success"] == 40 and d["clock_r2"]["finished"] == 50
    assert d["clock_minus_ar"]["pairs"] == 100
    assert d["ar"]["asked_x_done (closes - 1)"]["asked 1 / done 1"] == 17
    assert set(d["ar"]["success_by_N"]) == {"1", "2", "3"}
    assert v.main(["--due", "r3", "PickXtimes"]) == 3


def test_uncertain_extension(tmp_path, monkeypatch):
    cl = tmp_path / "cl"
    for t in ("PickXtimes", "BinFill"):
        for s in ("", "r2"):
            write(cl, "arprop", t, s, lambda ep: ep % 10 < 4)
            write(cl, "ar", t, s, lambda ep: ep % 10 < 2)                   # D +0.20, CI around it -> UNCERTAIN
    res = run(tmp_path, monkeypatch)
    w = res["tasks"]["PickXtimes"]["verdict"]
    assert w.startswith("UNCERTAIN at 100 pairs -> WAIT (r3: 0 / 50")
    assert v.main(["--due", "r3", "PickXtimes"]) == 0
    assert res["switch_back_3"] is False                                  # not final yet
    for t in ("PickXtimes", "BinFill"):
        write(cl, "arprop", t, "r3", lambda ep: ep % 10 < 4)
        write(cl, "ar", t, "r3", lambda ep: ep % 10 < 2)
    res = run(tmp_path, monkeypatch)
    w = res["tasks"]["PickXtimes"]["verdict"]
    assert w.startswith("UNCERTAIN at 100 pairs -> ") and w.endswith("at 150 pairs (pre-set extension)")
    assert res["tasks"]["PickXtimes"]["extension_150"]["pairs"] == 150
    assert v.main(["--due", "r3", "PickXtimes"]) == 3
    assert res["switch_back_3"] == ("DEED RECORD HELPS" not in w)


def test_partial_pairs_wait(tmp_path, monkeypatch):
    cl = tmp_path / "cl"
    write(cl, "arprop", "BinFill", "", lambda ep: True, n_episodes=30)
    write(cl, "ar", "BinFill", "", lambda ep: False)
    res = run(tmp_path, monkeypatch)
    assert res["tasks"]["BinFill"]["verdict"] == "WAIT (30 / 100 pairs)"
