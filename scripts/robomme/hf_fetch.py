"""12-19 (Opus; 8-GPU 5090 setup, step 5): download Hugging Face files into a bind-mounted folder from inside the
robomme image, as root, then hand them to the host user. Why root: the image's uv venv points at a Python under /root
(mode 700), so `docker run --user <uid>` cannot start it ("failed to canonicalize /app/.venv/bin/python3: Permission
denied", 12-19 03:09). Ownership goes back to --owner even when a download fails (partial files stay resumable).
12-19 03:5x: the xet path stalled at 11.0 of 12.04 GB with a sparse .incomplete (apparent size full, blocks missing,
no write for 12 min), so the setup now sets HF_HUB_DISABLE_XET=1 (plain HTTP, resumed with Range requests). Here:
  - a sparse .incomplete (allocated < 99.9 % of its size) cannot be resumed by HTTP (the size says "done") -> removed;
  - a progress line every 60 s (bytes on disk of the files being downloaded), so the log shows whether it moves;
  - up to 6 tries per file (a timeout or a dropped connection resumes from the bytes already on disk).
  uv run --no-sync python /mwam/scripts/robomme/hf_fetch.py REPO --local-dir DIR [--files F ...] [--include GLOB] --owner UID:GID
"""
import argparse
import glob
import os
import threading
import time

from huggingface_hub import hf_hub_download, snapshot_download


def give(path: str, owner: str) -> None:
    if not owner or not os.path.exists(path):
        return
    uid, gid = (int(x) for x in owner.split(":"))
    os.lchown(path, uid, gid)
    for root, dirs, files in os.walk(path):
        for n in dirs + files:
            os.lchown(os.path.join(root, n), uid, gid)


def partials(local_dir: str) -> list:
    return glob.glob(os.path.join(local_dir, ".cache", "huggingface", "download", "**", "*.incomplete"), recursive=True)


def drop_sparse(local_dir: str) -> None:
    for p in partials(local_dir):
        st = os.stat(p)
        if st.st_size and st.st_blocks * 512 < 0.999 * st.st_size:
            print(f"[hf_fetch] {os.path.basename(p)[:40]}...: sparse ({st.st_blocks * 512 / 1e9:.2f} of {st.st_size / 1e9:.2f} GB "
                  f"written; left by the xet path) -> removed, the HTTP download starts it again", flush=True)
            os.remove(p)


def progress(local_dir: str, stop: threading.Event) -> None:
    last, t0 = None, time.time()
    while not stop.wait(60):
        # bytes written = min(size, allocated): a sparse xet file has size > allocated; XFS preallocates ahead of a
        # growing file (12-19 04:2x: 'on disk 8.58 GB, 0.0 MB/s' for minutes while the file grew inside 8 GiB)
        now = 0
        for p in partials(local_dir):
            try:
                st = os.stat(p)
            except FileNotFoundError:
                continue
            now += min(st.st_size, st.st_blocks * 512)
        rate = "" if last is None else f", {(now - last) / 60 / 1e6:.1f} MB/s"
        print(f"[hf_fetch] {time.strftime('%H:%M:%S')} UTC written {now / 1e9:.2f} GB{rate} ({(time.time() - t0) / 60:.0f} min)",
              flush=True)
        last = now


def fetch(fn, what: str, tries: int = 6):
    for k in range(1, tries + 1):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001 -- a timeout / reset resumes from what is on disk
            print(f"[hf_fetch] {what}: try {k}/{tries} failed: {type(e).__name__}: {str(e)[:160]}", flush=True)
            if k == tries:
                raise
            time.sleep(min(60, 10 * k))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repo")
    ap.add_argument("--local-dir", required=True)
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--include", default="")
    ap.add_argument("--owner", default="")
    a = ap.parse_args()
    print(f"[hf_fetch] {a.repo}: xet {'off' if os.environ.get('HF_HUB_DISABLE_XET') else 'on'}; endpoint "
          f"{os.environ.get('HF_ENDPOINT') or 'https://huggingface.co'}", flush=True)
    stop = threading.Event()
    threading.Thread(target=progress, args=(a.local_dir, stop), daemon=True).start()
    try:
        drop_sparse(a.local_dir)
        for f in a.files:
            p = fetch(lambda: hf_hub_download(a.repo, f, local_dir=a.local_dir), f)
            print(f"[hf_fetch] {a.repo} {f}: {os.path.getsize(p)} bytes", flush=True)
        if a.include:
            fetch(lambda: snapshot_download(a.repo, allow_patterns=[a.include], local_dir=a.local_dir), a.include)
            print(f"[hf_fetch] {a.repo} {a.include}: done", flush=True)
    finally:
        stop.set()
        give(a.local_dir, a.owner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
