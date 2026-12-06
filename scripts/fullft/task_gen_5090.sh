#!/usr/bin/env bash
# mwam5090, 12-03 (Opus; card 47, user 12-03 09:1x authorized "T 块、排序生成示范"): generated training scenes for one
# RMBench task (TASK=swap_T | blocks_ranking_try), the find-same / press_button way: the benchmark's own environment and
# scripted expert (gen_demos.py through `online gen`, collect_data.py unmodified), N expert-successful seeds from START on.
# Nothing in the environment is changed; no annotation. Seed ranges (set here, before any generated scene of these tasks):
#   swap_T 40,000,000+, blocks_ranking_try 41,000,000+ -- disjoint from the seed-42 evaluation bank (4.3M+), the seed-0
#   bank (0.1M+), the 5090 development banks (0.8M+, 1.8-2.1M), the official demos' seeds (< 1000) and every earlier
#   generated scene (find-same 10M / 20M / 30M+, press_button 31M+).
# Steps (resumable; each writes its file and is skipped when the file is there):
#   1 card 8's render gate: the official seeds 0-2 re-generated with the current code vs the official demos
#     (gen_check.py --gate background, the gate the user approved for generated scenes on 11-24)
#   2 generation: N training scenes
#   3 gen_stats.py (card 8's overall statistics, set 11-24 before any generated scene: frames per episode within +-10 %
#     of the official median; expert success rate within +-10 points; head-camera frame-0 brightness inside the official
#     [min, max]). Render gate or statistics FAIL -> stop: nothing cached or uploaded (report)
#   4 the dense cache dense_<task>_g<N>_v1 (episode ids gen_<seed>, never clashing with the official ones) -> the cache
#     relay. The events files (which writer) are made when a training line is registered (card 47: the line follows the
#     task's current best recipe), from this cache, on the CPU.
# A generated-scene result is listed apart from the 50-demo row (as find-same / press_button).
#   q5090.txt: card47-gen-swapT | gpu1 | ... | TASK=swap_T START=40000000 N=400 bash scripts/fullft/task_gen_5090.sh
# Own log: outputs/fullft/TASK_GEN_<task>_<time>.txt ; summary outputs/fullft/TASK_GEN_<task>.json
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
T=${TASK:?TASK=swap_T or blocks_ranking_try}
START=${START:?START seed}
N=${N:-400}
G=$F/gen_$T
LOG=$F/TASK_GEN_${T}_$(date +%Y%m%d_%H%M).txt
mkdir -p $G
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[tgen] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
# 12-05 (the ranking generation moved to the A40, user 18:44): the sm_120 denoiser build exists only on the 5090; elsewhere
# the simulator's own choice (online.denoiser_library) stays, as in every A40 closed loop
[ -f /opt/oidn-2.0.1-sass120/lib/libOpenImageDenoise.so.2 ] && export MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
GPU=${GPU:-1}
NAME=dense_${T}_g${N}_v1
say() { echo "[tgen] $(date '+%F %T') $T: $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU; seeds from $START, $N scenes"
# 12-06: step 4 (build_dense) also needs these two; said here so a machine that lacks them shows it before hours of generation
say "build prerequisites: $(for x in /restore-tmp/dense_joint_v1/common.py ${FW_ROOT:-/workspace/FastWAM}/outputs/s1_dense_joint_h100_v1/IDENTITY.json; do [ -e $x ] && echo "ok $x" || echo "MISSING $x"; done | tr '\n' ' ')"
gen() {     # out, extra args...
  local out=$1; shift
  # 12-06 18:5x (Opus): the generator writes only to $out.log; on the A40 the pool stops a task after 120 min without a
  # line in its own log (attempt 2 of the ranking generation, 15:40). A heartbeat line every 10 min, with the count.
  ( while sleep 600; do say "generating into $out: $(ls $out/demo_clean/$T/aloha_agilex/data/*.hdf5 2>/dev/null | wc -l) hdf5"; done ) &
  local hb=$!
  CUDA_VISIBLE_DEVICES=$GPU $PY -m fastwam.memory_v2.online gen --tasks $T --output $out "$@" >> $out.log 2>&1
  local rc=$?
  kill $hb 2>/dev/null; wait $hb 2>/dev/null
  return $rc
}
OFF=""
for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex; do
  [ -f $d/seed.txt ] && [ -d $d/data ] && { OFF=$d; break; }
done
[ -n "$OFF" ] || { say "no official seed.txt / data: stop (report)"; exit 1; }
summary() {   # key, json value
  $PY - "$F/TASK_GEN_$T.json" "$1" "$2" <<'PYEOF'
import json, sys
from pathlib import Path
p = Path(sys.argv[1]); d = json.loads(p.read_text()) if p.exists() else {}
d[sys.argv[2]] = json.loads(sys.argv[3]); p.write_text(json.dumps(d, indent=1) + "\n")
PYEOF
}
summary seeds "{\"start\": $START, \"n\": $N}"
# ---- 1 render gate (official seeds 0-2 with the current code)
RS=$(cat $OFF/seed.txt | tr -s ' \n' ' ' | xargs -n1 | head -n 3 | tr '\n' ' ')
# 12-06 02:4x (Opus): the A40 has no official dense cache, and gen_check.py reads that cache's IDENTITY.json (its
# reader config). Fetch only that file from the cache relay, checked against the relay manifest's sha256 (A40
# attempt 1 of the ranking generation, 12-06 02:12, stopped at "missing file").
IDN=$P/dense_${T}_v1/IDENTITY.json
if [ ! -f $IDN ]; then
  IDN=$G/official_IDENTITY.json
  [ -s $IDN ] || $HFPY - "dense_${T}_v1" "$IDN" <<'PYEOF'
import hashlib, json, shutil, sys, tempfile
from pathlib import Path
from huggingface_hub import hf_hub_download
name, out = sys.argv[1], Path(sys.argv[2])
tmp = tempfile.mkdtemp()
kw = dict(repo_id="hhyfred/memwam-caches", repo_type="model", local_dir=tmp)
ident = Path(hf_hub_download(filename=f"{name}/IDENTITY.json", **kw))
man = json.loads(Path(hf_hub_download(filename=f"{name}/RELAY_MANIFEST.json", **kw)).read_text())
want = man["files"]["IDENTITY.json"]["sha256"]
got = hashlib.sha256(ident.read_bytes()).hexdigest()
if got != want:
  raise SystemExit(f"[tgen] {name}/IDENTITY.json sha256 {got[:12]} != manifest {want[:12]}")
out.parent.mkdir(parents=True, exist_ok=True); shutil.copy(ident, out)
print(f"[tgen] {name}/IDENTITY.json fetched from the cache relay, sha256 {got[:12]} as in its manifest -> {out}")
PYEOF
  [ -s $IDN ] || { say "no official IDENTITY.json (local or relay): stop (report)"; exit 1; }
fi
if [ ! -s $G/GEN_CHECK_RENDER.json ]; then
  if [ ! -f $G/render/demo_clean/$T/aloha_agilex/data/episode_0000002.hdf5 ]; then
    mkdir -p $G/render; gen $G/render --gen-seeds $RS; say "render seeds $RS: gen exit $?"
  fi
  $PY scripts/fullft/gen_check.py --task $T --gen $G/render/demo_clean/$T/aloha_agilex/data --official $OFF/data --n 3 \
    --gate background --identity $IDN --out $G/GEN_CHECK_RENDER.json; say "card 8's render gate (background): exit $?"
fi
cp -p $G/GEN_CHECK_RENDER.json $F/TASK_GEN_${T}_RENDER.json 2>/dev/null
$PY -c "import json,sys; sys.exit(0 if json.load(open('$G/GEN_CHECK_RENDER.json')).get('pass') is True else 1)" \
  || { say "RENDER GATE FAIL: nothing generated, cached or uploaded (report)"; summary render '"FAIL"'; exit 1; }
summary render '"PASS"'
# ---- 2 generation
TR=$G/train/demo_clean/$T/aloha_agilex
# 12-03 19:34 (user 19:32: "运行一段时间，休息休息，散散热"): in chunks of CHUNK scenes (50), the GPU idle for
# CHUNK_REST_MIN minutes (15) between chunks (the generator exits between chunks; gen_demos.py resumes from seed.txt and
# the hdf5 already written, so the scenes and seeds are the same as one long run).
nh() { ls $TR/data/*.hdf5 2>/dev/null | wc -l; }
mkdir -p $G/train
while [ "$(nh)" -lt $N ]; do
  want=$(( $(nh) + ${CHUNK:-50} )); [ $want -gt $N ] && want=$N
  say "training scenes: up to $want of $N from seed $START"
  gen $G/train --start-seed $START --episodes $want; rc=$?
  say "training gen exit $rc; $(nh) hdf5"
  [ $rc = 0 ] || { say "generation failed (exit $rc): stop (report)"; exit 1; }
  [ "$(nh)" -lt $N ] && { say "rest ${CHUNK_REST_MIN:-15} min"; sleep $(( ${CHUNK_REST_MIN:-15} * 60 )); }
done
[ -s $TR/GEN.json ] || { say "no GEN.json (generation did not finish): stop (report)"; exit 1; }
# ---- 3 card 8's overall statistics
$PY scripts/fullft/gen_stats.py --task $T --gen $TR --official $OFF --identity $IDN 2>&1 | grep -v "Warning\|warn("
cp -p $TR/GEN_STATS.json $F/TASK_GEN_${T}_STATS.json 2>/dev/null
$PY -c "import json,sys; sys.exit(0 if json.load(open('$TR/GEN_STATS.json')).get('pass') is True else 1)" \
  || { say "GEN STATS FAIL: nothing cached or uploaded (report)"; summary stats '"FAIL"'; exit 1; }
summary stats '"PASS"'
# ---- 4 the dense cache -> the cache relay
L=$G/links; rm -rf $L; mkdir -p $L/data $L/instruction
i=0
for s in $(cat $TR/seed.txt); do
  f=$(printf "%s/data/episode_%07d.hdf5" $TR $i); [ -f $f ] && ln -s $f $L/data/gen_${s}.hdf5
  j=$(printf "%s/instruction/episode_%d.json" $TR $i); [ -f $j ] && cp $j $L/instruction/gen_${s}.json
  i=$((i + 1))
done
say "$NAME: $(ls $L/data | wc -l) episodes -> build_dense (val 0)"
if [ ! -f $P/$NAME/CACHE.json ]; then
  CUDA_VISIBLE_DEVICES=$GPU $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $L/data --out $P/$NAME --val 0 \
    > $G/build_$NAME.log 2>&1; say "build exit $? ($(tail -n 1 $G/build_$NAME.log | cut -c1-160))"
fi
[ -f $P/$NAME/CACHE.json ] || { say "$NAME: no CACHE.json: stop (report)"; exit 1; }
if ! $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME; then
  $HFPY scripts/fullft/cache_relay.py put $P/$NAME 2>&1 | tail -n 2
fi
$HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME || { say "$NAME: UPLOAD FAILED"; summary cache '"UPLOAD FAILED"'; exit 1; }
summary cache "\"$NAME on the cache relay ($(du -sh $P/$NAME | cut -f1))\""
say "done: $NAME on the cache relay"
