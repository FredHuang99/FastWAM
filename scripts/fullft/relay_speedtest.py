"""12-17 23:5x (Opus): how fast can this machine upload to the relay (HF repo hhyfred/memwam-caches)?

The 5090 reaches the H100 only through NCL's jump host at ~3.2 MB/s (measured 23:42), and not NTU's network at all
(it is reached over Tailscale), so the generated RoboMME data may have to travel through the relay instead. This uploads
MB megabytes of random bytes (incompressible) as speedtest/<host>_<time>.bin and prints MB/s. The file stays on the
relay (MB of the 1,000 GB quota); nothing else is touched. The HF token is read by huggingface_hub from this container's
login; it is never printed or written.
  /opt/hf-tools/bin/python scripts/fullft/relay_speedtest.py [MB=1000]      (5090: /opt/hf-tools; H100 / H200: /opt/mwam)
"""
import os
import socket
import sys
import tempfile
import time

from huggingface_hub import HfApi

REPO = "hhyfred/memwam-caches"


def main() -> int:
    mb = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    host = socket.gethostname()
    name = f"speedtest/{host}_{time.strftime('%Y%m%d_%H%M%S')}.bin"
    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as f:
        for _ in range(mb):
            f.write(os.urandom(1_000_000))
        path = f.name
    try:
        t0 = time.time()
        HfApi().upload_file(path_or_fileobj=path, path_in_repo=name, repo_id=REPO, repo_type="model",
                            commit_message=f"relay speed test from {host}")
        dt = time.time() - t0
    finally:
        os.remove(path)
    print(f"[speedtest] {host}: {mb} MB uploaded to {REPO}/{name} in {dt:.0f} s = {mb / dt:.1f} MB/s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
