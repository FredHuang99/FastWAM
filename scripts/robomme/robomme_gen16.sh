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
#   GD: a host folder for the output (see below; 12-17 full runs on the 5090: GD=$HOME/robomme16_gen on its 3.6 TB root
#   disk, DISK_TASKS = the 14 tasks of both runs). STALL_MIN: stop when nothing is logged that long (full: from the trial).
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
# 12-17 12:4x: GD = a folder on this host (a big disk) for the output instead of C's workspace. It is mounted into
# RoboMME's container at the same path, and the per-task files are merged by HDF5 external links (robomme_gen.py
# --link, absolute paths) instead of a second copy, so whatever reads data/record_dataset_<Task>.h5 later mounts GD at
# that same path. Without GD: C's workspace and copies, as before.
GD=${GD:-}
if [ -n "$GD" ]; then
  mkdir -p "$GD" || fail "cannot create $GD on this host"
  GD=$(cd "$GD" && pwd -P)
  OUT=${OUT:-$GD/${MODE}_$TAG}
  VF="-v $GD:$GD"
  LINK=--link; COPYF=1; WHERE="this host"
  X() { bash -c "$1"; }
  mkdir -p $OUT && chmod a+rwx $OUT || fail "cannot create $OUT on this host"
else
  OUT=${OUT:-$R/outputs/robomme_gen16/${MODE}_$TAG}     # inside $C (its workspace), as robomme_gen_a40.sh
  VF="--volumes-from $C"
  LINK=; COPYF=2; WHERE="$C"
  X() { docker exec $C bash -c "$1"; }
  X "mkdir -p $OUT" || fail "cannot create $OUT in $C"
fi
docker run --rm $VF $IMG bash -c "date +%s > $OUT/.visible_from_robomme" > /dev/null 2>&1
X "test -s $OUT/.visible_from_robomme" || fail "a file written by RoboMME's container at $OUT is not seen on $WHERE"
# Full runs size themselves on the trial (trial_v1 in C, per task: bytes of <Task>/work, i.e. the per-episode files,
# per kept episode; minutes of attempts per kept episode). Disk: the tasks DISK_TASKS (default TASKS; give all tasks of
# the runs sharing this disk) x N, twice that when merged by copies, x DISK_SHARE (default 1), + 15 %, less what
# ${MODE}_* next to OUT already holds (a restart). Time: the slowest task at the trial's pace with W processes; a stall
# = no attempt logged for STALL_MIN minutes (default 10 x the slowest trial attempt, at least 30) stops the run.
STALL=0
if [ "$MODE" = full ]; then
  TRD=$R/outputs/robomme_gen16/trial_v1
  DT=${DISK_TASKS:-$TASKS}
  TS=""
  for t in $(echo $DT $TASKS | tr ' ' '\n' | sort -u); do
    b=$(docker exec $C du -sb $TRD/$t/work 2>/dev/null | cut -f1)
    j=$(docker exec $C cat $TRD/GEN_$t.json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['kept'], d['minutes_of_attempts'], d['tries'])" 2>/dev/null)
    [ -n "$b" ] && [ -n "$j" ] || fail "no trial_v1 numbers for $t in $C (MODE=trial TASKS=$t first)"
    TS="$TS $t:$b:${j// /:}"
  done
  read NEED ETA STALL < <(python3 - "$N" "$W" "$COPYF" "${DISK_SHARE:-1}" "$DT" "$TASKS" $TS <<'PY'
import sys
n, w, cf, share = (int(x) for x in sys.argv[1:5])
dt, ts = sys.argv[5].split(), sys.argv[6].split()
d = {}
for s in sys.argv[7:]:
    t, b, k, m, tr = s.split(":")
    d[t] = (int(b), int(k), float(m), int(tr))
need = sum(d[t][0] / d[t][1] * n * cf for t in dt) * share * 1.15
eta = max(d[t][2] / d[t][1] * n / w for t in ts) / 60
stall = max(30, int(10 * max(d[t][2] / max(d[t][3], 1) for t in ts)) + 1)
print(int(need), round(eta, 1), stall)
PY
)
  USED=$(X "du -sbc $(dirname $OUT)/${MODE}_* 2>/dev/null | tail -n 1 | cut -f1")
  LEFT=$(( NEED - ${USED:-0} )); [ $LEFT -gt 0 ] || LEFT=0
  FREE=$(X "df -B1 --output=avail $OUT" | tail -n 1 | tr -d ' ')
  say "disk: about $(( NEED / 1000000000 )) GB for $(echo $DT | wc -w) task(s) x $N ($([ $COPYF = 1 ] && echo 'merged by links' || echo 'merged by copies')), $(( ${USED:-0} / 1000000000 )) GB already there; free $(( FREE / 1000000000 )) GB on $(X "df --output=source,target $OUT" | tail -n 1 | tr -s ' ')"
  [ "${NEED:-0}" -gt 0 ] || fail "could not size from trial_v1"
  [ "${FREE:-0}" -gt "$LEFT" ] || fail "not enough disk for this run (GD= a bigger disk, lower N, or fewer tasks)"
  say "time: about $ETA h at the trial's pace (the slowest task, $W process(es) each; more processes at once than the trial, so likely longer); a stall = $STALL min without an attempt logged"
