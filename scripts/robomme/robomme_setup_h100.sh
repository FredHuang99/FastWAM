#!/usr/bin/env bash
# H100 HOST (outside the containers), 12-16 23:xx (Opus; MemWAM_RoboMME16_Plan_20261216 sections 5-7). User 12-16 23:1x:
# RoboMME's 16 tasks are the second benchmark; evaluations mainly on the H100 (A40 second); MEMOBench paused.
# RoboMME runs only in its own image, built from the same pinned commit and Dockerfile as the A40's and the 5090's
# (robomme:582ab30). Nothing is deleted.
# Where things go (12-16 23:17, the user's df: the home disk /mnt/hdd3 has 103 GB left; /mnt/hdd2 has 9.7 TB, and
# mwam-h100n's docker volume lives there, but its folders are root's, not the user's):
#   H = $HOME/robomme16 (host, small): RoboMME's checkout, logs, step markers
#   V = /mnt/hf/robomme16 inside mwam-h100n (its volume on /mnt/hdd2): the HDF5 and the inventory. RoboMME's containers
#       reach the same folder with --volumes-from mwam-h100n (checked first with a marker file written from one side and
#       read from the other); later the conversion and the encoding inside mwam-h100n read it without a copy.
#   all        build, smoke, volume check, data, inventory in that order; each skipped when its marker exists; a failed
#              smoke does not stop the rest (it only decides whether this machine can evaluate)
#   build      1 clone RoboMME/robomme_benchmark at 582ab30 into $H; 2 docker build robomme:582ab30 (10-30 min)
#   smoke      RoboMME's run_example.py, PickXtimes test episode 0, on GPU $G: does SAPIEN's Vulkan renderer start on
#              an H100 (no display engine)? The plan's risk list asks this first; the A40 and the 5090 pass it.
#   volume     make V inside mwam-h100n, free space there (needs >= 300 GB), marker check through --volumes-from
#   data       the 16 tasks' training HDF5 from Yinpei/robomme_data_h5 (record_dataset_<Task>.h5.tar.xz, 56.4 GB as
#              recorded 11-22) into V/data, up to 5 tries 2 min apart (the 13:57 Xet error on this machine), unpacked
#              there inside mwam-h100n (tar, else Python's tarfile); archives stay
#   inventory  scripts/robomme/robomme_inventory16.py over the 16 files (CPU, one process per task):
#              V/INVENTORY16.json and V/INVENTORY16_episodes.jsonl (descriptive; nothing registered reads it)
#   audit      (not part of all) H-21 A1 / A3 + H-22 B1-B4: scripts/robomme/robomme_audit16.py over the 16 files (CPU):
#              V/audit/AUDIT16.json, V/audit/audit_strips/*.png; readings registered in H21_H22_AUDIT_REGISTERED.md
#   convert    (not part of all) the official training data -> V/convert_v4/<Task>: robomme_convert.py --keep-video
#              (demonstration rows kept and marked, never a training target; rule-v4 events), one container per task
#   status     what is done; image; free space in V
# G (unless set): the GPU among 0-3 with the least memory in use.
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_setup_h100.sh > ~/robomme_setup_h100.sh && nohup bash ~/robomme_setup_h100.sh all > ~/robomme_setup_h100.log 2>&1 &
#   tail -n 20 ~/robomme_setup_h100.log
set -u
C=mwam-h100n
R=/workspace/FastWAM-memory2
COMMIT=582ab30fa95ce5503261e03dbc7d4f37937dc39e
IMG=robomme:582ab30
NOFILE=${NOFILE:-65536:65536}
H=${H:-$HOME/robomme16}
V=${V:-/mnt/hf/robomme16}
VF="--volumes-from $C"
TASKS="BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"
say() { echo "[robomme-h100] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
docker inspect $C > /dev/null 2>&1 || fail "no container $C"
mkdir -p $H/runs || fail "cannot create $H"
X() { docker exec $C bash -c "$1"; }                       # a command inside mwam-h100n (root there)
vfree() { X "df -Pk $V | tail -n 1" | awk '{printf "%d", $4/1e6}'; }

pick_gpu() {
  [ -n "${G:-}" ] && return
  G=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits 2>/dev/null | awk -F', ' '$1 <= 3' | sort -t, -k2 -n | head -n 1 | cut -d, -f1)
  G=${G:-0}
}

