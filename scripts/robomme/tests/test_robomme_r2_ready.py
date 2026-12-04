"""12-04 (card 43): robomme_r2_ready.py on a fake RoboMME dense root -- the three arms pass; a changed events file, a
missing base marker and a too-long instruction fail and leave READY_FAILED_<run>."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import torch

from fastwam.fullft.robomme_events import V3C, episode_events
from fastwam.fullft.tests.test_fullft import TEXT

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("robomme_r2_ready", HERE / "robomme_r2_ready.py")
rr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rr)


def make(tmp, text_pad=40):
    root = tmp / "dense_robomme_v1"
    recs, events = [], {"PickXtimes": {}, "BinFill": {}}
    for k, task in enumerate(("PickXtimes", "BinFill", "PickXtimes", "BinFill")):
        eid, n = f"{task}/episode_{k:07d}", 90
        d = root / "cache" / eid.replace("/", "_")
        d.mkdir(parents=True)
        g = torch.Generator().manual_seed(k)
        grip = np.ones(n)
        for a, b in ((10, 30), (45, 65), (80, 90)):          # three closes (command -1)
            grip[a:b] = -1.0
        z = np.full(n, 0.10)
        for a, b in ((12, 28), (47, 63)):
            z[a:b] = 0.20                                    # lifts between closes
        raw = np.zeros((n, 7)); raw[:, -1] = grip
        prop = np.zeros((n, 8)); prop[:, 2] = z
        words = 128 - text_pad
        torch.save({"latent": torch.randn(n, 48, 1, 4, 4, generator=g),
                    "video_latent": torch.randn(n, 48, 3, 4, 4, generator=g),
                    "video_valid": torch.ones(n, 9, dtype=torch.bool),
                    "text": torch.cat((torch.randn(words, TEXT, generator=g), torch.zeros(text_pad, TEXT))),
                    "text_valid": torch.tensor([True] * words + [False] * text_pad),
                    "proprio": torch.randn(n, 8, generator=g), "actions": torch.randn(n, 7, generator=g),
                    "actions_raw": torch.tensor(raw), "action_valid": torch.ones(n, dtype=torch.bool),
                    "proprio_raw": torch.tensor(prop), "joint_action": torch.tensor(np.c_[np.zeros((n, 7)), grip])},
                   d / "encodings.pt")
        (d / "COMPLETE.json").write_text("{}")
        recs.append({"episode_id": eid, "task": task, "split": "train", "length": n, "N": 2})
        events[task][eid] = episode_events(grip, np.ones(n, bool), prop[:, :3], V3C)
    (root / "RECORDS.json").write_text(json.dumps(recs))
    ev_files = []
    for task, eps in events.items():
        p = tmp / f"events_{task}_v3c.json"
        p.write_text(json.dumps({"rule": str(V3C), "episodes": eps}))
        ev_files.append(str(p))
    base = tmp / "libero_optional_idm_2cam224.pt"
    base.write_bytes(b"x")
    (tmp / "libero_optional_idm_2cam224.pt.ok").write_text("ok")
    common = (f"data.roots=[{root}] data.tasks=[PickXtimes,BinFill] model.base={base} model.stats= "
              f"schedule.frame_epochs=20 schedule.export_at_epochs=[20]")
    lines = {"robomme_r2_ar": common,
             "robomme_r2_arprop": common + " history.variant=arprop history.event_max=32 history.lag=0 "
             "history.event_delta=0.012 history.event_min_path=0.015 history.event_provisional=0.002 "
             f"data.events=[{','.join(ev_files)}]",
             "robomme_r2_clock": common + " history.variant=arclk history.event_max=32"}
    return root, ev_files, lines


def setup(monkeypatch, tmp, lines):
    monkeypatch.setattr(rr, "queue_sets", lambda run: lines[run].split())
    monkeypatch.setattr(rr, "BASE_OK", tmp / "libero_optional_idm_2cam224.pt.ok")
    monkeypatch.setattr(rr, "F", tmp / "out")


def test_three_arms_ready(tmp_path, monkeypatch):
    _, _, lines = make(tmp_path)
    setup(monkeypatch, tmp_path, lines)
    for run in ("robomme_r2_ar", "robomme_r2_arprop", "robomme_r2_clock"):
        assert rr.main([run]) == 0
        res = json.loads((tmp_path / "out" / f"READY_arprop_{run}").read_text())
        assert res["episodes"] == {"PickXtimes": 2, "BinFill": 2}
        assert res["samples"]["with_history_entries"] > 0
        assert not (tmp_path / "out" / f"READY_FAILED_{run}").exists()
    res = json.loads((tmp_path / "out" / "READY_arprop_robomme_r2_arprop").read_text())
    assert "equal to the one re-derived" in res["events"]


def test_changed_events_file_fails(tmp_path, monkeypatch):
    _, ev_files, lines = make(tmp_path)
    v = json.loads(Path(ev_files[0]).read_text())
    eid = next(iter(v["episodes"]))
    v["episodes"][eid] = v["episodes"][eid][:-1]
    Path(ev_files[0]).write_text(json.dumps(v))
    setup(monkeypatch, tmp_path, lines)
    assert rr.main(["robomme_r2_arprop"]) == 1
    assert "differ" in (tmp_path / "out" / "READY_FAILED_robomme_r2_arprop").read_text()
    assert not (tmp_path / "out" / "READY_arprop_robomme_r2_arprop").exists()


def test_no_base_marker_and_long_text_fail(tmp_path, monkeypatch):
    _, _, lines = make(tmp_path, text_pad=20)
    setup(monkeypatch, tmp_path, lines)
    assert rr.main(["robomme_r2_clock"]) == 1
    assert "not padding" in (tmp_path / "out" / "READY_FAILED_robomme_r2_clock").read_text()
    (tmp_path / "libero_optional_idm_2cam224.pt.ok").unlink()
    assert rr.main(["robomme_r2_ar"]) == 1
    assert "LIBERO base" in (tmp_path / "out" / "READY_FAILED_robomme_r2_ar").read_text()
