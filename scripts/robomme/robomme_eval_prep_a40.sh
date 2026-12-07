#!/usr/bin/env bash
# mwam-a40 (inside), 12-07 18:4x (Opus; round of 18:30). The R2 evaluations moved to the A40 (user 02:18, the 5090
# out) failed at the policy server's start: FileNotFoundError /workspace/FastWAM/resources/base/
# libero_optional_idm_2cam224.pt -- the A40 never had Fast-WAM's LIBERO base, which the RoboMME models are built on
# (the 5090 downloaded it 11-23 with the user's approval; the training machines through robomme_smoke_ready.sh).
# Everything the policy server reads, made present here; nothing else changes (same exports, same client, same job):
#   1 the LIBERO base + its dataset stats from yuanty/fastwam (the same public files; size and sha256 checked against
#     the 5090 copy of 11-23: 12,041,735,545 bytes, 26b4efff...), marker <base>.ok
#   2 the RoboMME dense root at the server's default path outputs/robomme/dense_robomme_v1: the A40 holds it under
#     outputs/memory_v2/press/ (robomme_v3c_a40.sh, 12-05, cache_relay sha256 per file) -> a symlink; fetched from the
#     cache relay if absent
#   3 the VAE / T5 / tokenizer paths of the root's IDENTITY.json exist here
# Exit 0 = PASS (the R2 evaluation tasks wait for this task's PASS).
set -u
R=/workspace/FastWAM-memory2
cd $R
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
PY=/opt/mwam/bin/python
BASE=/workspace/FastWAM/resources/base
say() { echo "[r2-prep] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
# ---- 1 the LIBERO base
if [ ! -f $BASE/libero_optional_idm_2cam224.pt.ok ]; then
  mkdir -p $BASE
  say "LIBERO base: fetching from yuanty/fastwam ($(df -h $BASE | tail -n 1 | awk '{print $4}') free)"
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
  ) || { say "LIBERO base: download / check failed"; exit 1; }
  touch $BASE/libero_optional_idm_2cam224.pt.ok
fi
say "LIBERO base: ok ($(ls -l $BASE/libero_optional_idm_2cam224.pt | awk '{print $5}') bytes)"
# ---- 2 the dense root at the server's default path
W=outputs/robomme/dense_robomme_v1
P=outputs/memory_v2/press/dense_robomme_v1
if [ ! -s $W/NORM_STATS.json ]; then
  if [ ! -s $P/NORM_STATS.json ]; then
    say "dense_robomme_v1: fetching from the cache relay ($(df -h $R/outputs | tail -n 1 | awk '{print $4}') free)"
    HF_HUB_DOWNLOAD_TIMEOUT=60 $HFPY scripts/fullft/cache_relay.py get --name dense_robomme_v1 --dest outputs/memory_v2/press 2>&1 | tail -n 3
    [ -s $P/NORM_STATS.json ] || { say "dense_robomme_v1: no NORM_STATS.json after the fetch"; exit 1; }
  fi
  mkdir -p outputs/robomme
  if [ -e $W ] || [ -L $W ]; then
    [ -s $W/NORM_STATS.json ] || { say "$W exists but has no NORM_STATS.json: not touched (report)"; exit 1; }
  else
    ln -s $R/$P $W
  fi
fi
say "dense root: $(readlink -f $W) ($(ls $W/cache 2>/dev/null | wc -l) cached episodes)"
# ---- 3 the model files IDENTITY.json points to
$PY - $W/IDENTITY.json <<'PY' || { say "a model path of IDENTITY.json is missing here"; exit 1; }
import json, os, sys
paths = json.load(open(sys.argv[1]))["config"]["paths"]
bad = 0
for k in ("vae", "t5", "tokenizer"):
    p = paths.get(k)
    ok = bool(p) and os.path.exists(p)
    bad += not ok
    print(f"[r2-prep] {k}: {p} {'ok' if ok else 'MISSING'}")
sys.exit(1 if bad else 0)
PY
say "PASS"
