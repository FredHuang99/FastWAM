#!/usr/bin/env bash
# mwam5090, 12-21 17:2x (Opus; Fable v35 section 1.2 block 1 / user 16:57 item B1, approved; user 17:05 "按照让我们整体
#流程最快的方式来决定": generation now on the 5090, which RoboMME does not use). Registered reading: the obs_cf1600 line
# of scripts/fullft/h200_queue.txt (committed before any scene of this card exists).
# Find-same, counterfactual groups as cards 25 / 30 (one table layout x 5 targets, recorded by the benchmark's scripted
# expert through `online gen --gen-target K`): 311 groups in all = 1,555 scenes + the 45 official demos = 1,600, the
# size of obs_s1600. Card 25's 31 training groups (seeds 20,000,100+) and card 30's 151 (30,000,000+) are reused when
# their raw episodes are intact on this machine (all 5 targets saved); the rest is generated here, in two parts that run
# on the two GPUs at once (part A from seed 40,000,000, part B from 41,000,000; each takes half of what is missing).
# 2 probe groups (never trained): card 30's cf10probe2 when its raw episodes are intact, else 2 more groups in part B.
# Seeds >= 40,000,000 are disjoint from the evaluation banks (official rule st_seed = 100000 x (1 + seed): seed 0 ->
# 100,000+, seed 42 -> 4,300,000+), the official demos', card 8 / obs_s800 / obs_s1600's (10,000,000+), card 25's and
# card 30's; fs_cf1555_build_5090.sh checks this on the final lists.
#   q5090.txt: fs1555-gen-a | gpu | - | export GPU=$(bash scripts/fullft/cuda_ordinal.sh $GPU); bash scripts/fullft/fs_cf_gen_5090.sh A
# Resumable (batches already generated for all 5 targets are skipped). Rests 5 min between batches (user 12-03 19:32).
# 12-21 22:5x (user 22:42: one card at a time, alternating, rest now and then): each `online gen` call (one target,
# 60 seeds) runs on the next card in turn (duty_5090.sh), both cards rest DUTY_GAP (60 s) between calls and REST (5 min)
# between batches. DUTY=0 -> the old way (all calls on the card q5090 gave, $GPU).
# Own log: outputs/fullft/FS1555_GEN_<part>_<time>.txt ; generator logs outputs/fullft/gen_cf1555/<part>/t<K>.log
set -u
PART=${1:?part A or B}
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
G=$F/gen_cf1555
B=$G/$PART
LOG=$F/FS1555_GEN_${PART}_$(date +%Y%m%d_%H%M).txt
mkdir -p $B
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[fs1555-$PART] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib
PY=/opt/mwam/bin/python
. $R/scripts/fullft/duty_5090.sh
T=observe_and_pickup
GPU=${GPU:-0}
TOTAL=311; BATCH=60; REST=300
# 12-21 20:5x: parts A2 / B2 (seeds 42,000,000+ / 43,000,000+, fresh folders) replace A / B, which died at once when
# GPU0 fell off the bus (both cards at full load, against the user's 12-03 one-card rule); they run one after the
# other on one card now (q5090.sh ONE_CARD).
case $PART in A) START=40000000;; B) START=41000000;; A2) START=42000000;; B2) START=43000000;; *) echo "part A, B, A2 or B2"; exit 2;; esac
say() { echo "[fs1555-$PART] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU"
# complete groups under a base (card 25's rule: all 5 targets saved, and the planned table holds 5 candidates)
groups() {
  $PY - "$1" <<'PYEOF'
import json, sys
from pathlib import Path
b = Path(sys.argv[1]); ok = None; five = set()
for k in range(5):
    d = b / f"t{k}" / "demo_clean" / "observe_and_pickup" / "aloha_agilex"
    seeds = [int(x) for x in (d / "seed.txt").read_text().split()] if (d / "seed.txt").exists() else []
    saved = {s for i, s in enumerate(seeds) if (d / "data" / f"episode_{i:07d}.hdf5").exists()}
    ok = saved if ok is None else ok & saved
    if (d / "targets.jsonl").exists():
        for x in map(json.loads, (d / "targets.jsonl").read_text().splitlines()):
            if x["phase"] == "plan" and x["candidates"] == 5:
                five.add(x["seed"])
print(" ".join(str(s) for s in sorted((ok or set()) & five)))
PYEOF
}
# reused groups: those listed in an earlier card's GROUPS.json whose 5 episodes are all still here
intact() {      # GROUPS.json key base -> the listed seeds that are complete groups under base
  local j=$1 key=$2 base=$3
  [ -f $j ] || return 0
  local listed have
  listed=$($PY -c "import json; print(json.load(open('$j'))['$key'])" 2>/dev/null)
  have=" $(groups $base) "
  for s in $listed; do case "$have" in *" $s "*) echo $s;; esac; done
}
R25=$(intact $F/gen_cf/GROUPS.json train $F/gen_cf/cf | wc -l)
R30=$(intact $F/gen_cf800/GROUPS.json train $F/gen_cf800/cf | wc -l)
P30=$(intact $F/gen_cf800/GROUPS.json probe $F/gen_cf800/cf | wc -l)
MISS=$((TOTAL - R25 - R30)); [ $MISS -lt 0 ] && MISS=0
EXTRA_PROBE=$([ $P30 -ge 2 ] && echo 0 || echo 2)
NA=$(( (MISS + 1) / 2 )); NB=$(( MISS - NA + EXTRA_PROBE ))
NEED=$(case $PART in A*) echo $NA;; *) echo $NB;; esac)
say "reused intact groups: card 25 $R25, card 30 $R30 (probe $P30); missing $MISS + probe $EXTRA_PROBE -> part A $NA, part B $NB; this part needs $NEED"
echo "{\"part\": \"$PART\", \"need\": $NEED, \"reused_c25\": $R25, \"reused_c30\": $R30, \"probe_c30\": $P30, \"start\": $START}" > $B/PLAN.json
[ $NEED -eq 0 ] && { say "nothing to generate"; echo $NEED > $B/DONE; exit 0; }
MAXB=$(( NEED / 15 + 4 ))       # cards 25 / 30 kept about 0.42 complete groups per seed: 60 seeds give about 25
N=0
while :; do
  have=$(groups $B | wc -w)
  [ $have -ge $NEED ] && break
  if [ $N -ge $MAXB ]; then say "only $have complete groups after $MAXB batches: stop (report)"; exit 1; fi
  B0=$((START + BATCH * N))
  if [ -f $B/t4/demo_clean/$T/aloha_agilex/seed.txt ] && grep -qw $((B0 + BATCH - 1)) $B/t4/demo_clean/$T/aloha_agilex/seed.txt; then
    N=$((N + 1)); continue
  fi
  # gen_demos.py's --seeds wants every seed from START on (done ones are skipped; card 30's 11-28 20:34 fix)
  SEEDS=$(seq $START $((B0 + BATCH - 1)) | tr '\n' ' ')
  say "batch $N: seeds $B0-$((B0 + BATCH - 1)) x 5 targets (complete groups so far $have of $NEED)"
  for K in 0 1 2 3 4; do
    mkdir -p $B/t$K
    [ $K -gt 0 ] && duty_rest
    C=$(duty_turn)
    CUDA_VISIBLE_DEVICES=$C $PY -m fastwam.memory_v2.online gen --tasks $T --output $B/t$K --gen-seeds $SEEDS --gen-target $K >> $B/t$K.log 2>&1
    say "  target $K exit $? (card $(duty_card $C))"
  done
  N=$((N + 1))
  sleep $REST
done
say "FS1555 GEN $PART DONE: $(groups $B | wc -w) complete groups (needed $NEED)"
echo $NEED > $B/DONE
