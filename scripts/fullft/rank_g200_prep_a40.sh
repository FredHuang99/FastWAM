#!/usr/bin/env bash
# A40, 12-07 01:5x (Opus; plan v24 card 47R, registered above rank_g200 in gaas_queue.txt; tonight-doc 2.1 / 2.3 item 3:
# "先用前 200 个场景建缓存"). The FIRST 200 generated ranking scenes (A40-c47-gen-ranking*, task_gen_5090.sh, seeds
# 41,000,000+, still generating up to 400) -> card 8's statistics on these 200 -> the dense cache
# dense_blocks_ranking_try_g200_v1 (val 0; ~54 GB) -> the cache relay; their events file with ranking_v3a's writer
# ("v3a": rule A's thresholds, provisional 0.002; gen_events.py, checked against events_blocks_ranking_try_v3a.json,
# the official demos' file of the same writer, since the A40 has no raw demos) -> the relay diag/blocks_ranking_try_g200
# with GEN_EVENTS and this machine's part of the readiness check (ledger_ready over the generated cache with its events
# file and 69 record entries; the new H200 job checks both caches with both files again). The generator keeps going
# (scenes 200-399 stay for the old H200, plan v24 B4). Every step is skipped when its output is there; a progress line
# every 10 minutes while waiting (the pool's 120-minute no-output rule).
# Three parts, so only the cache build holds a GPU: "first" (steps 0-2, CPU: wait, the first 200, statistics),
# "cache" (step 3, GPU), "finish" (steps 4-6, CPU: events, readiness part, relay).
#   bash scripts/fullft/rank_g200_prep_a40.sh first ; GPU=<index> bash ... cache ; bash ... finish
set -u
PART=${1:-all}
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
T=blocks_ranking_try
G=$F/gen_$T
TR=$G/train/demo_clean/$T/aloha_agilex
S=$G/first200/demo_clean/$T/aloha_agilex
NAME=dense_${T}_g200_v1
cd $R
export PYTHONPATH=$R/src
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
say() { echo "[g200R] $(date '+%F %T') $*"; }
if [ $PART = first ] || [ $PART = all ]; then
# ---- 0 wait for the first 200 scenes (the generator writes in chunks; seed.txt grows with each chunk)
for i in $(seq 1 288); do
  n=$(ls $TR/data/episode_*.hdf5 2>/dev/null | wc -l); s=$(wc -w < $TR/seed.txt 2>/dev/null || echo 0)
  if [ -f $TR/data/episode_0000199.hdf5 ] && [ "${s:-0}" -ge 200 ] \
     && [ -z "$(find $TR/data/episode_0000199.hdf5 -mmin -3 2>/dev/null)" ]; then break; fi
  say "waiting for 200 generated scenes: $n hdf5, $s seeds ($i)"; sleep 600
done
[ -f $TR/data/episode_0000199.hdf5 ] || { say "no 200 scenes after 48 h: stop (report)"; exit 1; }
# ---- 1 the first 200 as their own folder (links; seed.txt cut to 200; GEN.json with the start seed for the rate)
mkdir -p $S/data $S/instruction
head -c 100000000 $TR/seed.txt | tr -s ' \n' '\n' | grep -v '^$' | head -n 200 > $S/seed.txt
for i in $(seq 0 199); do
  f=$(printf "%s/data/episode_%07d.hdf5" $TR $i); [ -e $S/data/$(basename $f) ] || ln -s $f $S/data/
  j=$TR/instruction/episode_$i.json; [ -f $j ] && [ ! -f $S/instruction/episode_$i.json ] && cp $j $S/instruction/
done
echo '{"start_seed": 41000000, "note": "first 200 scenes of gen_blocks_ranking_try (rank_g200_prep_a40.sh)"}' > $S/GEN.json
say "first 200: $(ls $S/data | wc -l) links, $(wc -l < $S/seed.txt) seeds ($(head -n 1 $S/seed.txt)..$(tail -n 1 $S/seed.txt))"
# ---- 2 card 8's statistics on these 200 (official side: the A40's official folder that task_gen_5090.sh used)
OFF=""
for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex $G/official/demo_clean/$T/aloha_agilex; do
  [ -f $d/seed.txt ] && [ -d $d/data ] && { OFF=$d; break; }
done
IDN=$P/dense_${T}_v1/IDENTITY.json; [ -f $IDN ] || IDN=$G/official_IDENTITY.json
if [ ! -s $S/GEN_STATS.json ]; then
  [ -n "$OFF" ] || { say "no official seed.txt / data for the statistics: stop (report)"; exit 1; }
  $PY scripts/fullft/gen_stats.py --task $T --gen $S --official $OFF --identity $IDN 2>&1 | grep -v "Warning\|warn(" | tail -n 4
fi
cp -p $S/GEN_STATS.json $F/RANK_G200_STATS.json 2>/dev/null
$PY -c "import json,sys; sys.exit(0 if json.load(open('$S/GEN_STATS.json')).get('pass') is True else 1)" \
  || { say "GEN STATS FAIL on the first 200: nothing cached or uploaded (report)"; exit 1; }
