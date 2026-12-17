#!/usr/bin/env bash
# ANY HOST WITH ROBOMME'S IMAGE (5090, A40, H100), 12-17 12:1x (Opus). The H100 cannot render (12-17: its driver refuses
# a Vulkan instance -- vk_icdGetInstanceProcAddr gives no vkCreateInstance with the unpacked 580.82.07 libraries -- and
# RoboMME's generator then hangs; 20-min trial with no episode). Same generator as robomme_gen_h100.sh (RoboMME's own
# oracle and RobommeRecordWrapper in robomme:582ab30; seeds 7.0M-8.44M for the 14 new tasks, 9.0M / 9.5M for
# PickXtimes / BinFill as card 54), on a host where RoboMME already renders (the 5090: R0-R2 evaluations; the A40: card
# 54's generation). Writes into the host's own container (C) under its workspace, as robomme_gen_a40.sh does.
#   MODE=trial: N (default 10) kept episodes per task, one process per task (H-32's first day: solver success and
#               seconds per episode per task; GEN_<Task>.json each). MODE=full: N (default 400) per task, W per task.
#   C: the host's container (default: the first of mwam5090, mwam-a40, mwam-h100n that runs); G: GPU (default: least
#   used); TASKS (default all 16); DEADLINE_MIN (stop its own container after m minutes and print its log; 0 = none).
#   5090: docker exec mwam5090 bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam5090 cat /workspace/FastWAM-memory2/scripts/robomme/robomme_gen16.sh > ~/robomme_gen16.sh && MODE=trial G=0 DEADLINE_MIN=90 nohup bash ~/robomme_gen16.sh > ~/robomme_gen16_trial.log 2>&1 &
#   tail -n 25 ~/robomme_gen16_trial.log
# The last line says DONE or FAILED. Nothing is deleted.
set -u
MODE=${MODE:-trial}
TAG=${TAG:-v1}
G=${G:-}
NOFILE=${NOFILE:-65536:65536}
IMG=robomme:582ab30
if [ -z "${C:-}" ]; then
  for c in mwam5090 mwam-a40 mwam-h100n; do
    [ "$(docker inspect -f '{{.State.Running}}' $c 2>/dev/null)" = true ] && { C=$c; break; }
  done
fi
[ -n "${C:-}" ] || { echo "no mwam5090 / mwam-a40 / mwam-h100n container running here"; exit 1; }
R=/workspace/FastWAM-memory2
H=${H:-$HOME/robomme16}
ALL="BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"
TASKS=${TASKS:-$ALL}
say() { echo "[robomme-gen16] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG (robomme_setup_h100.sh first)"
VKCHECK=${VKCHECK:-1}
DEADLINE_MIN=${DEADLINE_MIN:-0}
if [ "$C" = mwam-h100n ]; then
  [ -s $H/VK_FLAGS.txt ] || fail "no $H/VK_FLAGS.txt (robomme_vk_h100.sh first)"
  if [ "$VKCHECK" = 1 ]; then
    [ -f $H/.done_vk ] || fail "the H100's Vulkan libraries are not set up (VKCHECK=0 to try anyway)"
  fi
  VK=$(cat $H/VK_FLAGS.txt)
else
  VK="-e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video"
fi
case $MODE in
  trial) N=${N:-10}; W=1 ;;
  full)  N=${N:-400}; W=${W:-2} ;;
  *) fail "MODE=trial or MODE=full" ;;
esac
if [ -z "$G" ]; then
  G=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits | awk -F', ' '$1 <= 3' | sort -t, -k2 -n | head -n 1 | cut -d, -f1)
