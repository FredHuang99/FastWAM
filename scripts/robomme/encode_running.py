"""12-18 (Opus): the robomme_encode.py processes running in this container, one line each: '<GPU> <kind> <task>'
(kind off = official, g200 = generated with --limit, gen = generated, all). robomme_encode_h100.sh reads this when it
starts, so a restarted scheduler takes over the jobs its previous run left going instead of starting them twice.
  /opt/mwam/bin/python scripts/robomme/encode_running.py"""
import os


def main():
    for pid in sorted((p for p in os.listdir("/proc") if p.isdigit()), key=int):
        try:
            with open(f"/proc/{pid}/cmdline", "rb") as f:
                argv = [a.decode(errors="replace") for a in f.read().split(b"\0") if a]
            with open(f"/proc/{pid}/environ", "rb") as f:
                env = dict(e.decode(errors="replace").split("=", 1) for e in f.read().split(b"\0") if b"=" in e)
        except OSError:
            continue
        if len(argv) < 2 or "python" not in os.path.basename(argv[0]) or not argv[1].endswith("robomme_encode.py"):
            continue

        def get(k):
            return argv[argv.index(k) + 1] if k in argv[:-1] else ""
        kind = "off" if "dense_robomme_off_" in get("--out") else ("g200" if "--limit" in argv else "gen")
        print(env.get("CUDA_VISIBLE_DEVICES", "?"), kind, get("--tasks") or "?")


if __name__ == "__main__":
    main()
