#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-19 (Opus): one RoboMME-image job on ONE GPU that has been idle for 3 minutes (shared
# machine; the user's rule 12-19 01:50), our code mounted read-only at /mwam, results in ~/mwam/results. Jobs:
#   smoke16  acceptance item 1 (FableAnswer 2.6): the 16 tasks x 3 training episodes reset, render and step
#   a2       A2 (H21_H22 table A; FableAnswer 7.5): the evaluation's reset demonstration against the official rows
#            (scripts/robomme/a2_ref.json), the nine demonstration tasks x 10 training episodes
#   bash ~/mwam/FastWAM-memory2/scripts/robomme/robomme_8x_run.sh smoke16      (log: ~/mwam/results/smoke16.log)
set -u
JOB=${1:?smoke16 | a2 | a2x}
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
IMG=robomme:582ab30
OUT=$D/results
mkdir -p $OUT
say() { echo "[8x-run] $(date '+%F %T') $*"; }
idle_gpu() {
  local ok="" cand i
  for i in $(seq 1 18); do
    cand=$(nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F', ' '$2 + 0 < 1000 && $3 + 0 == 0 {print $1}' | sort)
    if [ $i = 1 ]; then ok="$cand"; else ok=$(comm -12 <(echo "$ok") <(echo "$cand")); fi
    [ -z "$ok" ] && return 1
    sleep 10
  done
  echo "$ok" | tail -n 1
}
git -C $R pull -q --ff-only origin memory2 || say "pull failed (kept the checkout)"
docker image inspect $IMG > /dev/null 2>&1 || { say "no image $IMG (run robomme_setup_8x5090.sh first)"; exit 1; }
case $JOB in
  smoke16) ARGS="--smoke16 --out /out/smoke16.json";;
  a2)      [ -s $R/scripts/robomme/a2_ref.json ] || { say "no scripts/robomme/a2_ref.json yet"; exit 1; }
           ARGS="--ref /mwam/scripts/robomme/a2_ref.json --out /out/A2.json";;
  a2x)     # 12-19 05:1x: the same A2 against the unrounded reference (a2ref --exact, H100 05:05; the first one rounded
           # the rows to 0.1 mm); A2.json of the first run is kept
           [ -s $R/scripts/robomme/a2_ref_exact.json ] || { say "no scripts/robomme/a2_ref_exact.json yet"; exit 1; }
           ARGS="--ref /mwam/scripts/robomme/a2_ref_exact.json --out /out/A2_EXACT.json";;
  *) say "unknown job $JOB"; exit 1;;
esac
G=""
for t in 1 2 3 4 5 6; do G=$(idle_gpu) && break; say "no GPU idle for 3 minutes yet; waiting"; done
[ -n "$G" ] || { say "no idle GPU after 6 tries"; exit 1; }
say "$JOB on GPU $G; code $(git -C $R log --oneline -1 | cut -c1-60)"
docker run --rm --ulimit nofile=65536:65536 --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video \
  -v $R:/mwam:ro -v $OUT:/out $IMG uv run --no-sync python /mwam/scripts/robomme/robomme_a2.py $ARGS > $OUT/$JOB.log 2>&1
rc=$?
grep -E "^\[(a2|smoke16)\]" $OUT/$JOB.log | tail -n 60
say "$JOB exit $rc (log $OUT/$JOB.log)"