do_build() {
  [ -d $H/robomme_benchmark/.git ] || git clone -q https://github.com/RoboMME/robomme_benchmark $H/robomme_benchmark || fail "git clone"
  git -C $H/robomme_benchmark fetch -q origin $COMMIT 2>/dev/null || git -C $H/robomme_benchmark fetch -q origin
  git -C $H/robomme_benchmark checkout -q $COMMIT || fail "checkout $COMMIT"
  say "checked out $(git -C $H/robomme_benchmark log --oneline -1 | cut -c1-70)"
  if docker image inspect $IMG > /dev/null 2>&1; then say "$IMG exists"
  else
    # 12-16 23:25: the first build stopped at RoboMME's `apt-get update && apt-get install` (exit code 100) after ~5
    # min of retries -- the build's own bridge network could not reach the package mirrors (most likely its DNS: Docker
    # swaps a local resolver for public ones this network may block) while the host itself reaches GitHub. The build
    # now uses the host's network; on a failure the apt error lines are printed first.
    say "docker build $IMG with the host's network (about 10-30 min)"
    (cd $H/robomme_benchmark && docker build --network host --ulimit nofile=$NOFILE -t $IMG . > $H/BUILD.log 2>&1) || {
      grep -E "Err:|E: |W: |Temporary failure|Could not resolve|Failed to fetch|Unable to locate|Hash Sum" $H/BUILD.log | tail -n 12
      tail -n 8 $H/BUILD.log; fail "docker build (log $H/BUILD.log)"; }
    say "built: $(docker image inspect $IMG --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}')"
  fi
}

do_smoke() {
  pick_gpu
  say "smoke: PickXtimes test episode 0, GPU $G ($(nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader -i $G 2>/dev/null))"
  docker run --rm --ulimit nofile=$NOFILE --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -v $H/runs:/app/runs $IMG \
    bash -c 'uv run --no-sync python -c "import torch, sapien, mani_skill; print(\"versions torch\", torch.__version__, \"sapien\", sapien.__version__, \"mani_skill\", mani_skill.__version__)" && uv run --no-sync scripts/run_example.py --dataset test --task-id PickXtimes --episode-idx 0 --action-space-type joint_angle' \
    > $H/SMOKE.log 2>&1 || { tail -n 30 $H/SMOKE.log; fail "smoke (log $H/SMOKE.log): the renderer may not start on this GPU"; }
  grep -E "^versions|Task goal|Outcome|Running task" $H/SMOKE.log
  say "smoke passed on GPU $G"
}

do_volume() {
  X "mkdir -p $V/data $V/tools" || fail "mkdir $V inside $C"
  local free; free=$(vfree)
  say "$V inside $C: ${free} GB free"
  [ "${free:-0}" -ge 300 ] || fail "only ${free} GB free in $V (need >= 300)"
  local tag="probe_$(date +%s)_$$"
  X "echo $tag > $V/.probe" || fail "write the marker"
  # the image's entrypoint prints NVIDIA's CUDA banner first (12-17 00:12: the marker came back right after it), so
  # only the last line counts
  local got; got=$(docker run --rm $VF $IMG cat $V/.probe 2>&1 | tail -n 1)
  [ "$got" = "$tag" ] || fail "RoboMME's container does not see $V the way $C does (--volumes-from read: '$got')"
  say "RoboMME's container sees $V through --volumes-from $C"
}

do_data() {
  say "listing the dataset's files"
  docker run --rm --network host $IMG uv run --no-sync python -c "from huggingface_hub import list_repo_files; print('\n'.join(list_repo_files('Yinpei/robomme_data_h5', repo_type='dataset')))" \
    > $H/REPO_FILES.txt 2> $H/REPO_FILES.err || { tail -n 5 $H/REPO_FILES.err; fail "cannot list Yinpei/robomme_data_h5"; }
  files=""; missing=""
  for t in $TASKS; do
    f=$(grep -E "(^|/)record_dataset_$t\.h5\.tar\.xz$" $H/REPO_FILES.txt | head -n 1)
    if [ -n "$f" ]; then files="$files $f"; else missing="$missing $t"; fi
  done
  [ -z "$missing" ] || { cat $H/REPO_FILES.txt; fail "no archive for:$missing (file list above)"; }
  say "downloading 16 archives into $V/data ($(vfree) GB free)"
  for k in 1 2 3 4 5; do
    docker run --rm --network host $VF $IMG uv run --no-sync hf download Yinpei/robomme_data_h5 $files --repo-type dataset \
      --local-dir $V/data > $H/DOWNLOAD.log 2>&1 && break
    tail -n 3 $H/DOWNLOAD.log; say "download try $k failed"; [ $k = 5 ] && fail "download (log $H/DOWNLOAD.log)"; sleep 120
  done
  for t in $TASKS; do
    a=$(X "find $V/data -name record_dataset_$t.h5.tar.xz | head -n 1")
    [ -n "$a" ] || fail "missing the archive of $t after the download"
    if ! X "test -e $V/data/record_dataset_$t.h5"; then
      h=$(X "find $V/data -name record_dataset_$t.h5 | head -n 1")
      if [ -z "$h" ]; then
        X "tar -xJf $a -C $V/data 2> /dev/null || /opt/hf-tools/bin/python -c \"import tarfile; tarfile.open('$a').extractall('$V/data')\"" || fail "unpack $a"
        h=$(X "find $V/data -name record_dataset_$t.h5 | head -n 1")
      fi
      [ -n "$h" ] || fail "no record_dataset_$t.h5 after unpacking $a"
      [ "$h" = $V/data/record_dataset_$t.h5 ] || X "ln -sf '${h#$V/data/}' $V/data/record_dataset_$t.h5" || fail "link $h"
    fi
    say "$t: archive $(X "du -h $a | cut -f1"), h5 $(X "du -hL $V/data/record_dataset_$t.h5 | cut -f1")"
  done
  say "data done: $(X "du -shL $V/data | cut -f1") in $V/data; $(vfree) GB free"
}

