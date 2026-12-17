#!/usr/bin/env bash
# H100 HOST (outside the containers), 12-17 (Opus; Fable's RoboMME decision v2 item 10 / H-32). RoboMME expert
# demonstrations with NEW seeds for all 16 tasks, made and recorded ONLY in RoboMME's own image robomme:582ab30
# (robomme_gen.py = RoboMME's own oracle and RobommeRecordWrapper, the procedure of its tests/_shared/dataset_generation.py;
# seeds 7.0M-8.44M for the 14 new tasks, 9.0M / 9.5M for PickXtimes / BinFill as card 54). Nothing in the environment is
# changed; no labels. Needs robomme_setup_h100.sh (image) and robomme_vk_h100.sh (the H100's Vulkan libraries; its flags
# file ~/robomme16/VK_FLAGS.txt) to have passed. Output inside mwam-h100n's volume: /mnt/hf/robomme16/gen_<MODE>_<TAG>.
#   MODE=trial: 10 kept episodes per task, all 16 tasks, one process per task (H-32's first day: the solver's success
#               rate and seconds per episode per task; GEN_<Task>.json each). No conversion.
#   MODE=full : N (default 400) per task, W processes per task (default 2), tasks in $TASKS (default all 16)
#   G: host GPU for the renderer (default: the least used of 0-3)
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_gen_h100.sh > ~/robomme_gen_h100.sh && MODE=trial nohup bash ~/robomme_gen_h100.sh > ~/robomme_gen_trial.log 2>&1 &
#   tail -n 25 ~/robomme_gen_trial.log
# The last line says DONE or FAILED. Nothing is deleted.
# 12-17 11:0x (user: just run the generation and see whether it fails): VKCHECK=0 starts without robomme_vk_h100.sh's
# pass marker (its flags file is still used); N=<k> sets the kept episodes per task in trial mode too; DEADLINE_MIN=<m>
# stops this script's own container if it has not ended after m minutes (the renderer smoke hung for 10 h instead of
# failing) and prints its last log lines.
set -u
MODE=${MODE:-trial}
TAG=${TAG:-v1}
G=${G:-}
NOFILE=${NOFILE:-65536:65536}
IMG=robomme:582ab30
C=mwam-h100n
R=/workspace/FastWAM-memory2
H=${H:-$HOME/robomme16}
ALL="BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"
TASKS=${TASKS:-$ALL}
say() { echo "[robomme-gen-h100] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG (robomme_setup_h100.sh first)"
VKCHECK=${VKCHECK:-1}
DEADLINE_MIN=${DEADLINE_MIN:-0}
[ -s $H/VK_FLAGS.txt ] || fail "no $H/VK_FLAGS.txt (robomme_vk_h100.sh first)"
if [ "$VKCHECK" = 1 ]; then
  [ -f $H/.done_vk ] || fail "the H100's Vulkan libraries are not set up (robomme_vk_h100.sh first; VKCHECK=0 to try anyway)"
else
  say "VKCHECK=0: starting without the renderer pass marker; deadline ${DEADLINE_MIN} min (0 = none)"
fi
VK=$(cat $H/VK_FLAGS.txt)
case $MODE in
  trial) N=${N:-10}; W=1 ;;
  full)  N=${N:-400}; W=${W:-2} ;;
  *) fail "MODE=trial or MODE=full" ;;
esac
if [ -z "$G" ]; then
  G=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits | awk -F', ' '$1 <= 3' | sort -t, -k2 -n | head -n 1 | cut -d, -f1)
fi
OUT=/mnt/hf/robomme16/gen_${MODE}_$TAG
VF="--volumes-from $C"
docker exec $C mkdir -p $OUT || fail "cannot create $OUT in $C"
docker run --rm $VF $IMG bash -c "date +%s > $OUT/.visible_from_robomme" > /dev/null 2>&1
docker exec $C test -s $OUT/.visible_from_robomme || fail "a file written by RoboMME's container at $OUT is not seen by $C"
T=$H/gen_tools
mkdir -p $T
docker exec $C bash -c "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
COMMIT=$(docker exec $C git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-12)
docker exec $C cat $R/scripts/robomme/robomme_gen.py > $T/robomme_gen.py || fail "copy robomme_gen.py out of $C"
NT=$(echo $TASKS | wc -w)
say "start $MODE on $(hostname); code $COMMIT; $NT tasks x $N kept, $W process(es) per task; GPU $G ($(nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader -i $G)); out $OUT; $(nproc) CPUs"
name=robomme_gen_${MODE}_$TAG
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
say "DONE ($MODE): mwam-h100n sees it at $OUT"
