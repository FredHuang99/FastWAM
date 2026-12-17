#!/usr/bin/env bash
# H100 HOST, 12-17 21:4x (Opus): dense caches of RoboMME's data, inside mwam-h100n, on the H100's idle GPUs.
# Why here: the 5090 dropped a GPU twice tonight within minutes of full-load encoding (19:44 with both cards, 20:58 with
# one); the H100 has idle cards, 9 TB, and the official data's conversion already in its volume (robomme_setup_h100.sh
# convert). Separate file, so the running ~/robomme_setup_h100.sh (bash reads it as it goes) is never overwritten.
#   official   V/convert_v4/<Task>        (16 tasks)  -> V/dense/dense_robomme_off_<Task>_v1
#   generated  V/gen16/convert_v4/<Task>  (14 tasks)  -> V/dense/dense_robomme_g16_<Task>_v1
#              (copied from the 5090 by robomme_gen16_to_h100.sh; a task is ready once it has .transferred)
# A task is encoded once its conversion is complete (RECORDS.json; official: its robomme_conv_<Task> container has
# ended; generated: .transferred). scripts/robomme/robomme_encode.py, as on the A40 / 5090: LIBERO image pipeline,
# its own pipeline check against an RMBench cache of this machine (CHECK, picked from CHECKS), every 10th episode val, resumable (finished
# episodes kept). One task per GPU at a time; GPUS (default: the cards among 0-3 with < 2000 MiB in use at the start,
# at most MAXG = 3) -- the user's cap on this machine is 4 cards. Official tasks first. Nothing is deleted.
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_encode_h100.sh > ~/robomme_encode_h100.sh && nohup bash ~/robomme_encode_h100.sh > ~/robomme_encode_h100.log 2>&1 &
#   tail -n 20 ~/robomme_encode_h100.log
# Status every 30 min also goes to mwam-h100n:/workspace/FastWAM-memory2/outputs/fullft/ROBOMME16_ENCODE_H100.txt, so the
# machine's results snapshot carries it. Ends with DONE when all 30 tasks are encoded, or FAILED; waits for missing
# inputs up to WAIT_H hours (default 48).
# 12-18 00:5x: the 5090's copy (robomme_gen16_send.sh) now sends each generated task's first LIMIT (200) episodes, in
# RECORDS order, before the rest, and marks them .transferred_200; a g200 job encodes those (--limit 200) as soon as
# they are here, the gen job the rest once .transferred is there (it waits for its g200 job). Official first, then the
# g200 jobs, then the gen jobs. A restart takes over the encoders its previous run left going (encode_running.py) and
# never starts a second job on the same output; two encoders on one output would still be safe (robomme_encode.py
# claims each episode).
set -u
GPUS=${GPUS:-}
C=mwam-h100n
R=/workspace/FastWAM-memory2
V=${V:-/mnt/hf/robomme16}
LIMIT=${LIMIT:-200}
CHECK=${CHECK:-}      # an RMBench dense cache here (its RoboTwin raw data too) for robomme_encode.py's pipeline check
# 12-17 22:59 (the first start stopped at the self-check): mwam-h100n has no LIBERO base -- robomme_encode.py only
# records --base's path / sha in IDENTITY.json, it loads the VAE / T5 from the check root's IDENTITY config, so the
# base is not needed -- and no dense_observe_and_pickup_v1, but six other RMBench caches; the first of these present
# is the check root (the check: re-encode its episode 0 and match the cached latents).
# 12-17 23:1x: that check also reads the RMBench cache's RoboTwin raw episode, which is not on the H100 (FileNotFound
# /migration/raid_runtime_v1/.../press_button/.../episode_0000000.hdf5). CHECK_MODE=robomme (default here) checks
# instead against a RoboMME cache made on the 5090 by the same script (robomme_encode.py --check-robomme): the 5090's
# generated ButtonUnmask (53 episodes) / ButtonUnmaskSwap (7), copied to V/ref, re-encoded here from the same
# conversion once that task's copy has .transferred. CHECK then only gives the VAE / T5 config. Jobs wait for it.
CHECK_MODE=${CHECK_MODE:-robomme}
REFS="ButtonUnmask ButtonUnmaskSwap"
CHECKS="dense_observe_and_pickup_v1 dense_press_button_v1 dense_swap_T_v1 dense_cover_blocks_v1 dense_rearrange_blocks_v1 dense_battery_try_v1 dense_blocks_ranking_try_v1"
OFF=${OFF:-"BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"}
GEN=${GEN:-"ButtonUnmask PatternLock StopCube VideoPlaceButton VideoPlaceOrder VideoRepick VideoUnmask ButtonUnmaskSwap InsertPeg MoveCube PickHighlight RouteStick SwingXtimes VideoUnmaskSwap"}
STATUS=$R/outputs/fullft/ROBOMME16_ENCODE_H100.txt
say() { echo "[robomme-enc-h100] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; report; exit 1; }
X() { docker exec $C bash -c "$1"; }
[ "$(docker inspect -f '{{.State.Running}}' $C 2>/dev/null)" = true ] || { echo "$C is not running"; exit 1; }

src() { [ $1 = off ] && echo $V/convert_v4/$2 || echo $V/gen16/convert_v4/$2; }
dst() { [ $1 = off ] && echo $V/dense/dense_robomme_off_$2_v1 || echo $V/dense/dense_robomme_g16_$2_v1; }
REFARGS=""
refpick() {   # sets REFARGS once a reference and its conversion are both here
  [ $CHECK_MODE = robomme ] || { REFARGS=" "; return 0; }
  [ -n "$REFARGS" ] && return 0
  local t
  local cv
  for t in $REFS; do
    [ "$(X "find $V/ref/dense_robomme_g16_${t}_v1/cache -name COMPLETE.json 2>/dev/null | wc -l")" -ge 2 ] || continue
    # 23:3x: the bulk copy runs smallest task first at a few MB/s, so the reference's own episodes are also sent
    # ahead into V/ref/convert_v4/<Task> (RECORDS.json + the npz of the first complete episodes)
    if X "test -s $V/ref/convert_v4/$t/RECORDS.json"; then cv=$V/ref/convert_v4/$t
    elif X "test -e $V/gen16/convert_v4/$t/.transferred"; then cv=$V/gen16/convert_v4/$t
    else continue; fi
    REFARGS="--check-robomme $V/ref/dense_robomme_g16_${t}_v1 --check-convert $cv"
    say "pipeline check: against the 5090's $t cache (V/ref), re-encoded here from the copied conversion ($cv)"
    return 0
  done
  return 1
}
ready() {      # kind task: conversion complete and here
  local s; s=$(src $1 $2)
  X "test -s $s/RECORDS.json" || return 1
  case $1 in
    off)  [ "$(docker inspect -f '{{.State.Running}}' robomme_conv_$2 2>/dev/null)" != true ];;
    g200) X "test -e $s/.transferred_$LIMIT || test -e $s/.transferred";;
    gen)  [ -n "${COMPLETE[g200:$2]:-}" ] && X "test -e $s/.transferred";;
  esac
}
ndone() { X "find $(dst $1 $2) -name COMPLETE.json 2>/dev/null | wc -l"; }
ntotal() {     # episodes the job covers: all of RECORDS.json; g200: the first LIMIT of them
  local n; n=$(X "python3 -c \"import json,sys; print(len(json.load(open(sys.argv[1]))))\" $(src $1 $2)/RECORDS.json 2>/dev/null || echo 0")
  [ $1 = g200 ] && [ "$n" -gt $LIMIT ] && n=$LIMIT
  echo $n
}
report() {
  { echo "== robomme_encode_h100 $(date '+%F %T') on $(hostname); GPUs:$GPUS"
    tail -n 12 $HOME/robomme_encode_h100.log 2>/dev/null
    echo "== kind task | conversion episodes | encoded episodes"
    for t in $OFF; do echo "off $t | $(X "find $(src off $t) -name 'episode_*.npz' ! -name '*.tmp.npz' 2>/dev/null | wc -l") | $(ndone off $t)"; done
    for t in $GEN; do echo "g16 $t | $(X "find $(src gen $t) -name 'episode_*.npz' ! -name '*.tmp.npz' 2>/dev/null | wc -l") | $(ndone gen $t)"; done
    X "df -h $V | tail -n 1; du -sh $V/dense 2>/dev/null"
    nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
  } > /tmp/robomme_enc_h100_status.txt 2>&1
  docker exec -i $C bash -c "cat > $STATUS" < /tmp/robomme_enc_h100_status.txt
}

