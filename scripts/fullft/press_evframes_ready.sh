#!/usr/bin/env bash
# mwam2 (old H200), 12-12 (Opus; plan v25 card 52): queue-line condition of press_evframes (h200_queue.txt).
#   0 scripts/fullft/GO_press_evframes_h200o must exist (committed with the plan v25 approval, user 12-12 14:38)
#   1 the official press cache dense_press_button_v1 (cache_ready.sh: verified copy or the cache relay, sha256)
#   2 press_fast's PRESS_FAST_RULE.json and events_press_button_fast.json here (else relay diag/press_fast)
#   3 ledger_ready.py over them (event alignment with the cache, text padding) -> outputs/fullft/READY_arev_press_evframes
#   exit 0 = runnable. At most one attempt per 30 min. Log: outputs/fullft/PRESS_EVFRAMES_READY.log
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
GO=GO_press_evframes_h200o
[ -f scripts/fullft/$GO ] || exit 1
[ -f $F/READY_arev_press_evframes ] && [ -s $F/PRESS_FAST_RULE.json ] && [ -s $F/events/events_press_button_fast.json ] \
  && [ -f outputs/memory_v2/press/dense_press_button_v1/.verified ] && exit 0
bash scripts/fullft/cache_ready.sh $GO dense_press_button_v1 || exit 1
T=$F/PRESS_EVFRAMES_READY_TRIED
if [ -f $T ] && [ $(( $(date +%s) - $(stat -c %Y $T) )) -lt 1800 ]; then exit 1; fi
touch $T
exec >> $F/PRESS_EVFRAMES_READY.log 2>&1
say() { echo "[press-evframes-ready] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
PY=/opt/mwam/bin/python
mkdir -p $F/events
if [ ! -s $F/PRESS_FAST_RULE.json ] || [ ! -s $F/events/events_press_button_fast.json ]; then
  PF=$F/relay_in/press_fast; mkdir -p $PF
  HF_HUB_DOWNLOAD_TIMEOUT=60 $PY scripts/memory_v2/migrate/relay.py get --prefix diag/press_fast --out $PF 2>&1 | grep "\[relay\]" | tail -n 2
  [ -s $F/PRESS_FAST_RULE.json ] || cp $PF/PRESS_FAST_RULE.json $F/PRESS_FAST_RULE.json 2>/dev/null
  [ -s $F/events/events_press_button_fast.json ] || cp $PF/events_press_button_fast.json $F/events/events_press_button_fast.json 2>/dev/null
fi
if [ ! -s $F/PRESS_FAST_RULE.json ] || [ ! -s $F/events/events_press_button_fast.json ]; then say "press_fast rule / events file missing"; exit 1; fi
say "rule sha256 $(sha256sum $F/PRESS_FAST_RULE.json | cut -c1-16), events sha256 $(sha256sum $F/events/events_press_button_fast.json | cut -c1-16)"
PYTHONPATH=src $PY scripts/fullft/ledger_ready.py --variant arprop --tasks press_button \
  --roots $R/outputs/memory_v2/press/dense_press_button_v1 --events $F/events/events_press_button_fast.json \
  --event-max 32 --marker READY_arev_press_evframes --skip-tests 2>&1 | grep -v '^\.\+$' | tail -n 8
[ -f $F/READY_arev_press_evframes ] && say "ready" && exit 0
say "ledger_ready did not pass"; exit 1
