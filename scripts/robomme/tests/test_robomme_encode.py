"""robomme_encode.py without the real VAE / T5 (they run on the 5090): clip indices and padding, the episode loop with
fake encoders (shapes, valid masks, raw proprio / actions, splits, resume, events copy). The image pipeline itself
needs torchvision and Fast-WAM's dataset code; it is tested only where torchvision is installed.
  python3 -m pytest -q -p no:cacheprovider scripts/robomme/tests"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
torch = pytest.importorskip("torch")

REPO = Path(__file__).resolve().parents[3]


@pytest.fixture()
def mod():
    spec = importlib.util.spec_from_file_location("robomme_encode", REPO / "scripts/robomme/robomme_encode.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    yield m
    sys.modules.pop("robomme_encode", None)


def test_clip_indices(mod):
    assert mod.OFFSETS == [0, 4, 8, 12, 16, 20, 24, 28, 32]
    idx, ok = mod.clip_indices(0, 100, "repeat")
    assert idx == mod.OFFSETS and all(ok)
    idx, ok = mod.clip_indices(90, 100, "repeat")                  # 90, 94, 98, then past the end
    assert idx == [90, 94, 98] + [99] * 6 and ok == [True] * 3 + [False] * 6
    idx, ok = mod.clip_indices(99, 100, "zero")
    assert idx == [99] + [None] * 8 and ok == [True] + [False] * 8


class FakeEncoders:
    seen = []

    def __init__(self, cfg, device):
        pass

    def frames(self, images):
        return images.mean(dim=(1, 2, 3)).view(-1, 1, 1, 1, 1).expand(-1, 48, 1, 2, 4).clone()

    def clips(self, clips):
        FakeEncoders.seen.append(clips[:, 0, :, 0, 0].clone())      # [B, 9]: the first pixel of each frame
        return clips.mean(dim=(1, 3, 4))[:, :3].view(-1, 1, 3, 1, 1).expand(-1, 48, 3, 2, 4).clone()

    def prompt(self, goal):
        valid = torch.zeros(128, dtype=torch.bool)
        valid[:len(goal.split())] = True
        return torch.ones(128, 16) * valid[:, None], valid


def _convert(tmp_path, n_eps=11, length=40, keep_video=False):
    conv = tmp_path / "convert"
    rows = []
    for k in range(n_eps):
        task = "PickXtimes"
        (conv / task).mkdir(parents=True, exist_ok=True)
        f = conv / task / f"episode_{k:07d}.npz"
        frames = np.zeros((length, 16, 16, 3), np.uint8)
        for t in range(length):
            frames[t] = t                                           # the frame index as its colour
        extra = {}
        if keep_video:                                              # --keep-video conversions (H-23): 5 demo rows first
            demo = np.zeros(length, bool)
            demo[:5] = True
            extra = {"is_video_demo": demo, "action_recorded": ~demo}
        np.savez(f, front_rgb=frames, wrist_rgb=frames, eef_state=np.full((length, 6), 0.5, np.float32),
                 gripper_state=np.full((length, 2), 0.04, np.float32), eef_action=np.ones((length, 7), np.float32),
                 action_valid=np.ones(length, bool) if not keep_video else ~extra["is_video_demo"],
                 joint_state=np.zeros((length, 7), np.float32), joint_action=np.zeros((length, 8), np.float32), **extra)
        f.with_suffix(".json").write_text(json.dumps({"goal": "pick up the red cube two times"}))
        rows.append({"episode_id": f"{task}/episode_{k:07d}", "task": task, "split": "train", "robomme_split": "train",
                     "N": 2, "length": length, "seed": 1000 + k, "difficulty": "easy",
                     "file": f"{task}/episode_{k:07d}.npz"})
    (conv / "RECORDS.json").write_text(json.dumps(rows))
    (conv / "IDENTITY.json").write_text(json.dumps({"commit": "x"}))
    (conv / "events_PickXtimes.json").write_text(json.dumps({"rule": "EventRule()", "episodes": {}}))
    if keep_video:
        (conv / "events_v4_PickXtimes.json").write_text(json.dumps({"rule": "v4", "episodes": {}}))
    root = tmp_path / "rt"
    root.mkdir()
    (root / "IDENTITY.json").write_text(json.dumps({"config": {"paths": {}}}))
    return conv, root


def _image(front, wrist):                                           # stands in for the torchvision pipeline
    x = torch.from_numpy(np.concatenate([front, wrist], axis=2)).permute(0, 3, 1, 2).float()
    return x / 255.0 * 2 - 1


def test_episode_loop(mod, tmp_path, monkeypatch):
    conv, root = _convert(tmp_path)
    monkeypatch.setattr(mod, "Encoders", FakeEncoders)
    monkeypatch.setattr(mod, "libero_image", _image)
    monkeypatch.setattr(mod, "image_selftest", lambda: True)
    monkeypatch.setattr(mod, "pipeline_check",
                        lambda enc, r, report: report.update(last_clip={"repeat": [True, 0.0]}) or True)
    out = tmp_path / "out"
    assert mod.main(["--convert", str(conv), "--out", str(out), "--check-root", str(root), "--batch", "3"]) == 0
    recs = json.loads((out / "RECORDS.json").read_text())
    assert len(recs) == 11 and [r["split"] for r in recs] == ["train"] * 9 + ["val", "train"]
    e = torch.load(out / "cache/PickXtimes_episode_0000000/encodings.pt", weights_only=True)
    assert e["latent"].shape == (40, 48, 1, 2, 4) and e["video_latent"].shape == (40, 48, 3, 2, 4)
    assert e["video_valid"].shape == (40, 9) and e["video_valid"][0].all()
    assert e["video_valid"][39].tolist() == [True] + [False] * 8 and e["video_valid"][30].tolist() == [True] * 3 + [False] * 6
    assert "proprio" not in e and "actions" not in e
    assert e["proprio_raw"].shape == (40, 8) and float(e["proprio_raw"][0, 6]) == pytest.approx(0.04)
    assert e["actions_raw"].shape == (40, 7) and e["text"].shape == (128, 16) and int(e["text_valid"].sum()) == 7
    # the clip of the last anchor repeats the last frame (colour 39): every one of its 9 frames
    last = torch.cat(FakeEncoders.seen)[39]
    assert torch.allclose(last, torch.full((9,), 39 / 255.0 * 2 - 1))
    assert torch.allclose(torch.cat(FakeEncoders.seen)[0], torch.tensor([t / 255.0 * 2 - 1 for t in mod.OFFSETS]))
    assert (out / "events/events_PickXtimes.json").exists()
    assert "is_video_demo" not in e and "action_recorded" not in e
    ident = json.loads((out / "IDENTITY.json").read_text())
    assert ident["clip"]["padding"] == "repeat" and ident["episodes"] == 11
    # resume: finished episodes are not encoded again
    before = (out / "cache/PickXtimes_episode_0000003/encodings.pt").stat().st_mtime_ns
    FakeEncoders.seen = []
    assert mod.main(["--convert", str(conv), "--out", str(out), "--check-root", str(root)]) == 0
    assert FakeEncoders.seen == [] and (out / "cache/PickXtimes_episode_0000003/encodings.pt").stat().st_mtime_ns == before


def test_keep_video_rows_carried(mod, tmp_path, monkeypatch):
    """12-17: a --keep-video conversion's is_video_demo / action_recorded reach the cache, and its v4 events file is
    copied next to the rule-A one; a plain conversion's cache has neither key (test_episode_loop)."""
    conv, root = _convert(tmp_path, n_eps=2, keep_video=True)
    monkeypatch.setattr(mod, "Encoders", FakeEncoders)
    monkeypatch.setattr(mod, "libero_image", _image)
    monkeypatch.setattr(mod, "image_selftest", lambda: True)
    monkeypatch.setattr(mod, "pipeline_check",
                        lambda enc, r, report: report.update(last_clip={"repeat": [True, 0.0]}) or True)
    out = tmp_path / "out"
    assert mod.main(["--convert", str(conv), "--out", str(out), "--check-root", str(root)]) == 0
    e = torch.load(out / "cache/PickXtimes_episode_0000000/encodings.pt", weights_only=True)
    assert e["is_video_demo"].dtype == torch.bool and e["is_video_demo"][:5].all() and not e["is_video_demo"][5:].any()
    assert e["action_recorded"].tolist() == (~e["is_video_demo"]).tolist()
    assert e["action_valid"].tolist() == (~e["is_video_demo"]).tolist()
    assert (out / "events/events_v4_PickXtimes.json").exists() and (out / "events/events_PickXtimes.json").exists()


