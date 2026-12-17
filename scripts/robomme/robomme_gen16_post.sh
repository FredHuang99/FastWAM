#!/usr/bin/env bash
# 5090 HOST, 12-17 (Opus): after robomme_gen16.sh (MODE=full, GD = a host folder), turn the generated demonstrations of
# the 14 new RoboMME tasks into dense caches, on this machine, without deleting anything.
#   1 conversion (CPU, RoboMME's own image robomme:582ab30, one container per task, all at once):
#       robomme_convert.py --keep-video (H-23: demonstration rows kept, is_video_demo, action_valid False there; rule-v4
#       events) reading GD/<run>/data/record_dataset_<Task>.h5 (HDF5 external links to the per-episode files: GD is
#       mounted at the same path) -> GD/convert_v4/<Task> (as robomme_setup_h100.sh's convert mode does for the official
#       data). Resumable (finished episodes are kept).
#   2 encoding (GPU, two lanes: GPU 0 the tasks of full_a, GPU 1 those of full_b, one task after another):
#       robomme_encode.py (the LIBERO base's image pipeline, its own pipeline check against an RMBench cache built on
#       this machine first) -> GD/dense/dense_robomme_g16_<Task>_v1 (one root per task; every 10th episode val).
#       It runs inside mwam5090 when a mount of mwam5090 already shows GD; otherwise in a sibling container of
#       mwam5090's image (--volumes-from mwam5090 -v GD:GD), after checking that the code, the LIBERO base, the check
#       cache and Python are all visible there. Resumable (finished episodes are kept).
#   docker exec mwam5090 bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam5090 cat /workspace/FastWAM-memory2/scripts/robomme/robomme_gen16_post.sh > ~/robomme_gen16_post.sh && GD=$HOME/robomme16_gen nohup bash ~/robomme_gen16_post.sh > ~/robomme_gen16_post.log 2>&1 &
# Log: ~/robomme_gen16_post.log (a progress line every 30 min; the last line says DONE or FAILED). It may be started
# while the generation still runs: it waits (a line every 30 min) until both robomme_gen16_full_* containers have ended.
# STEP=convert | encode | all (default all). Disk: checked before each stage (conversion, then caches).
set -u
STEP=${STEP:-all}
GD=${GD:-$HOME/robomme16_gen}
IMG=robomme:582ab30
C=mwam5090
R=/workspace/FastWAM-memory2
BASE=/workspace/FastWAM/resources/base/libero_optional_idm_2cam224.pt
CHECK=$R/outputs/memory_v2/press/dense_observe_and_pickup_v1
CONV_GB=${CONV_GB:-0.16}   # per episode, conversion (an estimate: the official PickXtimes + BinFill conversion was 28 GB)
CACHE_GB=${CACHE_GB:-0.095} # per episode, dense cache (card 54: 80-92 MB)
say() { echo "[robomme-gen16-post] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
[ -d "$GD" ] || fail "no $GD (robomme_gen16.sh with GD= first)"
GD=$(cd "$GD" && pwd -P)
CV=$GD/convert_v4; DN=$GD/dense; LG=$GD/logs
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG"
[ "$(docker inspect -f '{{.State.Running}}' $C 2>/dev/null)" = true ] || fail "$C is not running"
COMMIT=$(docker exec $C git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-12)
free_gb() { df -BG --output=avail "$1" | tail -n 1 | tr -dc 0-9; }

# ---- wait for the generation (both robomme_gen16_full_* containers ended; up to WAIT_H hours, default 8), so this
# can be started while it still runs; then every task folder must have its GEN_<Task>.json (else: incomplete)
n=0
while :; do
  busy=""
  for r in a b; do [ "$(docker inspect -f '{{.State.Running}}' robomme_gen16_full_$r 2>/dev/null)" = true ] && busy="$busy full_$r"; done
  [ -z "$busy" ] && break
  n=$((n + 1)); [ $n -gt $(( ${WAIT_H:-8} * 6 )) ] && fail "generation still running after ${WAIT_H:-8} h:$busy"
  [ $((n % 3)) = 1 ] && say "waiting for the generation:$busy ($(cat $GD/full_*/*/gen_w*.jsonl 2>/dev/null | grep -c '"ok": true') kept so far)"
  sleep 600
done
for d in $GD/full_a/* $GD/full_b/*; do
  [ -d "$d" ] && ls $d/gen_w*.jsonl > /dev/null 2>&1 || continue
  [ -e "$(dirname $d)/GEN_$(basename $d).json" ] || fail "generation incomplete: no GEN_$(basename $d).json in $(dirname $d) (see ~/robomme_gen16_full_*.log; restart it, it resumes)"
done
# ---- the generated tasks, by run (lane): every GEN_<Task>.json under GD/full_*
LANE_A=""; LANE_B=""; ALL=""; KEPT=0
for run in full_a full_b; do
  for j in $GD/$run/GEN_*.json; do
    [ -e "$j" ] || continue
    t=$(basename $j .json); t=${t#GEN_}
    k=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['kept'])" $j) || fail "cannot read $j"
    [ -e $GD/$run/data/record_dataset_$t.h5 ] || fail "no $GD/$run/data/record_dataset_$t.h5"
    KEPT=$((KEPT + k)); ALL="$ALL $t"
    if [ $run = full_a ]; then LANE_A="$LANE_A $t"; else LANE_B="$LANE_B $t"; fi
    eval "RUN_$t=$run"
  done
done
[ -n "$ALL" ] || fail "no GEN_<Task>.json under $GD/full_a or $GD/full_b (generation not finished?)"
mkdir -p $CV $DN $LG && chmod a+rwx $CV $DN $LG || fail "cannot create folders in $GD"
say "start $STEP on $(hostname); code $COMMIT; $(echo $ALL | wc -w) tasks, $KEPT episodes; $(free_gb $GD) GB free on $(df --output=source,target $GD | tail -n 1 | tr -s ' ')"
say "lanes: GPU 0:$LANE_A | GPU 1:$LANE_B"

# ---- disk, checked before each stage on what that stage writes, +10 %, less what it already wrote (a restart).
# Per episode: conversion 0.16 GB (the official PickXtimes / BinFill conversion 11-23 measured 0.136; more here for the
# kept demonstration rows), cache 0.095 GB (card 54 measured 80-92 MB). robomme_convert.py itself also stops at < 20 GB.
# 12-17 16:20 the first try checked both stages at once (1,570 GB against 1,539 free) and stopped before writing anything;
# staged, the encoding is checked against what the conversion really left.
disk_check() {   # $1 = convert | encode
  local per dir need used
  if [ $1 = convert ]; then per=$CONV_GB; dir=$CV; else per=$CACHE_GB; dir=$DN; fi
  need=$(python3 -c "print(int($KEPT * $per * 1.1))")
  used=$(du -s -BG $dir 2>/dev/null | awk '{print $1 + 0}')
  say "disk for $1: about $need GB ($per GB per episode, +10 %), ${used:-0} GB already written, $(free_gb $GD) GB free"
  [ $(free_gb $GD) -gt $(( need - ${used:-0} )) ] || fail "not enough disk on $GD for $1"
}

do_convert() {
  disk_check convert
  local T=$GD/tools_conv
  mkdir -p $T || fail "mkdir $T"
  for f in scripts/robomme/robomme_convert.py scripts/robomme/h5_events.py src/fastwam/fullft/events.py src/fastwam/fullft/robomme_events_v4.py; do
    docker exec $C cat $R/$f > $T/$(basename $f) || fail "copy $f"
  done
  local started="" t
  for t in $ALL; do
    if [ -s $CV/$t/RECORDS.json ] && [ -s $CV/$t/IDENTITY.json ] && grep -q '"keep_video": true' $CV/$t/IDENTITY.json 2>/dev/null; then
      say "convert $t: already done"; continue
    fi
    local run; eval "run=\$RUN_$t"
    docker rm -f robomme16_conv_$t > /dev/null 2>&1
    docker run -d --name robomme16_conv_$t -v $GD:$GD $IMG uv run --no-sync python $T/robomme_convert.py \
      --data $GD/$run/data --out $CV/$t --metadata /app/src/robomme/env_metadata --tasks $t --keep-video \
      --commit "$COMMIT" > /dev/null || fail "docker run convert $t"
    started="$started $t"
  done
  [ -n "$started" ] || return 0
  say "convert (--keep-video, CPU): started$started"
  local t0=$(date +%s) tp=$(date +%s) left
  while :; do
    left=""
    for t in $started; do
      [ "$(docker inspect -f '{{.State.Running}}' robomme16_conv_$t 2>/dev/null)" = true ] && left="$left $t"
    done
    [ -z "$left" ] && break
    if [ $(( $(date +%s) - tp )) -ge 1800 ]; then
      tp=$(date +%s)
      say "convert: running$left; $(find $CV -name 'episode_*.npz' | wc -l) of $KEPT episodes; $(du -s -BG $CV | cut -f1) ; $(( ($(date +%s) - t0) / 60 )) min; $(free_gb $GD) GB free"
    fi
    sleep 60
  done
  for t in $started; do
    rc=$(docker inspect -f '{{.State.ExitCode}}' robomme16_conv_$t 2>/dev/null)
    docker logs robomme16_conv_$t > $LG/convert_$t.log 2>&1
    if [ "$rc" != 0 ] || [ ! -s $CV/$t/RECORDS.json ]; then
      tail -n 30 $LG/convert_$t.log; fail "convert $t: exit $rc (log $LG/convert_$t.log)"
    fi
    docker rm robomme16_conv_$t > /dev/null 2>&1
  done
  for t in $ALL; do
    say "converted $t: $(python3 -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" $CV/$t/RECORDS.json) episodes, $(du -sh $CV/$t | cut -f1)"
  done
  say "conversion done: $(du -sh $CV | cut -f1) ($(du -s -BM $CV | awk -v k=$KEPT '{printf "%.0f", $1 / k}') MB per episode); $(free_gb $GD) GB free"
}

# where the encoder runs: inside mwam5090 when one of its mounts shows GD, else a sibling container of its image
ROUTE=""; GDC=""
pick_route() {
  local src dst best=0 rest
  while read -r src dst; do
    [ -n "$src" ] || continue
    case "$GD/" in "${src%/}/"*)
      if [ ${#src} -gt $best ]; then best=${#src}; rest=${GD#"${src%/}"}; GDC="${dst%/}$rest"; fi;; esac
  done < <(docker inspect $C --format '{{range .Mounts}}{{.Source}} {{.Destination}}{{"\n"}}{{end}}')
  if [ -n "$GDC" ] && docker exec $C test -d $GDC/convert_v4; then
    ROUTE=exec; say "encoder: inside $C ($GD is $GDC there)"; return 0
  fi
  GDC=$GD
  CIMG=$(docker inspect -f '{{.Config.Image}}' $C)
  if docker run --rm --volumes-from $C -v $GD:$GD $CIMG bash -c "test -x /opt/mwam/bin/python && test -s $R/scripts/robomme/robomme_encode.py && test -s $BASE && test -s $CHECK/IDENTITY.json && test -d $GD/convert_v4 && cd $R && PYTHONPATH=src /opt/mwam/bin/python -c 'import torch, fastwam'" > $LG/encoder_route.txt 2>&1; then
    ROUTE=run; say "encoder: a sibling container of $C's image $CIMG (--volumes-from $C -v $GD:$GD)"; return 0
  fi
  tail -n 20 $LG/encoder_route.txt
  fail "neither $C nor a sibling container of its image sees $GD together with the code, the LIBERO base and $CHECK"
}

lane_cmd() {   # $1 = tasks; one task after another, stop at the first failure; LANE_DONE / LANE_FAILED markers
  local s="cd $R && rm -f $GDC/logs/lane_\$G.done; for t in $1; do PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_encode.py --convert $GDC/convert_v4/\$t --out $GDC/dense/dense_robomme_g16_\${t}_v1 --check-root $CHECK --tasks \$t >> $GDC/logs/encode_\$t.log 2>&1 || { echo \$t > $GDC/logs/lane_\$G.failed; exit 1; }; done; date > $GDC/logs/lane_\$G.done"
  echo "$s"
}

do_encode() {
  for t in $ALL; do [ -s $CV/$t/RECORDS.json ] || fail "convert $t first (no $CV/$t/RECORDS.json)"; done
  disk_check encode
  pick_route
  local G tasks
  for G in 0 1; do
    if [ $G = 0 ]; then tasks=$LANE_A; else tasks=$LANE_B; fi
    [ -n "$tasks" ] || continue
    local n=0
    until [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i $G | tr -dc 0-9)" -lt 2000 ]; do
      n=$((n + 1)); [ $n -gt 72 ] && fail "GPU $G busy for 12 h"
      [ $((n % 3)) = 1 ] && say "GPU $G busy ($(nvidia-smi --query-gpu=memory.used --format=csv,noheader -i $G)); waiting"
      sleep 600
    done
    rm -f $LG/lane_$G.failed
    if [ $ROUTE = exec ]; then
      docker exec -d -e G=$G -e CUDA_VISIBLE_DEVICES=$G $C bash -c "$(lane_cmd "$tasks")" || fail "docker exec lane $G"
    else
      docker rm -f robomme16_enc_g$G > /dev/null 2>&1
      docker run -d --name robomme16_enc_g$G --gpus "device=$G" -e G=$G --volumes-from $C -v $GD:$GD --shm-size 16g \
        $CIMG bash -c "$(lane_cmd "$tasks")" > /dev/null || fail "docker run lane $G"
    fi
    say "encode lane GPU $G started:$tasks"
  done
  local t0=$(date +%s) tp=$(date +%s)
  while :; do
    for G in 0 1; do [ -e $LG/lane_$G.failed ] && { tail -n 30 $LG/encode_$(cat $LG/lane_$G.failed).log; fail "encode lane GPU $G stopped at $(cat $LG/lane_$G.failed) (log $LG/encode_$(cat $LG/lane_$G.failed).log)"; }; done
    local done=1
    for G in 0 1; do
      if [ $G = 0 ]; then tasks=$LANE_A; else tasks=$LANE_B; fi
      [ -n "$tasks" ] && [ ! -e $LG/lane_$G.done ] && done=0
    done
    [ $done = 1 ] && break
    if [ $(( $(date +%s) - tp )) -ge 1800 ]; then
      tp=$(date +%s)
      say "encode: $(find $DN -name COMPLETE.json | wc -l) of $KEPT episodes; $(du -s -BG $DN | cut -f1); $(( ($(date +%s) - t0) / 60 )) min; $(free_gb $GD) GB free"
    fi
    if [ $ROUTE = run ]; then
      for G in 0 1; do
        if [ $G = 0 ]; then tasks=$LANE_A; else tasks=$LANE_B; fi
        [ -n "$tasks" ] && [ ! -e $LG/lane_$G.done ] && [ "$(docker inspect -f '{{.State.Running}}' robomme16_enc_g$G 2>/dev/null)" != true ] && \
          { docker logs robomme16_enc_g$G 2>&1 | tail -n 20; fail "encode lane GPU $G ended without finishing"; }
      done
    fi
    sleep 120
  done
  for t in $ALL; do
    say "encoded $t: $(python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print(len(r), 'episodes, val', sum(x['split'] == 'val' for x in r))" $DN/dense_robomme_g16_${t}_v1/RECORDS.json), $(du -sh $DN/dense_robomme_g16_${t}_v1 | cut -f1); $(grep -m 1 '^\[check\] latent' $LG/encode_$t.log 2>/dev/null)"
  done
  say "encoding done: $(du -sh $DN | cut -f1); $(free_gb $GD) GB free"
}

case $STEP in
  convert) do_convert;;
  encode) do_encode;;
  all) do_convert; do_encode;;
  *) fail "STEP=convert | encode | all";;
esac
say "DONE ($STEP): conversion $CV, caches $DN/dense_robomme_g16_<Task>_v1"
