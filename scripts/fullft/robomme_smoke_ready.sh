#!/usr/bin/env bash
# mwam2 (old H200), 11-29 21:00 (Opus; user 20:41 "RoboMME ... 我现在可以处理"): queue-line condition of smoke_robomme in
# h200_queue.txt (exit 0 = runnable). The RoboMME training smoke (plan v22 6.6 step 3) needs a GPU with ~94 GiB free;
# the old H200's GPU0 frees when card 31 (press_cd) finishes and the container is restarted (NVML fix), so the smoke
# runs there first and the queue goes on with the next line afterwards (a smoke_ line never stops the queue).
#   0 scripts/fullft/GO_robomme_smoke_h200o must exist (committed with the user's words)
#   1 the RoboMME dense root dense_robomme_v1 (robomme_encode.py + robomme_norm.py on the 5090; 16.4 GB) from the cache
#     relay into outputs/memory_v2/press/ (cache_relay.py get, sha256 per file) -> .verified
#   2 Fast-WAM's LIBERO base (public, yuanty/fastwam; the same files the 5090 downloaded on 11-23 with the user's
#     approval): libero_optional_idm_2cam224.pt (12,041,735,545 bytes, sha256 26b4efff...) and its dataset stats,
#     into /workspace/FastWAM/resources/base/ unless already there; size and sha256 prefix checked
#   After a FAILED attempt, none for 2 h (marker outputs/fullft/ROBOMME_SMOKE_TRIED, written only on failure: an attempt
#   cut off by the container restart is retried at once by the new queue). Log: outputs/fullft/ROBOMME_SMOKE_READY.log
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
BASE=/workspace/FastWAM/resources/base
C=dense_robomme_v1
cd $R
[ -f scripts/fullft/GO_robomme_smoke_h200o ] || exit 1
[ -f outputs/memory_v2/press/$C/.verified ] && [ -f $BASE/libero_optional_idm_2cam224.pt.ok ] && exit 0
T=$F/ROBOMME_SMOKE_TRIED
if [ -f $T ] && [ $(( $(date +%s) - $(stat -c %Y $T) )) -lt 7200 ]; then exit 1; fi
exec >> $F/ROBOMME_SMOKE_READY.log 2>&1
say() { echo "[robomme-ready] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
say "attempt ($(df -h $R/outputs | tail -n 1 | awk '{print $4}') free)"
CD=outputs/memory_v2/press/$C
if [ ! -f $CD/.verified ]; then
  if [ -d $CD ]; then
    say "$C: copy here without .verified: verifying"
    $HFPY scripts/fullft/cache_relay.py verify $CD 2>&1 | tail -n 4; rc=${PIPESTATUS[0]}
    if [ "$rc" != 0 ]; then          # e.g. a fetch cut off by the container restart: fetch again
      say "$C: verify failed (exit $rc): fetching again from the cache relay"
      HF_HUB_DOWNLOAD_TIMEOUT=60 $HFPY scripts/fullft/cache_relay.py get --name $C --dest outputs/memory_v2/press \
        2>&1 | tail -n 4; rc=${PIPESTATUS[0]}
    fi
  else
    say "$C: fetching from the cache relay"
    HF_HUB_DOWNLOAD_TIMEOUT=60 $HFPY scripts/fullft/cache_relay.py get --name $C --dest outputs/memory_v2/press \
      2>&1 | tail -n 4; rc=${PIPESTATUS[0]}
  fi
  [ "$rc" = 0 ] || { say "$C: fetch / sha256 check failed (exit $rc): NOT READY"; touch $T; exit 1; }
  touch $CD/.verified && say "$C: verified ($(du -sh $CD | cut -f1))"
fi
if [ ! -f $BASE/libero_optional_idm_2cam224.pt.ok ]; then
  mkdir -p $BASE
  say "LIBERO base: fetching from yuanty/fastwam if absent"
  ( cd $BASE && HF_HUB_DOWNLOAD_TIMEOUT=60 $HFPY - <<'PY'
import hashlib, os, sys
from huggingface_hub import hf_hub_download
for name in ('libero_optional_idm_2cam224.pt', 'libero_optional_idm_2cam224_dataset_stats.json'):
    if not os.path.exists(name):
        hf_hub_download(repo_id='yuanty/fastwam', filename=name, local_dir='.')
    h = hashlib.sha256()
    with open(name, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    print('[base]', name, os.path.getsize(name), 'bytes, sha256', h.hexdigest())
    if name.endswith('.pt') and (os.path.getsize(name) != 12041735545 or not h.hexdigest().startswith('26b4efff')):
        print('[base] MISMATCH against the 5090 copy of 11-23 (12,041,735,545 bytes, 26b4efff...)'); sys.exit(1)
PY
  ) || { say "LIBERO base: download / check failed: NOT READY"; touch $T; exit 1; }
  touch $BASE/libero_optional_idm_2cam224.pt.ok && say "LIBERO base: ok"
fi
say "READY"
exit 0
