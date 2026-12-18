"""12-19 (Opus; 8-GPU 5090 setup, step 5): download Hugging Face files into a bind-mounted folder from inside the
robomme image, as root, then hand them to the host user. Why root: the image's uv venv points at a Python under /root
(mode 700), so `docker run --user <uid>` cannot start it ("failed to canonicalize /app/.venv/bin/python3: Permission
denied", 12-19 03:09). Ownership goes back to --owner even when a download fails (partial files stay resumable).
  uv run --no-sync python /mwam/scripts/robomme/hf_fetch.py REPO --local-dir DIR [--files F ...] [--include GLOB] --owner UID:GID
"""
import argparse
import os

from huggingface_hub import hf_hub_download, snapshot_download


def give(path: str, owner: str) -> None:
    if not owner or not os.path.exists(path):
        return
    uid, gid = (int(x) for x in owner.split(":"))
    os.lchown(path, uid, gid)
    for root, dirs, files in os.walk(path):
        for n in dirs + files:
            os.lchown(os.path.join(root, n), uid, gid)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repo")
    ap.add_argument("--local-dir", required=True)
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--include", default="")
    ap.add_argument("--owner", default="")
    a = ap.parse_args()
    try:
        for f in a.files:
            p = hf_hub_download(a.repo, f, local_dir=a.local_dir)
            print(f"[hf_fetch] {a.repo} {f}: {os.path.getsize(p)} bytes", flush=True)
        if a.include:
            snapshot_download(a.repo, allow_patterns=[a.include], local_dir=a.local_dir)
            print(f"[hf_fetch] {a.repo} {a.include}: done", flush=True)
    finally:
        give(a.local_dir, a.owner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
