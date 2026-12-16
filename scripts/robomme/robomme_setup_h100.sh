#!/usr/bin/env bash
# H100 HOST (outside the containers), 12-16 23:xx (Opus; MemWAM_RoboMME16_Plan_20261216 sections 5-7). User 12-16 23:1x:
# RoboMME's 16 tasks are the second benchmark; evaluations mainly on the H100 (A40 second); MEMOBench paused.
# RoboMME runs only in its own image, built from the same pinned commit and Dockerfile as the A40's and the 5090's
# (robomme:582ab30). mwam-h100n is not touched, except that two of our files are read out of its checkout (docker exec
# ... cat) and its mounts are read (docker inspect) to place the data where it can later see it. Nothing is deleted.
#   all        build, smoke, data, inventory in that order; each one skipped when its marker exists
#   build      1 clone RoboMME/robomme_benchmark at 582ab30 into $D; 2 docker build robomme:582ab30 (10-30 min)
#   smoke      RoboMME's run_example.py, PickXtimes test episode 0, on GPU $G: does SAPIEN's Vulkan renderer start on
#              an H100 (no display engine)? The plan's risk list asks this first; the A40 and the 5090 pass it.
#   data       the 16 tasks' training HDF5 from Yinpei/robomme_data_h5 (record_dataset_<Task>.h5.tar.xz, 56.4 GB as
#              recorded 11-22) into $D/data, up to 5 tries 2 min apart (the 13:57 Xet error on this machine), then
#              unpacked there (archives stay)
#   inventory  scripts/robomme/robomme_inventory16.py over the 16 files (CPU, one process per task):
#              $D/INVENTORY16.json and $D/INVENTORY16_episodes.jsonl (descriptive; nothing registered reads it)
#   status     what is done; image; free space
# $D (unless set): <the source of mwam-h100n's writable mount with the most free space>/robomme16, so the conversion and
#   encoding can later run inside mwam-h100n without a copy; its path inside mwam-h100n goes to $D/WHERE.txt.
#   Needs >= 300 GB free (56 GB archives + the unpacked HDF5, size unknown).
# G (unless set): the GPU among 0-3 with the least memory in use.
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_setup_h100.sh > ~/robomme_setup_h100.sh && nohup bash ~/robomme_setup_h100.sh all > ~/robomme_setup_h100.log 2>&1 &
#   tail -n 20 ~/robomme_setup_h100.log
set -u
C=mwam-h100n
R=/workspace/FastWAM-memory2
COMMIT=582ab30fa95ce5503261e03dbc7d4f37937dc39e
IMG=robomme:582ab30
NOFILE=${NOFILE:-65536:65536}
TASKS="BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"
say() { echo "[robomme-h100] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
docker inspect $C > /dev/null 2>&1 || fail "no container $C"

if [ -z "${D:-}" ]; then
  best=""; bestdst=""; bestfree=0
  while read -r src dst; do
    [ -n "$src" ] && [ -d "$src" ] && [ -w "$src" ] || continue
    free=$(df -Pk "$src" 2>/dev/null | tail -n 1 | awk '{print $4}')
    [ -n "$free" ] && [ "$free" -gt "$bestfree" ] && { best=$src; bestdst=$dst; bestfree=$free; }
  done < <(docker inspect $C --format '{{range .Mounts}}{{.Source}} {{.Destination}}{{"\n"}}{{end}}')
  if [ -n "$best" ]; then D=${best%/}/robomme16; DIN=${bestdst%/}/robomme16
  else D=$HOME/robomme16; DIN=""; fi
else
  DIN=""
fi
mkdir -p $D/data $D/tools $D/runs || fail "cannot create $D"
FREE_GB=$(df -Pk $D | tail -n 1 | awk '{printf "%d", $4/1e6}')
echo "host $D; inside $C: ${DIN:-not mounted (a copy will be needed later)}" > $D/WHERE.txt
say "dir $D (${FREE_GB} GB free); inside $C: ${DIN:-not mounted}"

pick_gpu() {
  [ -n "${G:-}" ] && return
  G=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits 2>/dev/null | awk -F', ' '$1 <= 3' | sort -t, -k2 -n | head -n 1 | cut -d, -f1)
  G=${G:-0}
}

do_build() {
  [ -d $D/robomme_benchmark/.git ] || git clone -q https://github.com/RoboMME/robomme_benchmark $D/robomme_benchmark || fail "git clone"
  git -C $D/robomme_benchmark fetch -q origin $COMMIT 2>/dev/null || git -C $D/robomme_benchmark fetch -q origin
  git -C $D/robomme_benchmark checkout -q $COMMIT || fail "checkout $COMMIT"
  say "checked out $(git -C $D/robomme_benchmark log --oneline -1 | cut -c1-70)"
  if docker image inspect $IMG > /dev/null 2>&1; then say "$IMG exists"
  else
    say "docker build $IMG (about 10-30 min)"
    (cd $D/robomme_benchmark && docker build --ulimit nofile=$NOFILE -t $IMG . > $D/BUILD.log 2>&1) || { tail -n 25 $D/BUILD.log; fail "docker build (log $D/BUILD.log)"; }
    say "built: $(docker image inspect $IMG --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}')"
  fi
}