do_inventory() {
  X "cp $R/scripts/robomme/robomme_inventory16.py $V/tools/" || fail "copy robomme_inventory16.py inside $C"
  say "inventory: 16 tasks, one process each (CPU)"
  docker run --rm $VF $IMG uv run --no-sync python $V/tools/robomme_inventory16.py --data $V/data --out $V \
    > $H/INVENTORY16.log 2>&1 || { tail -n 25 $H/INVENTORY16.log; fail "inventory (log $H/INVENTORY16.log)"; }
  grep "^\[inv16\]" $H/INVENTORY16.log
}

do_audit() {  # H-21 A1 / A3 and H-22 B1-B4 (registered 3c48cbc before any RoboMME data was read)
  X "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
  X "cp $R/scripts/robomme/robomme_audit16.py $R/src/fastwam/fullft/robomme_events_v4.py $V/tools/" || fail "copy the audit's code inside $C"
  say "audit: code $(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-60); 16 tasks, one process each (CPU)"
  docker run --rm $VF $IMG uv run --no-sync python $V/tools/robomme_audit16.py --data $V/data --out $V/audit \
    > $H/AUDIT16.log 2>&1 || { tail -n 25 $H/AUDIT16.log; fail "audit (log $H/AUDIT16.log)"; }
  grep "^\[audit16\]" $H/AUDIT16.log
}

do_convert() {  # official data -> our per-episode format WITH the demonstration rows (P-a / P-b) and rule-v4 events
  X "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
  X "mkdir -p $V/tools/convert && cp $R/scripts/robomme/robomme_convert.py $R/scripts/robomme/h5_events.py $R/src/fastwam/fullft/events.py $R/src/fastwam/fullft/robomme_events_v4.py $V/tools/convert/" \
    || fail "copy the conversion's code inside $C"
  local commit; commit=$(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-12)
  say "convert (--keep-video): 16 tasks in parallel, one container each (CPU); code $commit; out $V/convert_v4/<Task>"
  for t in $TASKS; do
    docker rm robomme_conv_$t > /dev/null 2>&1
    docker run -d --name robomme_conv_$t $VF $IMG uv run --no-sync python $V/tools/convert/robomme_convert.py --data $V/data \
      --out $V/convert_v4/$t --metadata /app/src/robomme/env_metadata --tasks $t --keep-video --commit "$commit" > /dev/null \
      || fail "start the conversion of $t"
  done
  local bad=""
  for t in $TASKS; do
    code=$(docker wait robomme_conv_$t 2>/dev/null)
    docker logs robomme_conv_$t 2>&1 | grep -E "^\[convert\] ($t: [0-9]+ episodes,|DONE|FAILED)" | tail -n 2
    [ "$code" = 0 ] || { bad="$bad $t"; docker logs robomme_conv_$t 2>&1 | tail -n 5; }
    docker rm robomme_conv_$t > /dev/null 2>&1
  done
  [ -z "$bad" ] || fail "conversion failed for:$bad"
  say "converted: $(X "du -sh $V/convert_v4 | cut -f1") in $V/convert_v4; $(vfree) GB free"
}

step() {  # name, function: run unless its marker exists
  if [ -f $H/.done_$1 ]; then say "$1: done before ($(cat $H/.done_$1))"; return; fi
  say "===== $1"; $2; date '+%F %T' > $H/.done_$1
}

case "${1:-}" in
all)
  say "start on $(hostname); code $(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-60); host dir $H; data $V inside $C"
  step build do_build
  if [ -f $H/.done_smoke ]; then say "smoke: done before ($(cat $H/.done_smoke))"
  else say "===== smoke"; if ( do_smoke ); then date '+%F %T' > $H/.done_smoke; SMOKE=passed; else SMOKE=FAILED; say "smoke FAILED: continuing with the data"; fi; fi
  step volume do_volume; step data do_data; step inventory do_inventory
  say "DONE (data $V/data inside $C; inventory $V/INVENTORY16.json; smoke ${SMOKE:-passed before}, log $H/SMOKE.log)"
  ;;
build) do_build;;
smoke) do_smoke;;
volume) do_volume;;
data) do_data;;
inventory) do_inventory;;
audit) [ -f $H/.done_data ] || fail "data not downloaded yet (all)"; do_audit;;
convert) [ -f $H/.done_data ] || fail "data not downloaded yet (all)"; step convert do_convert;;
status)
  for s in build smoke volume data inventory; do echo "$s: $(cat $H/.done_$s 2>/dev/null || echo not done)"; done
  docker image inspect $IMG --format '{{.Id}} {{.Size}}' 2>/dev/null || echo "no image $IMG"
  echo "$V inside $C: $(vfree) GB free"
  ;;
*) echo "usage: all | build | smoke | volume | data | inventory | status (env H, V, G)"; exit 2;;
esac