def test_failed_check_encodes_nothing(mod, tmp_path, monkeypatch):
    conv, root = _convert(tmp_path, n_eps=2)
    monkeypatch.setattr(mod, "Encoders", FakeEncoders)
    monkeypatch.setattr(mod, "pipeline_check", lambda enc, r, report: False)
    monkeypatch.setattr(mod, "image_selftest", lambda: True)
    out = tmp_path / "out"
    assert mod.main(["--convert", str(conv), "--out", str(out), "--check-root", str(root)]) == 1
    assert not (out / "cache").exists() and (out / "IDENTITY.json").exists()


def test_libero_image_pipeline(mod):
    pytest.importorskip("torchvision")
    sys.path.insert(0, str(REPO / "src"))
    pytest.importorskip("fastwam.datasets.dataset_utils")
    f = np.full((3, 256, 256, 3), 255, np.uint8)
    w = np.zeros((3, 256, 256, 3), np.uint8)
    x = mod.libero_image(f, w)
    assert x.shape == (3, 3, 224, 448)
    assert torch.allclose(x[..., :224], torch.ones(1)) and torch.allclose(x[..., 224:], -torch.ones(1))


def test_robomme_reference_check(mod, tmp_path, monkeypatch):
    """12-17 23:1x: --check-robomme / --check-convert (the H100, no RoboTwin raw data): a cache made by this script
    from the same conversion passes; a cache whose latent differs stops the run before anything is encoded."""
    conv, root = _convert(tmp_path, n_eps=3)
    monkeypatch.setattr(mod, "Encoders", FakeEncoders)
    monkeypatch.setattr(mod, "libero_image", _image)
    monkeypatch.setattr(mod, "image_selftest", lambda: True)
    monkeypatch.setattr(mod, "pipeline_check",
                        lambda enc, r, report: report.update(last_clip={"repeat": [True, 0.0]}) or True)
    monkeypatch.setattr(mod, "numerical", lambda: {"vae_atol": 1e-5, "vae_rtol": 1e-5})
    ref = tmp_path / "ref"
    assert mod.main(["--convert", str(conv), "--out", str(ref), "--check-root", str(root)]) == 0
    monkeypatch.setattr(mod, "pipeline_check", lambda *a: (_ for _ in ()).throw(AssertionError("RoboTwin check used")))
    out = tmp_path / "out"
    args = ["--convert", str(conv), "--out", str(out), "--check-root", str(root),
            "--check-robomme", str(ref), "--check-convert", str(conv)]
    assert mod.main(args) == 0
    ident = json.loads((out / "IDENTITY.json").read_text())
    rc = ident["check"]["robomme_check"]
    assert len(rc["episodes"]) == 2 and all(e["latent0"][0] and e["clip0"][0] and e["clip_last"][0] for e in rc["episodes"])
    first = sorted((ref / "cache").iterdir())[0] / "encodings.pt"
    clean = torch.load(first, weights_only=True)

    def run(change, name):
        e = {k: v.clone() for k, v in clean.items()}
        change(e)
        torch.save(e, first)
        return mod.main(["--convert", str(conv), "--out", str(tmp_path / name), "--check-root", str(root),
                         "--check-robomme", str(ref), "--check-convert", str(conv)])

    def step(x):
        return mod.bf16_step(float(x.abs().max()))
    # 12-18: another GPU's cache differs by a few bf16 steps (the H100 against the 5090: 1-3) -> passes
    assert run(lambda e: e.__setitem__("latent", e["latent"] + step(e["latent"][0])), "out_step") == 0
    def some(e, k=3):                       # a tenth of each clip's values k steps off, as noise from another GPU looks
        v = e["video_latent"].clone()
        for a in range(v.shape[0]):
            flat = v[a].view(-1)
            flat[::10] -= k * step(v[a])
        e["video_latent"] = v
    assert run(some, "out_3") == 0
    # the same 3 steps on EVERY value is a shift, not noise: rel L2 above 1 % -> stops
    assert run(lambda e: e.__setitem__("video_latent", e["video_latent"] - 3 * step(e["video_latent"][0])), "out_3all") == 1
    # a different image pipeline moves every value: 5 % off everywhere, or 1.0 added -> stops before encoding
    assert run(lambda e: e.__setitem__("video_latent", e["video_latent"] * 1.05), "out_scale") == 1
    assert run(lambda e: e.__setitem__("latent", e["latent"] + 1.0), "out2") == 1
    out2 = tmp_path / "out2"
    assert not (out2 / "cache").exists() or not any((out2 / "cache").iterdir())
    ident = json.loads((out2 / "IDENTITY.json").read_text())
    assert ident["check"]["robomme_check"]["cross_machine"] == {"bf16_steps": 4, "rel_l2": 0.01}
    torch.save(clean, first)


