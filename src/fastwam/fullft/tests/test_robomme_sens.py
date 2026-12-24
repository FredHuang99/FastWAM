"""12-24: evaluation-time sensitivity switches of the RoboMME policy (MWAM_SENS)."""
import pytest

from fastwam.fullft import robomme_policy as rp

EV = [
    {"frame": 3, "confirmed": 5, "kind": "close", "family": "gripper", "phase": "shown"},
    {"frame": 9, "confirmed": 9, "kind": "demo_end", "family": "marker", "phase": "shown"},
    {"frame": 20, "confirmed": 22, "kind": "turn_left", "family": "horizontal", "phase": "done"},
    {"frame": 30, "confirmed": 31, "kind": "open", "family": "gripper", "phase": "done"},
    {"frame": 40, "confirmed": 44, "kind": "reverse", "family": "horizontal", "phase": "done"},
]


def kinds(evs):
    return [e["kind"] for e in evs]


def test_modes():
    assert kinds(rp.sens_events(EV, "")) == kinds(EV)
    assert kinds(rp.sens_events(EV, "no_shown")) == ["turn_left", "open", "reverse"]
    assert kinds(rp.sens_events(EV, "no_done")) == ["close", "demo_end"]
    assert kinds(rp.sens_events(EV, "no_newkinds")) == ["close", "demo_end", "open"]
    assert kinds(rp.sens_events(EV, "anchor48")) == kinds(EV)


def test_env(monkeypatch):
    monkeypatch.delenv("MWAM_SENS", raising=False)
    assert rp.sens_mode() == ""
    monkeypatch.setenv("MWAM_SENS", "no_done")
    assert rp.sens_mode() == "no_done"
    monkeypatch.setenv("MWAM_SENS", "bogus")
    with pytest.raises(ValueError):
        rp.sens_mode()
