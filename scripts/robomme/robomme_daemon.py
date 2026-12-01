"""RoboMME resident client (plan v23 automation item 7, 12-01 Opus). Runs ONLY inside RoboMME's own image, started once
by the user on the 5090 host and kept running (docker run -d --restart unless-stopped --network container:mwam5090 ...);
after that, RoboMME evaluations are ordinary 5090-queue tasks (scripts/robomme/robomme_eval_5090.sh in mwam5090).
Loop, every --poll seconds:
  * a presence ping to 127.0.0.1:<port + 1> (a queue condition, robomme_presence.py, listens there briefly to see that
    this container is up; nothing is sent back)
  * connect to the policy server on 127.0.0.1:<port> (multiprocessing.connection, authkey $MWAM_RPC_KEY); refused ->
    nothing to do; connected -> {"cmd": "job"} returns the job and the CURRENT client code of mwam5090's checkout
    (scripts/robomme/robomme_client.py), which is loaded here and runs the job (run_job: every episode's row goes back
    to the server, which writes episodes.jsonl / SUMMARY.json inside mwam5090), then the server closes.
No fastwam import; numpy + robomme only. Logs: docker logs mwam_robomme.
  uv run --no-sync python /cl/robomme_daemon.py --port 47613
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import socket
import sys
import tempfile
import time
import traceback


def say(*a):
    print(f"[robomme-daemon] {time.strftime('%F %T')}", *a, flush=True)


def main():
    from multiprocessing.connection import Client
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=47613)
    ap.add_argument("--poll", type=float, default=10.0)
    a = ap.parse_args()
    key = os.environ.get("MWAM_RPC_KEY", "").encode()
    if not key:
        raise SystemExit("MWAM_RPC_KEY is empty")
    say(f"up; policy port {a.port}, presence port {a.port + 1}, poll {a.poll:.0f} s")
    while True:
        try:
            with socket.create_connection(("127.0.0.1", a.port + 1), timeout=2) as s:
                s.sendall(b"robomme-daemon\n")
        except OSError:
            pass
        try:
            conn = Client(("127.0.0.1", a.port), family="AF_INET", authkey=key)
        except (ConnectionRefusedError, OSError):
            time.sleep(a.poll)
            continue
        except Exception as e:                                              # noqa: BLE001 (e.g. a key mismatch)
            say(f"connect failed: {type(e).__name__}: {e}")
            time.sleep(a.poll)
            continue
        try:
            import json
            import struct
            h = json.dumps({"cmd": "job"}).encode()
            conn.send_bytes(struct.pack(">I", len(h)) + h)
            m = conn.recv_bytes()
            (n,) = struct.unpack(">I", m[:4])
            reply = json.loads(m[4:4 + n].decode())
            job, src = reply.get("job"), reply.get("client_py") or ""
            if not job or not src:
                say("connected, but the server has no job: closing")
                h = json.dumps({"cmd": "close"}).encode()
                conn.send_bytes(struct.pack(">I", len(h)) + h)
                conn.recv_bytes()
            else:
                say(f"job {json.dumps(job)}")
                with tempfile.NamedTemporaryFile("w", suffix="_robomme_client.py", delete=False) as f:
                    f.write(src)
                spec = importlib.util.spec_from_file_location("robomme_client_job", f.name)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                res = mod.run_job(conn, job)
                say(f"job done: {json.dumps(res)}")
        except Exception:                                                   # noqa: BLE001 (the daemon keeps running)
            traceback.print_exc()
            say("job failed (above); waiting for the next one")
        finally:
            try:
                conn.close()
            except Exception:                                               # noqa: BLE001
                pass
        time.sleep(a.poll)


if __name__ == "__main__":
    sys.exit(main())
