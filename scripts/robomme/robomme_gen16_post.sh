#!/usr/bin/env bash
# 5090 HOST, 12-17 (Opus): after robomme_gen16.sh (MODE=full, GD = a host folder), turn the generated demonstrations of
# the 14 new RoboMME tasks into dense caches, on this machine, without deleting anything.
#   1 conversion (CPU, RoboMME's own image robomme:582ab30, one container per task, all at once):
#       robomme_convert.py --keep-video (H-23: demonstration rows kept, is_video_demo, action_valid False there; rule-v4
#       events) reading GD/<run>/data/record_dataset_<Task>.h5 (HDF5 external links to the per-episode files: GD is
#       mounted at the same path) -> GD/convert_v4/<Task> (as robomme_setup_h100.sh's convert mode does for the official
#       data). Resumable (finished episodes are kept).
#   2 encoding (GPU; since 12-17 20:2x one task at a time on ONE GPU with a rest after each, see do_encode):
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
say "tasks: full_a:$LANE_A | full_b:$LANE_B"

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

# 12-17 20:2x: the first encoding (two lanes, both GPUs at once, 19:41) lost GPU 0 after 1 min ("CUDA error: unspecified
# launch failure"; POWER_CHECK 19:45 "cards listed [1]", HEALTH 19:51 "0 of 2 GPUs") -- the 5090's known drop under two
# loaded cards. The user's rule since 12-03 (Status 1919): one GPU task on this machine at a time, a rest after each.
# So the encoding is now one task at a time on one GPU (ENC_GPU: default 1 when listed, else 0), each task its own
# container, a rest of REST_MIN (default 20) minutes after each, and before each task both GPUs must be listed and idle
# (< 2000 MiB). A task that fails while a GPU is missing is reported as a drop (save -> reboot -> up, then rerun:
# finished episodes are kept).
gpus_listed() { nvidia-smi --query-gpu=index --format=csv,noheader 2>/dev/null | tr -dc '0-9\n' | grep -c .; }
enc_task() {   # $1 task, $2 GPU: run one task's encoding to its end; 0 = ok
  local t=$1 G=$2 c="cd $R && PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_encode.py --convert $GDC/convert_v4/$1 --out $GDC/dense/dense_robomme_g16_${1}_v1 --check-root $CHECK --tasks $1 >> $GDC/logs/encode_$1.log 2>&1; echo \$? > $GDC/logs/encode_$1.rc"
  rm -f $LG/encode_$t.rc
  if [ $ROUTE = exec ]; then
    docker exec -d -e CUDA_VISIBLE_DEVICES=$G $C bash -c "$c" || return 1
  else
    docker rm -f robomme16_enc_$t > /dev/null 2>&1
    docker run -d --name robomme16_enc_$t --gpus "device=$G" --volumes-from $C -v $GD:$GD --shm-size 16g $CIMG bash -c "$c" > /dev/null || return 1
  fi
  local tp=$(date +%s)
  until [ -s $LG/encode_$t.rc ]; do
    sleep 120
    if [ $ROUTE = run ] && [ "$(docker inspect -f '{{.State.Running}}' robomme16_enc_$t 2>/dev/null)" != true ] && [ ! -s $LG/encode_$t.rc ]; then
      echo 1 > $LG/encode_$t.rc
    fi
    if [ $(( $(date +%s) - tp )) -ge 1800 ]; then
      tp=$(date +%s)
      say "encode $t on GPU $G: $(find $DN/dense_robomme_g16_${t}_v1 -name COMPLETE.json 2>/dev/null | wc -l) / 400; all tasks $(find $DN -name COMPLETE.json | wc -l) of $KEPT; $(free_gb $GD) GB free; GPUs listed $(gpus_listed)"
    fi
  done
  [ $ROUTE = run ] && docker rm robomme16_enc_$t > /dev/null 2>&1
  [ "$(cat $LG/encode_$t.rc)" = 0 ]
}

do_encode() {
  for t in $ALL; do [ -s $CV/$t/RECORDS.json ] || fail "convert $t first (no $CV/$t/RECORDS.json)"; done
  disk_check encode
  pick_route
  local G=${ENC_GPU:-} t n done
  if [ -z "$G" ]; then
    if nvidia-smi -i 1 > /dev/null 2>&1; then G=1; else G=0; fi
  fi
  say "encode: one task at a time on GPU $G (the 5090 rule: one GPU task at a time), a ${REST_MIN:-20}-min rest after each; order:$LANE_A$LANE_B"
  for t in $LANE_A $LANE_B; do
    done=$(find $DN/dense_robomme_g16_${t}_v1 -name COMPLETE.json 2>/dev/null | wc -l)
    if [ -s $DN/dense_robomme_g16_${t}_v1/RECORDS.json ] && [ "$done" -ge "$(python3 -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" $CV/$t/RECORDS.json)" ]; then
      say "encode $t: done before ($done episodes)"; continue
    fi
    n=0
    until [ "$(gpus_listed)" -ge 2 ] && [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | tr -dc '0-9\n' | sort -n | tail -n 1)" -lt 2000 ]; do
      [ "$(gpus_listed)" -lt 2 ] && fail "only $(gpus_listed) GPU(s) listed: a GPU dropped (gpu_drop_5090.sh save -> reboot -> up, then rerun STEP=encode)"
      n=$((n + 1)); [ $n -gt 72 ] && fail "a GPU busy for 12 h"
      [ $((n % 3)) = 1 ] && say "a GPU is busy ($(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | tr '\n' ' ')); waiting"
      sleep 600
    done
    say "encode $t on GPU $G: start ($done done before)"
    if ! enc_task $t $G; then
      tail -n 30 $LG/encode_$t.log
      [ "$(gpus_listed)" -lt 2 ] && fail "encode $t stopped and only $(gpus_listed) GPU(s) are listed: a GPU dropped (gpu_drop_5090.sh save -> reboot -> up, then rerun STEP=encode)"
      fail "encode $t on GPU $G stopped (log $LG/encode_$t.log)"
    fi
    say "encoded $t: $(python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print(len(r), 'episodes, val', sum(x['split'] == 'val' for x in r))" $DN/dense_robomme_g16_${t}_v1/RECORDS.json), $(du -sh $DN/dense_robomme_g16_${t}_v1 | cut -f1); $(free_gb $GD) GB free; rest ${REST_MIN:-20} min"
    sleep $(( ${REST_MIN:-20} * 60 ))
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