def test_cross_machine_compare(mod):
    """12-18: the H100's numbers against the 5090's (1-3 bf16 steps at values 2-8) pass; one wrong resize does not."""
    num = {"vae_atol": 0.002, "vae_rtol": 0.002}
    g = torch.Generator().manual_seed(0)
    b = (torch.randn(48, 3, 28, 56, generator=g) * 1.5).to(torch.bfloat16).float()
    assert mod.bf16_step(3.0) == 2 ** -6 and mod.bf16_step(5.0) == 2 ** -5
    a = b.clone()
    flip = torch.rand(b.shape, generator=g) < 0.3                     # 30 % of values one bf16 step off
    a[flip] += torch.tensor([mod.bf16_step(abs(v)) if v != 0 else 0.0 for v in b[flip].tolist()])
    c = mod.compare(a, b, num)
    assert c["ok"] and not c["recipe"] and c["steps"] <= 1.01 and c["rel_l2"] < 0.004
    assert mod.compare(b, b, num)["recipe"] and mod.compare(b, b, num)["steps"] == 0
    shifted = torch.roll(b, 1, dims=-1)                                # one latent column over (~8 image pixels)
    assert not mod.compare(shifted, b, num)["ok"]
    assert not mod.compare(b * 1.02, b, num)["ok"]                     # 2 % everywhere: rel L2 above 1 %


