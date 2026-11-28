#!/usr/bin/env python3
"""Card 36 A100 fallback gate. User 11-29 00:5x ("中午 12 点没修好就挪"): if the A40 cannot judge card 36 by 11-29
12:00 (+0800), card 36's verdict (swapT_ow e30 against swapT_arprop_h2 e30, swap_T 1-100) is evaluated on the A100 with
BOTH arms there (A100 class; v22_verdict.py c36_a100). Written 11-29 01:06 (Opus); criterion revised 11-29 04:xx.
Why the revision: GPUs 4-7 'GPU requires reset' needs an administrator (no sudo for the user; nvidia-smi -r returns
"Not Supported" -> a reboot), so they stay [N/A] for a while, but GPUs 0-3 were freed by their other users and the A40
pool is running our work again on them. So the question is not "are all 8 GPUs healthy" (they will not be) but "is the
A40 producing card 36's verdict". Runs on the A100 (pool5 cpu lane). Sleeps until 11-29 12:00 +0800 (a line every 10
minutes, so the pool does not take it for stalled), then reads the A40's latest results snapshot (git fetch
origin results-a40):
  no fallback (exit 3)  the A40 has judged card 36 (snap/fullft/V22_C36.json has a verdict that is not WAIT), OR it is
                        actively evaluating it (any of A40-v22-swapT_ow-s0..s9 or A40-V22-C36-verdict running/done in
                        snap/report/STATES.tsv) -- let the A40 finish, it is the registered machine and faster than a
                        fresh 10 h A100 run; card 36 is judged on the A40 as registered
  fallback (exit 0)     otherwise: the A40 has neither judged card 36 nor started its MAIN (export never arrived / eval
                        stalled), or the snapshot is stale (> 90 min) or unreadable within 30 minutes (fail-safe toward
                        the user's "move it" preference)
Writes outputs/fullft/C36FB_GATE.json (fallback true/false, why, snapshot time); v22_gate.py reads it: after a
fallback, card 36's verdict is the A100 one (the A40's, if it lands later, is described only).
  python3 scripts/fullft/c36fb_gate.py [--now]     (--now: skip the wait; for a check by hand)
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

R = Path(__file__).resolve().parents[2]
OUT = R / "outputs/fullft/C36FB_GATE.json"
REF = "refs/remotes/origin/results-a40"
BJ = timezone(timedelta(hours=8))
AT = datetime(2026, 11, 29, 12, 0, tzinfo=BJ)
FRESH_S = 90 * 60


def say(msg):
    print(f"[c36fb-gate] {datetime.now(BJ):%F %T} {msg}", flush=True)


def git(*a):
    return subprocess.run(["git", "-c", "safe.directory=*", "-C", str(R), *a], capture_output=True, text=True,
                          timeout=300)


def snap(path):
    r = git("show", f"{REF}:{path}")
    return r.stdout if r.returncode == 0 and r.stdout.strip() else None


def a40_state():
    """(fallback: bool, why, snapshot time) or None when no snapshot can be read. Fallback is NOT needed if the A40
    has judged card 36 or is actively evaluating it; fail-safe toward fallback when the snapshot is stale or card 36
    is not progressing on the A40."""
    if git("fetch", "-q", "origin", f"+results-a40:{REF}").returncode != 0:
        return None
    t = git("log", "-1", "--format=%ct", REF)
    if t.returncode != 0 or not t.stdout.strip():
        return None
    when = int(t.stdout.strip())
    stamp = datetime.fromtimestamp(when, BJ).strftime("%F %T")
    if time.time() - when > FRESH_S:
        return True, f"the A40's latest snapshot is {(time.time() - when) / 60:.0f} min old (> 90): cannot confirm it is judging card 36", stamp
    vj = snap("snap/fullft/V22_C36.json")
    if vj:
        try:
            verdict = json.loads(vj).get("verdict", "")
            if verdict and not verdict.startswith("WAIT"):
                return False, f"the A40 has judged card 36 (V22_C36 verdict: {verdict})", stamp
        except json.JSONDecodeError:
            pass
    active = [c[0] for line in (snap("snap/report/STATES.tsv") or "").splitlines()
              for c in [line.split("\t")]
              if len(c) >= 2 and (c[0].startswith("A40-v22-swapT_ow-s") or c[0] == "A40-V22-C36-verdict")
              and c[1] in ("running", "done")]
    if active:
        return False, f"the A40 is evaluating card 36 ({len(active)} of its MAIN/verdict tasks running or done)", stamp
    return True, "the A40 has neither judged card 36 nor started its MAIN evaluation (export not ready / eval stalled)", stamp


def main():
    if "--now" not in sys.argv:
        last = 0.0
        while datetime.now(BJ) < AT:
            if time.time() - last >= 600:
                say(f"waiting until {AT:%F %H:%M} +0800 ({(AT - datetime.now(BJ)).total_seconds() / 3600:.1f} h left)")
                last = time.time()
            time.sleep(30)
    state, t0 = None, time.time()
    while state is None and time.time() - t0 < 1800:
        state = a40_state()
        if state is None:
            say("the A40's results snapshot cannot be read yet; retry in 2 min")
            time.sleep(120)
    if state is None:
        fallback, why, stamp = True, "no A40 snapshot readable in 30 minutes (fail-safe: fall back)", None
    else:
        fallback, why, stamp = state
    rep = {"card": 36, "rule": "user 11-29: if the A40 cannot judge card 36 by 11-29 12:00, card 36 on the A100 (both arms)",
           "checked": datetime.now(BJ).strftime("%F %T"), "fallback": fallback, "why": why, "a40_snapshot": stamp}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rep, indent=1, ensure_ascii=False) + "\n")
    say(f"{why} -> {'FALLBACK: card 36 on the A100 (exit 0)' if fallback else 'A40 is handling card 36: no fallback (exit 3)'}")
    return 0 if fallback else 3


if __name__ == "__main__":
    sys.exit(main())