do_smoke() {
  pick_gpu
  say "smoke: PickXtimes test episode 0, GPU $G ($(nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader -i $G 2>/dev/null))"
  docker run --rm --ulimit nofile=$NOFILE --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -v $D/runs:/app/runs $IMG \
    bash -c 'uv run --no-sync python -c "import torch, sapien, mani_skill; print(\"versions torch\", torch.__version__, \"sapien\", sapien.__version__, \"mani_skill\", mani_skill.__version__)" && uv run --no-sync scripts/run_example.py --dataset test --task-id PickXtimes --episode-idx 0 --action-space-type joint_angle' \
    > $D/SMOKE.log 2>&1 || { tail -n 30 $D/SMOKE.log; fail "smoke (log $D/SMOKE.log): the renderer may not start on this GPU"; }
  grep -E "^versions|Task goal|Outcome|Running task" $D/SMOKE.log
  say "smoke passed on GPU $G"
}

do_data() {
  say "listing the dataset's files"
  docker run --rm $IMG uv run --no-sync python -c "from huggingface_hub import list_repo_files; print('\n'.join(list_repo_files('Yinpei/robomme_data_h5', repo_type='dataset')))" \
    > $D/REPO_FILES.txt 2> $D/REPO_FILES.err || { tail -n 5 $D/REPO_FILES.err; fail "cannot list Yinpei/robomme_data_h5"; }
  files=""; missing=""
  for t in $TASKS; do
    f=$(grep -E "(^|/)record_dataset_$t\.h5\.tar\.xz$" $D/REPO_FILES.txt | head -n 1)
    if [ -n "$f" ]; then files="$files $f"; else missing="$missing $t"; fi
  done
  [ -z "$missing" ] || { cat $D/REPO_FILES.txt; fail "no archive for:$missing (file list above)"; }
  say "downloading 16 archives (free now ${FREE_GB} GB)"
  for k in 1 2 3 4 5; do
    docker run --rm -v $D/data:/data $IMG uv run --no-sync hf download Yinpei/robomme_data_h5 $files --repo-type dataset \
      --local-dir /data > $D/DOWNLOAD.log 2>&1 && break
    tail -n 3 $D/DOWNLOAD.log; say "download try $k failed"; [ $k = 5 ] && fail "download (log $D/DOWNLOAD.log)"; sleep 120
  done
  for t in $TASKS; do
    a=$(find $D/data -name "record_dataset_$t.h5.tar.xz" | head -n 1)
    [ -n "$a" ] || fail "missing the archive of $t after the download"
    if [ ! -e $D/data/record_dataset_$t.h5 ]; then
      h=$(find $D/data -name "record_dataset_$t.h5" | head -n 1)
      if [ -z "$h" ]; then
        tar -xJf $a -C $D/data 2> /dev/null || docker run --rm -v $D/data:/data $IMG tar -xJf "/data/${a#$D/data/}" -C /data || fail "unpack $a"
        h=$(find $D/data -name "record_dataset_$t.h5" | head -n 1)
      fi
      [ -n "$h" ] || fail "no record_dataset_$t.h5 after unpacking $a"
      [ "$h" = $D/data/record_dataset_$t.h5 ] || ln -sf "${h#$D/data/}" $D/data/record_dataset_$t.h5   # relative: containers mount $D/data elsewhere
    fi
    say "$t: archive $(du -h $a | cut -f1), h5 $(du -hL $D/data/record_dataset_$t.h5 | cut -f1)"
  done
  say "data done: $(du -shL $D/data | cut -f1) in $D/data; $(df -Pk $D | tail -n 1 | awk '{printf "%d", $4/1e6}') GB free"
}

do_inventory() {
  docker exec $C cat $R/scripts/robomme/robomme_inventory16.py > $D/tools/robomme_inventory16.py || fail "copy robomme_inventory16.py out of $C"
  say "inventory: 16 tasks, one process each (CPU)"
  docker run --rm -v $D/data:/data:ro -v $D/tools:/tools:ro -v $D:/out $IMG uv run --no-sync python /tools/robomme_inventory16.py \
    --data /data --out /out > $D/INVENTORY16.log 2>&1 || { tail -n 25 $D/INVENTORY16.log; fail "inventory (log $D/INVENTORY16.log)"; }
  grep "^\[inv16\]" $D/INVENTORY16.log
}

step() {  # name, function: run unless its marker exists
  if [ -f $D/.done_$1 ]; then say "$1: done before ($(cat $D/.done_$1))"; return; fi
  say "===== $1"; $2; date '+%F %T' > $D/.done_$1
}

case "${1:-}" in
all)
  say "start on $(hostname); code $(docker exec $C git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-60)"
  [ "$FREE_GB" -ge 300 ] || [ -f $D/.done_data ] || fail "only $FREE_GB GB free in $D (need >= 300); set D=<a bigger directory> and rerun"
  step build do_build
  # the smoke only decides whether this machine can evaluate; the data and the inventory are needed either way
  if [ -f $D/.done_smoke ]; then say "smoke: done before ($(cat $D/.done_smoke))"
  else say "===== smoke"; if ( do_smoke ); then date '+%F %T' > $D/.done_smoke; SMOKE=passed; else SMOKE=FAILED; say "smoke FAILED: continuing with the data"; fi; fi
  step data do_data; step inventory do_inventory
  say "DONE (data $D/data; inventory $D/INVENTORY16.json; smoke ${SMOKE:-passed before}, log $D/SMOKE.log)"
  ;;
build) do_build;;
smoke) do_smoke;;
data) do_data;;
inventory) do_inventory;;
status)
  for s in build smoke data inventory; do echo "$s: $(cat $D/.done_$s 2>/dev/null || echo not done)"; done
  docker image inspect $IMG --format '{{.Id}} {{.Size}}' 2>/dev/null || echo "no image $IMG"
  cat $D/WHERE.txt; df -h $D | tail -n 1
  ;;
*) echo "usage: all | build | smoke | data | inventory | status (env D, G)"; exit 2;;
esac