say "statistics PASS"
fi
if [ $PART = cache ] || [ $PART = all ]; then
$PY -c "import json,sys; sys.exit(0 if json.load(open('$S/GEN_STATS.json')).get('pass') is True else 1)" 2>/dev/null \
  || { say "no passing statistics of the first 200 (part 'first'): stop"; exit 1; }
# ---- 3 the dense cache (the upload is in part 'finish')
L=$G/links200; mkdir -p $L/data $L/instruction
i=0
for s_ in $(cat $S/seed.txt); do
  f=$(printf "%s/data/episode_%07d.hdf5" $TR $i); [ -f $f ] && [ ! -e $L/data/gen_${s_}.hdf5 ] && ln -s $f $L/data/gen_${s_}.hdf5
  j=$TR/instruction/episode_$i.json; [ -f $j ] && [ ! -f $L/instruction/gen_${s_}.json ] && cp $j $L/instruction/gen_${s_}.json
  i=$((i + 1))
done
[ "$(ls $L/data | wc -l)" -eq 200 ] || { say "links: $(ls $L/data | wc -l), expected 200: stop"; exit 1; }
if [ ! -f $P/$NAME/CACHE.json ]; then
  say "$NAME: build_dense (val 0) on GPU ${GPU:-?} ($(df -h $R | tail -n 1 | awk '{print $4}') free)"
  ( CUDA_VISIBLE_DEVICES=${GPU:-0} $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $L/data --out $P/$NAME --val 0 \
      > $G/build_$NAME.log 2>&1; echo $? > $G/build_$NAME.rc ) &
  bp=$!
  k=0; while kill -0 $bp 2>/dev/null; do sleep 60; k=$((k + 1)); [ $((k % 10)) = 0 ] && say "building: $(tail -n 1 $G/build_$NAME.log | cut -c1-120)"; done
  say "build exit $(cat $G/build_$NAME.rc 2>/dev/null)"
fi
[ -f $P/$NAME/CACHE.json ] || { say "$NAME: no CACHE.json: stop (report)"; exit 1; }
say "$NAME built ($(du -sh $P/$NAME | cut -f1))"
fi
[ $PART = first ] || [ $PART = cache ] && exit 0
[ -f $P/$NAME/CACHE.json ] || { say "$NAME: no CACHE.json (part 'cache'): stop"; exit 1; }
L=$G/links200
# ---- 4 events file (ranking_v3a's writer), checked against the official file of the same writer
OE=$F/events/events_${T}_v3a.json
if [ ! -s $OE ]; then
  mkdir -p $F/relay_in/${T}_v3a $F/events
  $HFPY scripts/memory_v2/migrate/relay.py get --prefix diag/${T}_v3a --out $F/relay_in/${T}_v3a > /dev/null 2>&1
  cp $F/relay_in/${T}_v3a/events_${T}_v3a.json $OE 2>/dev/null
fi
[ -s $OE ] || { say "events_${T}_v3a.json not here nor on the relay: stop"; exit 1; }
$PY scripts/fullft/gen_events.py --task $T --writer v3a --tag g200 --data $L/data --expect 200 --official-events $OE | tail -n 1
[ -s $F/events/events_${T}_g200.json ] || { say "GEN EVENTS CHECK FAIL: nothing uploaded (report)"; exit 1; }
# ---- 5 this machine's part of the readiness check (the generated cache with its events file; 69 entries)
rm -f $F/READY_arprop_rank_g200_preA40
CUDA_VISIBLE_DEVICES= $PY scripts/fullft/ledger_ready.py --variant arprop --tasks $T --roots $P/$NAME \
  --events $F/events/events_${T}_g200.json --event-max 69 --marker READY_arprop_rank_g200_preA40 --skip-tests 2>&1 \
  | grep -v '^\.\+$' | tail -n 6
PASS=false; [ -f $F/READY_arprop_rank_g200_preA40 ] && PASS=true
echo "{\"pass\": $PASS, \"check\": \"ledger_ready.py --tasks $T --roots $NAME --events events_${T}_g200.json --event-max 69 (A40: no official dense cache here; the new H200 job checks both caches)\", \"events_sha256\": \"$(sha256sum $F/events/events_${T}_g200.json | cut -c1-16)\"}" > $F/RANK_G200_PRECHECK.json
[ "$PASS" = true ] || { say "PRECHECK FAIL: nothing uploaded (report)"; exit 1; }
# ---- 6 relay: the cache, then the small files (the go test waits for RANK_G200_PRECHECK.json)
if ! $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME; then
  say "uploading $NAME ($(du -sh $P/$NAME | cut -f1)) to the cache relay"
  $HFPY scripts/fullft/cache_relay.py put $P/$NAME 2>&1 | tail -n 2
fi
$HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME || { say "$NAME: UPLOAD FAILED"; exit 1; }
for f in $F/events/events_${T}_g200.json $F/GEN_EVENTS_${T}_g200.json $F/RANK_G200_STATS.json $F/RANK_G200_PRECHECK.json; do
  $HFPY scripts/memory_v2/migrate/relay.py put $f --prefix diag/${T}_g200 2>&1 | tail -n 1
done
$HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/${T}_g200 2>/dev/null | grep -q "^RANK_G200_PRECHECK.json " \
  && say "PASS: $NAME on the cache relay; events / checks on diag/${T}_g200" || { say "upload of the small files FAILED"; exit 1; }