# ---- checks, GPUs
if [ -z "$CHECK" ]; then
  for c in $CHECKS; do X "test -s $R/outputs/memory_v2/press/$c/IDENTITY.json && test -s $R/outputs/memory_v2/press/$c/RECORDS.json" && { CHECK=$R/outputs/memory_v2/press/$c; break; }; done
fi
[ -n "$CHECK" ] || fail "inside $C: no RMBench dense cache for the pipeline check (looked for: $CHECKS)"
X "test -s $R/scripts/robomme/robomme_encode.py && test -s $CHECK/IDENTITY.json && test -x /opt/mwam/bin/python" \
  || fail "inside $C: need $R/scripts/robomme/robomme_encode.py, $CHECK/IDENTITY.json and /opt/mwam/bin/python"
X "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
COMMIT=$(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-60)
ADOPT=$(X "cd $R && /opt/mwam/bin/python scripts/robomme/encode_running.py" 2>/dev/null | awk 'NF == 3 && $1 ~ /^[0-9]$/')
if [ -z "$GPUS" ]; then   # the cards our running encoders use, then idle ones (< 2000 MiB) among 0-3; at most MAXG
  GPUS=$( { echo "$ADOPT" | awk 'NF == 3 {print $1}'; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits | awk -F', ' '$1 <= 3 && $2 < 2000 {print $1}'; } | awk 'NF && !s[$0]++' | head -n ${MAXG:-3} | tr '\n' ' ')