def test_two_encoders_share_a_task(mod, tmp_path, monkeypatch):
    """12-18: a claim held by a live process is waited for (its episode is not encoded twice); a claim whose process
    is gone is taken over; --limit takes the first N rows in RECORDS order (the 5090's first-200 copy sends the same)."""
    import os
    import socket
    import subprocess
    import threading
    conv, root = _convert(tmp_path, n_eps=5)
    monkeypatch.setattr(mod, "Encoders", FakeEncoders)
    monkeypatch.setattr(mod, "libero_image", _image)
    monkeypatch.setattr(mod, "image_selftest", lambda: True)
    monkeypatch.setattr(mod, "pipeline_check",
                        lambda enc, r, report: report.update(last_clip={"repeat": [True, 0.0]}) or True)
    monkeypatch.setattr(mod, "WAIT_S", 0.1)
    ref = tmp_path / "ref"
    assert mod.main(["--convert", str(conv), "--out", str(ref), "--check-root", str(root), "--limit", "3"]) == 0
    recs = json.loads((ref / "RECORDS.json").read_text())
    assert [r["episode_id"] for r in recs] == [f"PickXtimes/episode_{k:07d}" for k in range(3)]
    out = tmp_path / "out"
    c = out / "cache"
    for k in (1, 2):
        (c / f"PickXtimes_episode_{k:07d}").mkdir(parents=True)
    dead = subprocess.Popen(["true"])
    dead.wait()
    (c / "PickXtimes_episode_0000001/.claim").write_text(f"{socket.gethostname()} {dead.pid}")   # gone: taken over
    live = subprocess.Popen(["sleep", "30"])
    (c / "PickXtimes_episode_0000002/.claim").write_text(f"{socket.gethostname()} {live.pid}")   # alive: waited for
    marker = torch.zeros(1)

    def other():                                    # the other encoder finishes episode 2 a moment later
        import time
        time.sleep(0.5)
        e = torch.load(ref / "cache/PickXtimes_episode_0000002/encodings.pt", weights_only=True)
        e["marker"] = marker
        torch.save(e, c / "PickXtimes_episode_0000002/encodings.pt")
        (c / "PickXtimes_episode_0000002/COMPLETE.json").write_text("{}\n")
        (c / "PickXtimes_episode_0000002/.claim").unlink()
    th = threading.Thread(target=other)
    th.start()
    try:
        assert mod.main(["--convert", str(conv), "--out", str(out), "--check-root", str(root)]) == 0
    finally:
        th.join()
        live.kill()
    assert len(list(c.glob("*/COMPLETE.json"))) == 5 and not list(c.glob("*/.claim")) and not list(c.glob("*/*.tmp"))
    assert "marker" in torch.load(c / "PickXtimes_episode_0000002/encodings.pt", weights_only=True)   # not redone
    assert "marker" not in torch.load(c / "PickXtimes_episode_0000001/encodings.pt", weights_only=True)
    assert len(json.loads((out / "RECORDS.json").read_text())) == 5
    assert mod.claim(c / "PickXtimes_episode_0000000") and (c / "PickXtimes_episode_0000000/.claim").read_text() == \
        f"{socket.gethostname()} {os.getpid()}"
