#!/usr/bin/env bash
# A40 CPU lane, 12-02 (Opus; plan v23 card 43 / RoboMME R2, moved off the 5090 while it is down, user 12-02 14:38
# "把任务offload或者rescheudle一下"). The record arm's events files (timely writer V3C) and check 30 for PickXtimes and
# BinFill: robomme_events_v3c.py over the dense root dense_robomme_v1 (the same 16-17 GB root the old H200 trains R1 on).
#   1 the dense root from the cache relay into outputs/memory_v2/press/ (cache_relay.py get, sha256 per file) unless a
#     verified copy is there -> .verified. Fetch failure: exit 2.
#   2 robomme_events_v3c.py --relay: writes outputs/fullft/events/events_<Task>_v3c.json and
#     outputs/fullft/ROBOMME_EVENTS_V3C.json, puts both on the diag relay (diag/robomme_v3c). Exit 0 PASS / 1 FAIL
#     (check 30 is a reading, not a gate: both count as a finished run).
set -u
R=/workspace/FastWAM-memory2
cd $R
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
C=dense_robomme_v1
D=outputs/memory_v2/press/$C
say() { echo "[robomme-v3c] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
if [ ! -f $D/.verified ]; then
  if [ -d $D ]; then
    say "$C here without .verified: verifying"
    $HFPY scripts/fullft/cache_relay.py verify $D 2>&1 | tail -n 4; rc=${PIPESTATUS[0]}
  else
    rc=1
  fi
  if [ "$rc" != 0 ]; then
    say "$C: fetching from the cache relay ($(df -h $R/outputs | tail -n 1 | awk '{print $4}') free)"
    HF_HUB_DOWNLOAD_TIMEOUT=60 $HFPY scripts/fullft/cache_relay.py get --name $C --dest outputs/memory_v2/press; rc=$?
                                     # full output: the job log stays written during the fetch (pool stall rule)
    [ "$rc" = 0 ] || { say "fetch failed (exit $rc)"; exit 2; }
  fi
  touch $D/.verified
  say "$C verified"
fi
say "events (V3C) and check 30"
PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_events_v3c.py --root $D --relay
rc=$?
say "done (exit $rc)"
exit $rc