fi
[ -n "$(echo $GPUS)" ] || fail "no idle GPU among 0-3"
X "mkdir -p $V/dense $V/logs $V/gen16/convert_v4"
say "start on $(hostname); code $COMMIT; check $CHECK_MODE (config from $(basename $CHECK)); GPUs: $GPUS; $(X "df -h $V | tail -n 1 | awk '{print \$4}'") free in $V; official first, then generated"

# ---- the job list: kind:task, official first; skip what is already complete
JOBS=""
for t in $OFF; do JOBS="$JOBS off:$t"; done
for t in $GEN; do JOBS="$JOBS g200:$t"; done
for t in $GEN; do JOBS="$JOBS gen:$t"; done
declare -A RUNNING    # GPU -> kind:task
declare -A COMPLETE   # kind:task -> 1 once encoded in full
T0=$(date +%s); TP=0; WAITED=0
while read -r G k t; do   # encoders a previous run of this script left going: wait for them as for our own
  [ -n "$G" ] || continue
  case " $GPUS " in *" $G "*) RUNNING[$G]=$k:$t; say "running before this start: $k $t on GPU $G (taken over)";;
    *) say "running before this start: $k $t on GPU $G (not one of GPUs $GPUS; left alone)";; esac
done <<< "$ADOPT"
samedst() {   # job -> 0 if a running job writes the same output
  local G j2 k=${1%%:*} t=${1#*:}
  for G in $GPUS; do j2=${RUNNING[$G]:-}; [ -n "$j2" ] || continue
    [ "$(dst ${j2%%:*} ${j2#*:})" = "$(dst $k $t)" ] && return 0; done
  return 1
}
for j in $JOBS; do      # complete before this start (a restart)
  k=${j%%:*}; t=${j#*:}; n=$(ntotal $k $t)
  [ "$n" -gt 0 ] && ready $k $t && [ "$(ndone $k $t)" -ge "$n" ] && { COMPLETE[$j]=1; say "$k $t: complete before ($n episodes)"; }
done
while :; do
  # finished jobs
  for G in $GPUS; do
    j=${RUNNING[$G]:-}; [ -n "$j" ] || continue
    k=${j%%:*}; t=${j#*:}
    if X "test -s $V/logs/encode_${k}_$t.rc"; then
      rc=$(X "cat $V/logs/encode_${k}_$t.rc")
      if [ "$rc" != 0 ]; then X "tail -n 25 $V/logs/encode_${k}_$t.log"; fail "encode $k $t on GPU $G: exit $rc (log $V/logs/encode_${k}_$t.log inside $C)"; fi
      say "encoded $k $t on GPU $G: $(ndone $k $t) episodes, $(X "du -sh $(dst $k $t) | cut -f1")"
      COMPLETE[$j]=1; unset RUNNING[$G]
      [ $k = gen ] && COMPLETE[g200:$t]=1
    fi
  done
  # what is left, and what of it can start
  LEFT=""; READY=""
  for j in $JOBS; do
    [ -n "${COMPLETE[$j]:-}" ] && continue
    LEFT="$LEFT $j"
    samedst $j && continue
    k=${j%%:*}; t=${j#*:}
    refpick && ready $k $t && READY="$READY $j"
  done
  [ -z "$LEFT" ] && break
  # start ready jobs on free GPUs
  for G in $GPUS; do
    [ -n "${RUNNING[$G]:-}" ] && continue
    j=$(echo $READY | cut -d' ' -f1); [ -n "$j" ] || break
    READY=$(echo $READY | cut -s -d' ' -f2-)
    [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i $G | tr -dc 0-9)" -lt 2000 ] || { say "GPU $G is in use by something else; not starting $j there"; continue; }
    k=${j%%:*}; t=${j#*:}
    X "rm -f $V/logs/encode_${k}_$t.rc"
    docker exec -d -e CUDA_VISIBLE_DEVICES=$G $C bash -c "cd $R && PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_encode.py --convert $(src $k $t) --out $(dst $k $t) --check-root $CHECK $REFARGS --tasks $t $([ $k = g200 ] && echo --limit $LIMIT) >> $V/logs/encode_${k}_$t.log 2>&1; echo \$? > $V/logs/encode_${k}_$t.rc" \
      || fail "docker exec encode $k $t"
    RUNNING[$G]=$j
    say "encode $k $t on GPU $G: start ($(ndone $k $t) of $(ntotal $k $t) done before)"
  done
  if [ $(( $(date +%s) - TP )) -ge 1800 ]; then
    TP=$(date +%s); report
    say "progress: running$(for G in $GPUS; do [ -n "${RUNNING[$G]:-}" ] && printf ' %s=GPU%s' "${RUNNING[$G]}" "$G"; done); left$(echo $LEFT | wc -w | awk '{printf " %d", $1}') task(s); $(( ($(date +%s) - T0) / 60 )) min"
  fi
  # nothing running and nothing ready: waiting for inputs (official conversion, the 5090 copy)
  anyrun=0; for G in $GPUS; do [ -n "${RUNNING[$G]:-}" ] && anyrun=1; done
  if [ $anyrun = 0 ] && [ -z "$READY" ]; then
    WAITED=$((WAITED + 2)); [ $WAITED -gt $(( ${WAIT_H:-48} * 60 )) ] && fail "waited ${WAIT_H:-48} h for:$LEFT"
  else WAITED=0; fi
  sleep 120
done
report
say "DONE: $(X "du -sh $V/dense | cut -f1") in $V/dense (dense_robomme_off_<Task>_v1 x 16, dense_robomme_g16_<Task>_v1 x 14)"
report
