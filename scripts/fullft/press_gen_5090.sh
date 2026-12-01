#!/usr/bin/env bash
# mwam5090, 12-01 (Opus; plan v23 card 40, tonight-doc 6.4; user 16:08 approved item A). Generated press_button scenes:
# the benchmark's own press_button environment and scripted expert (gen_demos.py through `online gen`, collect_data.py
# unmodified), seeds from 31,000,000 on; a seed is kept only while its count pair (card_id_1, card_id_2 read from the
# environment after setup) has fewer than 8 expert-successful seeds -> 45 pairs x 8 = 360 training scenes; probe scenes
# from 31,900,000 on: one per N1 in 1-8 (never trained on). Nothing in the environment is changed; no annotation.
# Seed ranges are disjoint from the seed-42 evaluation bank (4.3M+), the seed-0 bank (0.1M+), the 5090 development banks
# (0.8M+, 1.8-2.1M), the official demos' seeds (< 1000) and every generated find-same scene (10M+, 20M+, 30M+).
# Steps (resumable; each writes its file and is skipped when the file is there):
#   0 check 28: K = the distinct count pairs among the 45 training demos of dense_press_button_v1 (TOLD_TEXT.json counts,
#     RECORDS.json split) -> CHECK28.json (K goes into card 40's registration)
#   1 card 8's render gate: the official seeds 0-2 re-generated with the current code vs the official demos
#   2 generation: training set (quota 8, at most 6000 seeds) and probe set
#   3 press_gen_check.py (pairs, presses by press_fast's writer = the cards, frames per N1+N2, expert success, head
#     brightness, render gate). FAIL -> stop: nothing cached or uploaded (report)
#   4 caches dense_press_button_g360_v1 (training) and dense_press_button_g8probe_v1 (probe) -> the cache relay; the
#     events file events_press_button_fast_g360.json -> the relay (diag/press_button_fast_g360)
#   q5090.txt: press-gen | gpu1 | bash scripts/fullft/power_ok.sh 1 | export GPU=$(bash scripts/fullft/cuda_ordinal.sh $GPU); bash scripts/fullft/press_gen_5090.sh
# Own log: outputs/fullft/PRESS_GEN_5090_<time>.txt ; generator logs outputs/fullft/gen_press/*.log
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
G=$F/gen_press
LOG=$F/PRESS_GEN_5090_$(date +%Y%m%d_%H%M).txt
mkdir -p $G
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[pgen] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
T=press_button
GPU=${GPU:-1}
TRAIN_NAME=dense_press_button_g360_v1; PROBE_NAME=dense_press_button_g8probe_v1
EV=$F/events/events_press_button_fast_g360.json
say() { echo "[pgen] $(date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU"
gen() {     # out, extra args...
  local out=$1; shift
  CUDA_VISIBLE_DEVICES=$GPU $PY -m fastwam.memory_v2.online gen --tasks $T --output $out "$@" >> $out.log 2>&1
}
OFF=""
for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex; do
  [ -f $d/seed.txt ] && [ -d $d/data ] && { OFF=$d; break; }
done
[ -n "$OFF" ] || { say "no official press_button seed.txt: stop (report)"; exit 1; }
# press_fast's writer (rule) from the relay if it is not here
if [ ! -s $F/PRESS_FAST_RULE.json ]; then
  mkdir -p $F/press_fast_in
  $HFPY scripts/memory_v2/migrate/relay.py get --prefix diag/press_fast --out $F/press_fast_in > /dev/null 2>&1
  [ -s $F/press_fast_in/PRESS_FAST_RULE.json ] && cp $F/press_fast_in/PRESS_FAST_RULE.json $F/PRESS_FAST_RULE.json
fi
[ -s $F/PRESS_FAST_RULE.json ] || { say "no PRESS_FAST_RULE.json (here or diag/press_fast): stop (report)"; exit 1; }
say "press_fast's writer: $(cat $F/PRESS_FAST_RULE.json)"
# ---- 0 check 28
if [ ! -s $G/CHECK28.json ]; then
  $PY - $P/dense_press_button_v1/RECORDS.json $F/press_told/TOLD_TEXT.json $G/CHECK28.json <<'PYEOF'
import json, sys
recs = json.load(open(sys.argv[1])); told = json.load(open(sys.argv[2]))
counts = told["counts"]
train = [r["episode_id"] for r in recs if r.get("split", "train") == "train"]
allp = sorted({tuple(counts[e][:2]) for e in counts})
trp = sorted({tuple(counts[e][:2]) for e in train if e in counts})
out = {"readable_after_reset": "envs/press_button.py load_actors: card_id_1 = randint(1, 10), card_id_2 = randint(1, 11 - card_id_1) (code, 7d1cdfc)",
       "drawable_pairs": 45, "demos": len(counts), "train_demos": len(train),
       "train_demos_with_counts": sum(e in counts for e in train), "K_train_pairs": len(trp), "pairs_all_demos": len(allp),
       "train_pairs": [list(p) for p in trp]}
json.dump(out, open(sys.argv[3], "w"), indent=1)
print("[pgen] check 28:", json.dumps({k: v for k, v in out.items() if k != "train_pairs"}))
PYEOF
  [ -s $G/CHECK28.json ] || { say "check 28 failed (RECORDS.json / TOLD_TEXT.json?): stop (report)"; exit 1; }
fi
cp -p $G/CHECK28.json $F/PRESS_CHECK28.json      # the results snapshot copies outputs/fullft/*.json
# ---- 1 render gate (official seeds 0-2 with the current code)
RS=$(cat $OFF/seed.txt | tr -s ' \n' ' ' | xargs -n1 | head -n 3 | tr '\n' ' ')
if [ ! -s $G/GEN_CHECK_RENDER.json ]; then
  if [ ! -f $G/render/demo_clean/$T/aloha_agilex/data/episode_0000002.hdf5 ]; then
    mkdir -p $G/render; gen $G/render --gen-seeds $RS; say "render seeds $RS: gen exit $?"
  fi
  $PY scripts/fullft/gen_check.py --task $T --gen $G/render/demo_clean/$T/aloha_agilex/data --official $OFF/data --n 3 \
    --gate background --out $G/GEN_CHECK_RENDER.json; say "card 8's render gate (background): exit $?"
fi
# ---- 2 generation
TR=$G/train/demo_clean/$T/aloha_agilex; PR=$G/probe/demo_clean/$T/aloha_agilex
if [ ! -s $TR/GEN.json ]; then
  mkdir -p $G/train; say "training scenes: quota 8 per pair from seed 31000000 (at most 6000 seeds)"
  gen $G/train --start-seed 31000000 --episodes 360 --gen-press-quota 8 --gen-max-tries 6000; say "training gen exit $?"
fi
if [ ! -s $PR/GEN.json ]; then
  mkdir -p $G/probe; say "probe scenes: one per N1 in 1-8 from seed 31900000"
  gen $G/probe --start-seed 31900000 --episodes 8 --gen-press-probe --gen-max-tries 1000; say "probe gen exit $?"
fi
# ---- 3 checks (top-level pass only). PRESS_CHECK_BUTTON=count (default, the 16:31 run) | cards (see press_gen_check.py
# check 2 note). PRESS_GEN_DRY=1: the check only, into PRESS_GEN_CHECK_<mode>_DRY.json (no images check, no events file
# kept, nothing cached or uploaded), then stop
CHK=${PRESS_CHECK_BUTTON:-count}
if [ "${PRESS_GEN_DRY:-0}" = 1 ]; then
  mkdir -p $G/dry
  $PY scripts/fullft/press_gen_check.py --train $TR --probe $PR --official $OFF --rule $F/PRESS_FAST_RULE.json \
    --render $G/GEN_CHECK_RENDER.json --events-out $G/dry/events_dry.json --out $G/dry/PRESS_GEN_CHECK_${CHK}_DRY.json \
    --check-button $CHK --no-images
  cp -p $G/dry/PRESS_GEN_CHECK_${CHK}_DRY.json $F/PRESS_GEN_CHECK_$(echo $CHK | tr a-z A-Z)_DRY.json
  say "dry check ($CHK) written; nothing cached or uploaded"
  exit 0
fi
$PY scripts/fullft/press_gen_check.py --train $TR --probe $PR --official $OFF --rule $F/PRESS_FAST_RULE.json \
  --render $G/GEN_CHECK_RENDER.json --events-out $EV --out $G/PRESS_GEN_CHECK.json --check-button $CHK
cp -p $G/PRESS_GEN_CHECK.json $F/PRESS_GEN_CHECK.json 2>/dev/null; cp -p $G/GEN_CHECK_RENDER.json $F/PRESS_GEN_CHECK_RENDER.json 2>/dev/null
$PY -c "import json,sys; sys.exit(0 if json.load(open('$G/PRESS_GEN_CHECK.json'))['pass'] is True else 1)" \
  || { say "PRESS GEN CHECK FAIL: nothing cached or uploaded (report)"; exit 1; }
say "PRESS GEN CHECK PASS"
# ---- 4 caches and the events file
link() {    # name, base dir, prefix
  local name=$1 d=$2 pre=$3 L=$G/links_$1 i s f j
  rm -rf $L; mkdir -p $L/data $L/instruction
  i=0
  for s in $(cat $d/seed.txt); do
    f=$(printf "%s/data/episode_%07d.hdf5" $d $i); [ -f $f ] && ln -s $f $L/data/${pre}_${s}.hdf5
    j=$(printf "%s/instruction/episode_%d.json" $d $i); [ -f $j ] && cp $j $L/instruction/${pre}_${s}.json
    i=$((i + 1))
  done
  say "$name: $(ls $L/data | wc -l) episodes -> build_dense (val 0)"
  CUDA_VISIBLE_DEVICES=$GPU $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $L/data --out $P/$name --val 0 \
    > $G/build_$name.log 2>&1; say "build exit $? ($(tail -n 1 $G/build_$name.log | cut -c1-160))"
  [ -f $P/$name/CACHE.json ] || { say "$name: no CACHE.json"; return 1; }
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $name && { say "$name on the cache relay"; return 0; }
  $HFPY scripts/fullft/cache_relay.py put $P/$name 2>&1 | tail -n 2
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $name && say "$name on the cache relay" || { say "$name: UPLOAD FAILED"; return 1; }
}
link $TRAIN_NAME $TR gen_pb || exit 1
link $PROBE_NAME $PR gen_pbp || exit 1
$HFPY scripts/memory_v2/migrate/relay.py put $EV --prefix diag/press_button_fast_g360 2>&1 | tail -n 1
$HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/press_button_fast_g360 2>/dev/null | grep -q "^events_press_button_fast_g360.json " \
  && say "events file on the relay (diag/press_button_fast_g360, sha256 $(sha256sum $EV | cut -c1-16))" || { say "events file: UPLOAD FAILED"; exit 1; }
say "done: K $(python3 -c "import json;print(json.load(open('$G/CHECK28.json'))['K_train_pairs'])") ; caches $TRAIN_NAME, $PROBE_NAME"
