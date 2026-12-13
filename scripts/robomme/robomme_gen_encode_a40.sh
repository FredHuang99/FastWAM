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
# 12-13 12:4x: one task per RoboMME task, in parallel on two GPUs (encoding is one clip at a time; 400 episodes each),
# each into its own root; the check uses whichever A40-built RMBench cache exists first (card 53's press cache was still
# building at 12:30, card 47R's ranking cache was built here 12-08).
#   bash scripts/robomme/robomme_gen_encode_a40.sh PickXtimes | BinFill
set -u
TASK=${1:?PickXtimes | BinFill}
case $TASK in PickXtimes) SHORT=pick;; BinFill) SHORT=bin;; *) echo "unknown task $TASK"; exit 2;; esac
R=/workspace/FastWAM-memory2; F=$R/outputs/fullft; P=$R/outputs/memory_v2/press
IN=$R/outputs/robomme_gen/full_r2/convert
NAME=dense_robomme_gen400_${SHORT}_v1
OUT=$R/outputs/robomme/$NAME
CHECK=
LOG=$F/ROBOMME_GEN_ENCODE_${SHORT}_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
say() { echo "[robomme-gen-encode] $(date '+%F %T') $*"; }
cd $R
PY=/opt/mwam/bin/python; HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
summary() { echo "{\"stage\": \"$1\", \"pass\": $2, \"name\": \"$NAME\", \"check_root\": \"$CHECK\", \"episodes\": $(ls $OUT/cache 2>/dev/null | wc -l), \"at\": \"$(date '+%F %T')\"}" > $F/ROBOMME_GEN_ENCODE_${SHORT}.json; }
pick_check() { for c in $P/dense_press_button_g1260_v1 $R/outputs/memory_v2/ranking/dense_blocks_ranking_try_g200_v1 $(ls -d $R/outputs/memory_v2/*/dense_blocks_ranking_try_g200_v1 2>/dev/null); do [ -f $c/CACHE.json ] && [ -f $c/RECORDS.json ] && { CHECK=$c; return 0; }; done; return 1; }
n=0
until [ -s $IN/RECORDS.json ] && pick_check; do
  n=$((n + 1)); [ $n -gt 72 ] && { say "waited 12 h: RECORDS $( [ -s $IN/RECORDS.json ] && echo yes || echo no ), an A40-built check cache: none: stop"; summary wait false; exit 1; }
  say "waiting: conversion RECORDS.json $( [ -s $IN/RECORDS.json ] && echo yes || echo no ); an A40-built check cache: not yet"
  sleep 600
done
say "check root: $CHECK"
say "conversion: $($PY -c "import json;r=json.load(open('$IN/RECORDS.json'));import collections;print(len(r),'episodes',dict(collections.Counter(x['task'] for x in r)))")"
if [ ! -s $OUT/RECORDS.json ]; then
  ( while sleep 600; do say "encoding: $(ls $OUT/cache 2>/dev/null | wc -l) episodes done"; done ) & hb=$!
  CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-0} PYTHONPATH=src $PY scripts/robomme/robomme_encode.py --convert $IN --out $OUT \
    --check-root $CHECK --tasks $TASK 2>&1 | grep -E "^\[check\]|^\[encode\] (pipeline|DONE)|Error|Traceback" | tail -n 30
  rc=${PIPESTATUS[0]}
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
  [ $rc = 0 ] && [ -s $OUT/RECORDS.json ] || { say "robomme_encode.py exit $rc: stop (report)"; summary encode false; exit 1; }
fi
say "$NAME: $($PY -c "import json;r=json.load(open('$OUT/RECORDS.json'));print(len(r),'episodes, val',sum(x['split']=='val' for x in r))") ($(du -sh $OUT | cut -f1))"
# 12-14 (Opus): the normalised proprio / actions keys and CACHE.json (robomme_norm.py; the 12-13 runs stopped at the
# upload because this step was missing), with dense_robomme_v1's statistics (the A40's evaluation de-normalises with them)
OFF=$R/outputs/robomme/dense_robomme_v1/NORM_STATS.json
if [ ! -s $OUT/CACHE.json ]; then
  [ -s $OFF ] || { say "no $OFF (the official root's statistics): stop"; summary norm false; exit 1; }
  ( while sleep 600; do say "normalising: $(ls $OUT/cache/*/NORM.json 2>/dev/null | wc -l) episodes done"; done ) & hb=$!
  PYTHONPATH=src $PY scripts/robomme/robomme_norm.py --root $OUT --stats-from $OFF 2>&1 | grep -E "^\[norm\] (borrowed|STOP|DONE|ee vs|invalid)|Error|Traceback" | tail -n 12
  rc=${PIPESTATUS[0]}
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
  [ $rc = 0 ] && [ -s $OUT/CACHE.json ] || { say "robomme_norm.py exit $rc: stop (report)"; summary norm false; exit 1; }
fi
if ! $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME; then
  ( while sleep 600; do say "uploading $NAME"; done ) & hb=$!
  $HFPY scripts/fullft/cache_relay.py put $OUT 2>&1 | tail -n 2
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
fi
$HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME || { say "$NAME: UPLOAD FAILED"; summary upload false; exit 1; }
summary relay true
say "PASS: $NAME on the cache relay"
