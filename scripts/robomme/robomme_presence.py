"""Is the RoboMME resident client (robomme_daemon.py) up? Listens on 127.0.0.1:<port> (mwam5090's network namespace,
which the client container shares) for at most --wait seconds; exit 0 as soon as the daemon's presence ping arrives,
1 otherwise. A 5090-queue condition (CPU, seconds).
  /opt/mwam/bin/python scripts/robomme/robomme_presence.py --port 47614 --wait 25
"""
import argparse
import socket
import sys

ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, default=47614)
ap.add_argument("--wait", type=float, default=25.0)
a = ap.parse_args()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
try:
    s.bind(("127.0.0.1", a.port))
except OSError:
    sys.exit(1)
s.listen(4)
s.settimeout(a.wait)
try:
    c, _ = s.accept()
    data = c.recv(64)
    c.close()
    sys.exit(0 if data.startswith(b"robomme-daemon") else 1)
except OSError:
    sys.exit(1)
finally:
    s.close()