fi
STALL_MIN=${STALL_MIN:-$STALL}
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
    uv run --no-sync python /tools/robomme_gen.py --out $OUT --n $N --workers $W $LINK --tasks $TASKS > /dev/null || fail "docker run"
  say "$name started (detached; survives a logout)"
fi
T0=$(date +%s); TP=$T0
while :; do
  if [ "$DEADLINE_MIN" -gt 0 ] && [ $(( $(date +%s) - T0 )) -gt $(( DEADLINE_MIN * 60 )) ]; then
    say "no end after $DEADLINE_MIN min: its last log lines, then this script's own container is stopped"
    docker logs $name 2>&1 | tail -n 40
    docker stop $name > /dev/null 2>&1; docker rm $name > /dev/null 2>&1
    fail "$name did not finish within $DEADLINE_MIN min (renderer hang?)"
  fi
  if [ "$STALL_MIN" -gt 0 ] && [ $(( $(date +%s) - T0 )) -gt $(( STALL_MIN * 60 )) ] && \
     [ -z "$(X "find $OUT -maxdepth 3 \( -name 'gen_w*.jsonl' -o -name '.record_dataset_*.tmp' -o -name 'record_dataset_*.h5' \) -mmin -$STALL_MIN 2>/dev/null | head -n 1")" ]; then
    say "nothing logged for $STALL_MIN min: its last log lines, then this script's own container is stopped (a restart resumes)"
    docker logs $name 2>&1 | tail -n 40
    docker stop $name > /dev/null 2>&1; docker rm $name > /dev/null 2>&1
    fail "$name stalled ($STALL_MIN min without an attempt logged)"
  fi
  if [ $(( $(date +%s) - TP )) -ge 1800 ]; then
    TP=$(date +%s)
    say "progress: kept $(X "cat $OUT/*/gen_w*.jsonl 2>/dev/null | grep -c '\"ok\": true'") of $(( N * NT )), failed attempts $(X "cat $OUT/*/gen_w*.jsonl 2>/dev/null | grep -c '\"ok\": false'"); $(( ($(date +%s) - T0) / 60 )) min"
  fi
  code=$(timeout 60 docker wait $name 2>/dev/null) && [ -n "$code" ] && break
  [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" = "true" ] || { code=$(docker inspect -f '{{.State.ExitCode}}' $name 2>/dev/null); break; }
  sleep 30
done
docker logs $name 2>&1 | grep -E "^\[robomme-gen\]|Error|Traceback" | tail -n 40
docker rm $name > /dev/null 2>&1
say "per task (kept / tries = solver success; minutes of all attempts):"
for t in $TASKS; do
  X "cat $OUT/GEN_$t.json" 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"  {d['task']:17s} kept {d['kept']:4d} / tries {d['tries']:4d} = {d['expert_success_rate']:.2f}; {d['minutes_of_attempts']:7.1f} min; {d['difficulty']}; errors {d['errors'][:2]}\")" 2>/dev/null || echo "  $t: no GEN_$t.json"
done
[ "${code:-1}" = 0 ] || fail "robomme_gen.py exit ${code:-?} (rows in $OUT/<Task>/gen_w*.jsonl)"
say "DONE ($MODE): $WHERE has it at $OUT"
