#!/usr/bin/env bash
# A40 queue task (mwam-a40), 12-13 (Opus; plan v25 5.3, card 54's data): encodes the generated RoboMME demonstrations
# (outputs/robomme_gen/full_r2/convert, made by robomme_gen_a40.sh in RoboMME's own image: 400 PickXtimes + 400 BinFill
# with new seeds) into a dense root like dense_robomme_v1 (robomme_encode.py, unchanged: the LIBERO base's image pipeline,
# one clip at a time, every 10th episode by number held out as val), then puts it on the cache relay.
# Pipeline check (robomme_encode.py's own): re-encode episode 0 of a dense cache built by this machine's delivery code
# (/restore-tmp/dense_joint_v1) from its own images -- here dense_press_button_g1260_v1 (built on this A40 12-13 for
# card 53; this machine has no official RMBench cache); the encoding starts only if latent[0] and clip 0 match.
# Waits (a line every 10 min) up to 12 h for the user's conversion (RECORDS.json) and for that cache. Nothing deleted.
# Summary: outputs/fullft/ROBOMME_GEN_ENCODE.json. Log: outputs/fullft/ROBOMME_GEN_ENCODE_<time>.txt
set -u
R=/workspace/FastWAM-memory2; F=$R/outputs/fullft; P=$R/outputs/memory_v2/press
IN=$R/outputs/robomme_gen/full_r2/convert
NAME=dense_robomme_gen800_v1
OUT=$R/outputs/robomme/$NAME
CHECK=$P/dense_press_button_g1260_v1
LOG=$F/ROBOMME_GEN_ENCODE_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
say() { echo "[robomme-gen-encode] $(date '+%F %T') $*"; }
cd $R
PY=/opt/mwam/bin/python; HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
summary() { echo "{\"stage\": \"$1\", \"pass\": $2, \"name\": \"$NAME\", \"episodes\": $(ls $OUT/cache 2>/dev/null | wc -l), \"at\": \"$(date '+%F %T')\"}" > $F/ROBOMME_GEN_ENCODE.json; }
n=0
until [ -s $IN/RECORDS.json ] && [ -f $CHECK/CACHE.json ]; do
  n=$((n + 1)); [ $n -gt 72 ] && { say "waited 12 h: RECORDS $( [ -s $IN/RECORDS.json ] && echo yes || echo no ), check cache $( [ -f $CHECK/CACHE.json ] && echo yes || echo no ): stop"; summary wait false; exit 1; }
  say "waiting: conversion RECORDS.json $( [ -s $IN/RECORDS.json ] && echo yes || echo no ); $(basename $CHECK) $( [ -f $CHECK/CACHE.json ] && echo yes || echo no )"
  sleep 600
done
say "conversion: $($PY -c "import json;r=json.load(open('$IN/RECORDS.json'));import collections;print(len(r),'episodes',dict(collections.Counter(x['task'] for x in r)))")"
if [ ! -s $OUT/RECORDS.json ]; then
  ( while sleep 600; do say "encoding: $(ls $OUT/cache 2>/dev/null | wc -l) episodes done"; done ) & hb=$!
  CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-0} PYTHONPATH=src $PY scripts/robomme/robomme_encode.py --convert $IN --out $OUT \
    --check-root $CHECK 2>&1 | grep -E "^\[check\]|^\[encode\] (pipeline|DONE)|Error|Traceback" | tail -n 30
  rc=${PIPESTATUS[0]}
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
  [ $rc = 0 ] && [ -s $OUT/RECORDS.json ] || { say "robomme_encode.py exit $rc: stop (report)"; summary encode false; exit 1; }
fi
say "$NAME: $($PY -c "import json;r=json.load(open('$OUT/RECORDS.json'));print(len(r),'episodes, val',sum(x['split']=='val' for x in r))") ($(du -sh $OUT | cut -f1))"
if ! $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME; then
  ( while sleep 600; do say "uploading $NAME"; done ) & hb=$!
  $HFPY scripts/fullft/cache_relay.py put $OUT 2>&1 | tail -n 2
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
fi
$HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME || { say "$NAME: UPLOAD FAILED"; summary upload false; exit 1; }
summary relay true
say "PASS: $NAME on the cache relay"
