"""12-22 (Opus): H-29 probe helpers (scripts/robomme/h29_probe.py): the donor's 'shown' entries replace the own ones,
executed entries stay; the mixed record's tensor reads the donor's proprio for donor frames; the anchor-row slot (and
only it) gets the donor's latent."""
import importlib.util
from pathlib import Path

import torch

from fastwam.fullft.data import record_tensors
from fastwam.fullft.history import KINDS_ROBOMME_V41, HistoryRule

_spec = importlib.util.spec_from_file_location(
    "h29_probe", Path(__file__).resolve().parents[4] / "scripts" / "robomme" / "h29_probe.py")
h29 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(h29)


def _e(frame, kind, phase):
    return {"frame": frame, "confirmed": frame, "arm": 0, "kind": kind, "phase": phase}


def test_mix_shown_and_proprio():
    own = [_e(1, "close", "shown"), _e(3, "open", "shown"), _e(20, "close", "done"), _e(25, "open", "done")]
    theirs = [_e(2, "close", "shown"), _e(4, "open", "shown"), _e(6, "bottom", "shown"), _e(30, "close", "done")]
    mixed = h29.mix_shown(own, theirs, 64, registered=True)
    assert [x["frame"] for x in mixed] == [2 + h29.DONOR, 4 + h29.DONOR, 6 + h29.DONOR, 20, 25]
    assert [x["phase"] for x in mixed] == ["shown"] * 3 + ["done"] * 2
    assert h29.mix_shown([_e(9, "close", "done")], [_e(9, "close", "done")], 64, True) is None
    po = torch.zeros(40, 8)
    pd = torch.ones(40, 8)
    prop = h29.two_proprio(po, pd)
    rule = HistoryRule(variant="arprop", event_max=8, kinds="robomme_v41", source_bit=True, align="end")
    t = record_tensors(rule, mixed, prop, 8)
    n = len(mixed)
    f = t["ledger"][-n:]
    assert torch.all(f[:3, :8] == 1) and torch.all(f[3:, :8] == 0)   # donor proprio for donor frames only
    assert torch.all(f[:3, -1] == 1) and torch.all(f[3:, -1] == 0)   # the source bit stays with 'shown'
    assert "turn_left" in KINDS_ROBOMME_V41


def test_swap_anchor_only_that_slot():
    row = {"hist_ids": torch.tensor([1, 16, 28, -1]), "hist_latent": torch.zeros(4, 2, 3)}
    out = h29.swap_anchor(row, 16, torch.full((2, 3), 7.0))
    assert torch.all(out["hist_latent"][1] == 7) and torch.all(out["hist_latent"][[0, 2, 3]] == 0)
    assert torch.all(row["hist_latent"] == 0)                          # the original sample is untouched
    assert h29.swap_anchor({"hist_ids": torch.tensor([3, 5]), "hist_latent": torch.zeros(2, 1)}, 16,
                           torch.ones(1)) is None
