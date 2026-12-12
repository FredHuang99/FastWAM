#!/usr/bin/env bash
# A40 HOST (outside the containers), 12-12 (Opus; plan v25 5.3 card 54's data = claude/MemWAM_Plan_v25_20261212.md,
# user approved 14:38). More PickXtimes / BinFill expert demonstrations with new seeds, made and recorded ONLY in
# RoboMME's own image robomme:582ab30 (robomme_gen.py: RoboMME's oracle + RobommeRecordWrapper), then converted there
# (robomme_convert.py, unchanged, CPU) -- written straight into mwam-a40's workspace (outputs/robomme_gen/<mode>), so the
# A40 queue can encode them next. mwam-a40's Python and files are not touched; the resident client mwam_robomme_a40 is
# not touched.
#   MODE=smoke: 4 episodes per task, 1 process per task (the plan's "small batch": does generation run here, what does an
#               episode cost, does the conversion read the result)
#   MODE=full : 400 episodes per task, W processes per task (default 3)
# Usage (G = a host GPU index for RoboMME's renderer; default: the one mwam_robomme_a40 uses):
#   docker exec mwam-a40 cat /workspace/FastWAM-memory2/scripts/robomme/robomme_gen_a40.sh > ~/robomme_gen_a40.sh
#   MODE=smoke bash ~/robomme_gen_a40.sh > ~/robomme_gen_smoke.log 2>&1; tail -n 25 ~/robomme_gen_smoke.log
#   MODE=full setsid nohup bash ~/robomme_gen_a40.sh > ~/robomme_gen_full.log 2>&1 &     (tail -n 5 ~/robomme_gen_full.log)
# The last line says DONE or FAILED.
set -u
MODE=${MODE:-smoke}
G=${G:-}
W=${W:-3}
NOFILE=${NOFILE:-65536:65536}
IMG=robomme:582ab30
C=mwam-a40
R=/workspace/FastWAM-memory2
say() { echo "[robomme-gen-a40] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
if command -v flock > /dev/null; then exec 9> $HOME/.robomme_gen_a40.lock; flock -n 9 || fail "another robomme_gen_a40.sh is running (one at a time)"; fi
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG"
if [ -z "$G" ]; then     # default: the GPU the resident client mwam_robomme_a40 renders on
  G=$(docker inspect mwam_robomme_a40 --format '{{range .HostConfig.DeviceRequests}}{{range .DeviceIDs}}{{.}} {{end}}{{end}}' 2>/dev/null | awk '{print $1}' | tr -d '"')
  [ -n "$G" ] || G=0
fi
case $MODE in
  smoke) N=4; W=1 ;;
  full)  N=400 ;;
  *) fail "MODE=smoke or MODE=full" ;;
esac
TAG=${TAG:-r2}     # 12-12 16:4x: a new folder per attempt (the first smoke recorded no step: save_video was off); nothing deleted
W_OUT=$R/outputs/robomme_gen/${MODE}_$TAG     # the folder as mwam-a40 sees it
# 12-12 17:3x: RoboMME's container gets mwam-a40's own mounts (--volumes-from) and writes to the SAME container path,
# so nothing depends on which host folder backs it (two host-path guesses, 17:0x and 17:3x, were not what mwam-a40 sees)
VF="--volumes-from $C"
OUT=$W_OUT
docker exec $C mkdir -p $W_OUT/convert || fail "cannot create $W_OUT in $C"
docker run --rm $VF $IMG bash -c "date +%s > $W_OUT/.visible_from_robomme" 2>&1 | tail -n 3
docker exec $C test -s $W_OUT/.visible_from_robomme || fail "a file written by RoboMME's container at $W_OUT (--volumes-from $C) is not seen by $C"
T=$HOME/robomme_gen_tools
mkdir -p $T
docker exec $C bash -c "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
COMMIT=$(docker exec $C git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-12)
for f in scripts/robomme/robomme_gen.py scripts/robomme/robomme_convert.py scripts/robomme/h5_events.py src/fastwam/fullft/events.py; do
  docker exec $C cat $R/$f > $T/$(basename $f) || fail "copy $f out of $C"
done
say "start $MODE on $(hostname); code $COMMIT; $N episodes per task, $W process(es) per task, GPU $G ($(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader -i $G 2>/dev/null)); out $OUT ($(docker exec $C df -h $W_OUT | tail -n 1 | awk '{print $4}') free)"
say "===== 1 generation (robomme_gen.py, RoboMME's oracle, new seeds 9.0M / 9.5M+)"
detached() {     # name, docker-run args...: run detached (survives the ssh logout); log lines to stderr; prints the exit code
  local name=$1; shift
  if [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" = "true" ]; then
    say "$name is already running (an earlier start): waiting for it" >&2
  else
    docker rm $name > /dev/null 2>&1      # our own finished container of the same name, if any
    docker run -d --name $name "$@" > /dev/null || { echo 125; return; }
    say "$name started (detached)" >&2
  fi
  local code=""
  while :; do      # a waiting client killed by a hang-up just waits again; the container is not affected
    code=$(docker wait $name 2>/dev/null)
    [ -n "$code" ] && break
    if [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" != "true" ]; then
      code=$(docker inspect -f '{{.State.ExitCode}}' $name 2>/dev/null); break
    fi
    sleep 30
  done
  docker logs $name 2>&1 | grep -E "^\[robomme-gen\]|^\[convert\]|Error|error|Traceback" | tail -n 60 >&2
  docker rm $name > /dev/null 2>&1
  echo ${code:-1}
}
# 12-13 00:4x: the first full run died at 18:21 with exit 129 (SIGHUP: the attached `docker run` proxied the logout's
# hang-up to the generator; nohup does not cover that). Both steps now run as detached containers; resumable.
rc=$(detached robomme_gen_${MODE}_$TAG --ulimit nofile=$NOFILE --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video \
  -v $T:/tools:ro $VF $IMG uv run --no-sync python /tools/robomme_gen.py --out $W_OUT --n $N --workers $W)
for t in PickXtimes BinFill; do say "GEN_$t: $(docker exec $C cat $W_OUT/GEN_$t.json 2>/dev/null | tr -d '\n' | cut -c1-400)"; done
[ $rc = 0 ] || fail "robomme_gen.py exit $rc (rows in $W_OUT/<Task>/gen_w*.jsonl)"
say "===== 2 conversion (robomme_convert.py, CPU)"
crc=$(detached robomme_convert_${MODE}_$TAG -v $T:/tools:ro $VF $IMG uv run --no-sync python \
  /tools/robomme_convert.py --data $W_OUT/data --out $W_OUT/convert --metadata /app/src/robomme/env_metadata --tasks PickXtimes BinFill \
  --commit "$COMMIT")
[ "$crc" = 0 ] || fail "robomme_convert.py exit $crc"
docker exec $C test -s $W_OUT/convert/RECORDS.json || fail "no RECORDS.json from the conversion"
say "converted: $(docker exec $C /opt/mwam/bin/python -c "import json;r=json.load(open('$W_OUT/convert/RECORDS.json'));print(len(r),'episodes')" 2>/dev/null) ($(docker exec $C du -sh $W_OUT/convert | cut -f1)) in $W_OUT/convert"
say "DONE ($MODE): mwam-a40 sees it at $W_OUT"
