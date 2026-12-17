"""12-18: cache_relay.py's two-part RoboMME transfer against a fake huggingface_hub (a folder stands in for the repo):
put; get; rm only with the receiver's verified manifest and only RoboMME roots; the second part with --known (only
new / changed files go up) merged on the receiver with get --into and checked as a whole.
  python3 -m pytest -q scripts/robomme/tests/test_cache_relay_robomme.py"""
import fnmatch
import importlib.util
import json
import shutil
import sys
import types
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]


def fake_hub(remote: Path, calls: list):
    m = types.ModuleType("huggingface_hub")

    class CommitOperationDelete:
        def __init__(self, path_in_repo):
            self.path_in_repo = path_in_repo

    class Entry:
        def __init__(self, path, size):
            self.path, self.size = path, size

    class HfApi:
        def create_repo(self, *a, **k):
            pass

        def upload_folder(self, repo_id, repo_type, folder_path, path_in_repo, allow_patterns=None, ignore_patterns=(),
                          commit_message=""):
            sent = []
            for p in sorted(Path(folder_path).rglob("*")):
                if not p.is_file():
                    continue
                rel = p.relative_to(folder_path).as_posix()
                if any(fnmatch.fnmatch(rel, pat) for pat in ignore_patterns):
                    continue
                if allow_patterns is not None and not any(fnmatch.fnmatch(rel, pat) for pat in allow_patterns):
                    continue
                dst = remote / path_in_repo / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(p, dst)
                sent.append(rel)
            calls.append(("upload_folder", path_in_repo, sent))

        def upload_file(self, path_or_fileobj, path_in_repo, repo_id, repo_type, commit_message=""):
            dst = remote / path_in_repo
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(path_or_fileobj, dst)

        def list_repo_tree(self, repo, repo_type, recursive=True):
            return [Entry(p.relative_to(remote).as_posix(), p.stat().st_size) for p in remote.rglob("*") if p.is_file()]

        def create_commit(self, repo_id, repo_type, operations, commit_message=""):
            for op in operations:
                shutil.rmtree(remote / op.path_in_repo.rstrip("/"))
            calls.append(("delete", [op.path_in_repo for op in operations]))

        def super_squash_history(self, repo_id, repo_type):
            calls.append(("squash",))

    def hf_hub_download(repo, filename, repo_type, force_download=False):
        p = remote / filename
        if not p.exists():
            raise FileNotFoundError(filename)
        return str(p)

    def snapshot_download(repo, repo_type, allow_patterns, local_dir):
        for p in remote.rglob("*"):
            rel = p.relative_to(remote).as_posix()
            if p.is_file() and any(fnmatch.fnmatch(rel, pat) for pat in allow_patterns):
                dst = Path(local_dir) / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(p, dst)
    m.HfApi, m.CommitOperationDelete, m.hf_hub_download, m.snapshot_download = HfApi, CommitOperationDelete, \
        hf_hub_download, snapshot_download
    return m


def root_with(d: Path, n: int):
    rows = []
    for k in range(n):
        e = d / "cache" / f"T_episode_{k:07d}"
        e.mkdir(parents=True, exist_ok=True)
        if not (e / "encodings.pt").exists():
            (e / "encodings.pt").write_bytes(bytes([k]) * (1000 + k))
            (e / "COMPLETE.json").write_text("{}\n")
            (e / "NORM.json").write_text('{"sha256": "s"}\n')
        rows.append({"episode_id": f"T/episode_{k:07d}"})
    (d / "RECORDS.json").write_text(json.dumps(rows))
    (d / "CACHE.json").write_text(json.dumps({"episodes": n}))
    (d / ".claim_leftover").write_text("x")                     # hidden: never sent
    return d


def test_two_part_transfer_and_rm(tmp_path, monkeypatch):
    remote, calls = tmp_path / "remote", []
    remote.mkdir()
    monkeypatch.setitem(sys.modules, "huggingface_hub", fake_hub(remote, calls))
    spec = importlib.util.spec_from_file_location("cache_relay", REPO / "scripts/fullft/cache_relay.py")
    cr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cr)
    monkeypatch.chdir(tmp_path)

    def run(*argv):
        monkeypatch.setattr(sys, "argv", ["cache_relay.py", *argv])
        try:
            cr.main()
        except SystemExit as e:
            return e.code or 0
        return 0
    N = "dense_robomme_g16_T_v1"
    src = root_with(tmp_path / "h100" / N, 2)
    assert run("put", str(src), "--name", N) == 0
    assert (src / f".relayed_{N}.json").exists() and (remote / N / cr.MANIFEST).exists()
    assert not (remote / N / ".claim_leftover").exists()
    recv = tmp_path / "h200"
    assert run("get", "--name", N, "--dest", str(recv)) == 0
    # rm: never another kind of root; never when the receiver's manifest differs; otherwise delete + squash
    assert run("rm", "--name", "dense_press_button_v1", "--expect", str(recv / N / cr.MANIFEST)) == 2
    other = tmp_path / "other.json"
    other.write_text(json.dumps({"files": {}}))
    assert run("rm", "--name", N, "--expect", str(other)) == 2 and (remote / N).exists()
    assert run("rm", "--name", N, "--expect", str(recv / N / cr.MANIFEST)) == 0
    assert not (remote / N).exists() and ("squash",) in calls
    # part two: 4 episodes now; only the 2 new ones and the changed top files go up
    root_with(src, 4)
    assert run("put", str(src), "--name", N + "__rest", "--known", str(src / f".relayed_{N}.json")) == 0
    sent = [c for c in calls if c[0] == "upload_folder"][-1][2]
    assert sorted(sent) == sorted(["RECORDS.json", "CACHE.json"] + [f"cache/T_episode_{k:07d}/{f}" for k in (2, 3)
                                                                     for f in ("encodings.pt", "COMPLETE.json", "NORM.json")])
    assert run("get", "--name", N + "__rest", "--dest", str(tmp_path / "stage"), "--into", str(recv / N)) == 0
    assert len(list((recv / N / "cache").glob("*/COMPLETE.json"))) == 4
    assert run("verify", str(recv / N)) == 0
    assert run("rm", "--name", N + "__rest", "--expect", str(recv / N / cr.MANIFEST)) == 0
    assert not (remote / (N + "__rest")).exists()
    # a damaged file on the receiver is caught by verify
    (recv / N / "cache/T_episode_0000003/encodings.pt").write_bytes(b"x")
    assert run("verify", str(recv / N)) == 1