fi
NT=$(echo $TASKS | wc -w)
OUT=${OUT:-$R/outputs/robomme_gen16/${MODE}_$TAG}     # inside $C (its workspace), as robomme_gen_a40.sh
VF="--volumes-from $C"
docker exec $C mkdir -p $OUT || fail "cannot create $OUT in $C"
docker run --rm $VF $IMG bash -c "date +%s > $OUT/.visible_from_robomme" > /dev/null 2>&1
docker exec $C test -s $OUT/.visible_from_robomme || fail "a file written by RoboMME's container at $OUT is not seen by $C"
# 12-17 12:3x: full runs size themselves on the trial first (bytes per kept episode in trial_v1, per-episode files plus
# the merged copy) and stop before starting if the container's disk cannot hold N x tasks x DISK_SHARE (concurrent runs
# on the same disk, default 1) with 15 % to spare.
if [ "$MODE" = full ]; then
  TRD=$R/outputs/robomme_gen16/trial_v1
  PER=$(docker exec $C bash -c "b=\$(du -sb $TRD 2>/dev/null | cut -f1); k=\$(cat $TRD/GEN_*.json 2>/dev/null | grep -o '\"kept\": [0-9]*' | awk '{s+=\$2} END {print s+0}'); [ \"\${k:-0}\" -gt 0 ] && echo \$(( b / k )) || echo 0")
  FREE=$(docker exec $C df -B1 --output=avail $OUT | tail -n 1 | tr -d ' ')
  NEED=$(( PER * N * NT * ${DISK_SHARE:-1} * 115 / 100 ))
  say "disk: $(( PER / 1000000 )) MB per kept episode (trial_v1) -> about $(( NEED / 1000000000 )) GB for $NT tasks x $N x ${DISK_SHARE:-1} run(s); free $(( FREE / 1000000000 )) GB"
  [ "${PER:-0}" -gt 0 ] || fail "no trial_v1 to size from (run MODE=trial first)"
  [ "${FREE:-0}" -gt "$NEED" ] || fail "not enough disk in $C for this run (lower N, or fewer tasks per run)"
fi
T=$HOME/robomme_gen16_tools
mkdir -p $T
docker exec $C bash -c "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
COMMIT=$(docker exec $C git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-12)
docker exec $C cat $R/scripts/robomme/robomme_gen.py > $T/robomme_gen.py || fail "copy robomme_gen.py out of $C"
say "start $MODE on $(hostname); code $COMMIT; $NT tasks x $N kept, $W process(es) per task; GPU $G ($(nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader -i $G)); out $OUT; $(nproc) CPUs"
name=robomme_gen16_${MODE}_$TAG
if [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" = "true" ]; then
  say "$name is already running (an earlier start): waiting for it"
else
  docker rm $name > /dev/null 2>&1
  docker run -d --name $name --ulimit nofile=$NOFILE --gpus "device=$G" $VK -v $T:/tools:ro $VF $IMG \
    uv run --no-sync python /tools/robomme_gen.py --out $OUT --n $N --workers $W --tasks $TASKS > /dev/null || fail "docker run"
  say "$name started (detached; survives a logout)"
fi
T0=$(date +%s)
while :; do
  if [ "$DEADLINE_MIN" -gt 0 ] && [ $(( $(date +%s) - T0 )) -gt $(( DEADLINE_MIN * 60 )) ]; then
    say "no end after $DEADLINE_MIN min: its last log lines, then this script's own container is stopped"
    docker logs $name 2>&1 | tail -n 40
    docker stop $name > /dev/null 2>&1; docker rm $name > /dev/null 2>&1
    fail "$name did not finish within $DEADLINE_MIN min (renderer hang?)"
  fi
  code=$(timeout 60 docker wait $name 2>/dev/null) && [ -n "$code" ] && break
  [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" = "true" ] || { code=$(docker inspect -f '{{.State.ExitCode}}' $name 2>/dev/null); break; }
  sleep 30
done
docker logs $name 2>&1 | grep -E "^\[robomme-gen\]|Error|Traceback" | tail -n 40
docker rm $name > /dev/null 2>&1
say "per task (kept / tries = solver success; minutes of all attempts):"
for t in $TASKS; do
  docker exec $C cat $OUT/GEN_$t.json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"  {d['task']:17s} kept {d['kept']:4d} / tries {d['tries']:4d} = {d['expert_success_rate']:.2f}; {d['minutes_of_attempts']:7.1f} min; {d['difficulty']}; errors {d['errors'][:2]}\")" 2>/dev/null || echo "  $t: no GEN_$t.json"
done
[ "${code:-1}" = 0 ] || fail "robomme_gen.py exit ${code:-?} (rows in $OUT/<Task>/gen_w*.jsonl)"
say "DONE ($MODE): $C sees it at $OUT"
