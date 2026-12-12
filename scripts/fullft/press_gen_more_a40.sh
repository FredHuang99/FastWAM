#!/usr/bin/env bash
# A40, 12-12 (Opus; plan v25 card 53 = claude/MemWAM_Plan_v25_20261212.md section 4, user approved 14:38). About 1260 more
# generated press_button scenes, so the generated set grows from 360 (card 40, dense_press_button_g360_v1, seeds 31M+)
# to about 1620 (= 45 count pairs x 36). The way of press_gen_5090.sh (card 40), unchanged: the benchmark's own
# press_button environment and scripted expert (gen_demos.py through `online gen`, collect_data.py unmodified), a seed
# kept only while its count pair has fewer than QUOTA expert-successful seeds; nothing in the environment is changed; no
# annotation. Seed ranges (set here, before any scene of this batch): worker K (0-3) from 42,000,000 + K x 200,000,
# quota 7 per pair (4 x 7 = 28 per pair, 1260 scenes); probe scenes from 42,900,000 (one per N1 in 1-8, never trained
# on). Disjoint from the seed-42 evaluation bank (4.3M+), the seed-0 bank (0.1M+), the development banks (0.8M+,
# 1.8-2.1M), the official demos' seeds (< 1000) and every earlier generated scene (find-same 10M / 20M / 30M+, press
# 31M+, swap_T 40M+, ranking 41M+).
# Parts (each resumable; a part's outputs are skipped when present; a heartbeat line every 10 min for the pool's
# 120-minute no-output rule):
#   official   the official press_button demos (RMBench at the pinned revision, scripts/memory_v2/press/fetch.py) where
#              the checks read them, unless already here (CPU)
#   render     card 8's render gate on the official seeds 0-2 re-generated with the current code (GPU)
#   worker K   generation of worker K's 315 scenes (GPU)
#   probe      the 8 probe scenes (GPU)
#   finish     merge the four workers -> press_gen_check.py (card 40's checks, --check-button cards as approved by the
#              user 12-01 22:44, quota 28) -> FAIL: stop, nothing cached or uploaded (report); PASS: the events file
#              events_press_button_fast_g1260.json (press_fast's writer) and the dense cache dense_press_button_g1260_v1
#              (GPU, val 0) -> this machine's readiness part (ledger_ready over the generated cache with its events
#              file, 32 entries) -> the cache relay and diag/press_button_fast_g1260 (PRESS_G1260_PRECHECK.json last)
#   bash scripts/fullft/press_gen_more_a40.sh official | render | worker <K> | probe | finish     (GPU=<index> for GPU parts)
# Own log: outputs/fullft/PRESS_GEN_MORE_<part>_<time>.txt
set -u
PART=${1:?official | render | worker K | probe | finish}
K=${2:-}
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
G=$F/gen_press_more
T=press_button
QUOTA=7; WORKERS=4; BASE=42000000; STEP=200000; PROBE_START=42900000
NAME=dense_press_button_g1260_v1
EV=$F/events/events_press_button_fast_g1260.json
mkdir -p $G $F/events
LOG=$F/PRESS_GEN_MORE_${PART}${K}_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[pgen+] $(date "+%F %T") $PART$K finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
[ -f /opt/oidn-2.0.1-sass120/lib/libOpenImageDenoise.so.2 ] && export MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
GPU=${GPU:-0}
say() { echo "[pgen+] $(date '+%F %T') $PART$K: $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU"
( while sleep 900; do say "alive"; done ) & HB0=$!     # the pool's 120-minute no-output rule, whatever step is running
trap 'rc=$?; pkill -P $HB0 2>/dev/null; kill $HB0 2>/dev/null; echo "[pgen+] $(date "+%F %T") $PART$K finished, exit code $rc; log $LOG"' EXIT
gen() {     # out, extra args...
  local out=$1; shift
  ( while sleep 600; do say "generating into $out: $(ls $out/demo_clean/$T/aloha_agilex/data/*.hdf5 2>/dev/null | wc -l) hdf5"; done ) &
  local hb=$!
  CUDA_VISIBLE_DEVICES=$GPU $PY -m fastwam.memory_v2.online gen --tasks $T --output $out "$@" >> $out.log 2>&1
  local rc=$?
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null; wait $hb 2>/dev/null
  return $rc
}
official_dir() {
  for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex; do
    [ -f $d/seed.txt ] && [ -d $d/data ] && { echo $d; return 0; }
  done
  return 1
}
rule() {
  if [ ! -s $F/PRESS_FAST_RULE.json ]; then
    mkdir -p $F/relay_in/press_fast
    $HFPY scripts/memory_v2/migrate/relay.py get --prefix diag/press_fast --out $F/relay_in/press_fast > /dev/null 2>&1
    [ -s $F/relay_in/press_fast/PRESS_FAST_RULE.json ] && cp $F/relay_in/press_fast/PRESS_FAST_RULE.json $F/PRESS_FAST_RULE.json
  fi
  [ -s $F/PRESS_FAST_RULE.json ]
}
identity() {    # the official cache's IDENTITY.json (its reader config): local, else from the cache relay (manifest sha256)
  IDN=$P/dense_press_button_v1/IDENTITY.json
  [ -f $IDN ] && return 0
  IDN=$G/official_IDENTITY.json
  [ -s $IDN ] || $HFPY - "dense_press_button_v1" "$IDN" <<'PYEOF'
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
  raise SystemExit(f"[pgen+] {name}/IDENTITY.json sha256 {got[:12]} != manifest {want[:12]}")
out.parent.mkdir(parents=True, exist_ok=True); shutil.copy(ident, out)
print(f"[pgen+] {name}/IDENTITY.json fetched from the cache relay, sha256 {got[:12]} as in its manifest -> {out}")
PYEOF
  [ -s $IDN ]
}
case $PART in
official)
  OFF=$(official_dir) && identity && { say "official demos already here: $OFF ($(ls $OFF/data | wc -l) hdf5); reader config $IDN"; exit 0; }
  ( while sleep 600; do say "downloading the official press_button demos"; done ) & hb=$!
  $PY scripts/memory_v2/press/fetch.py --task $T 2>&1 | tail -n 20
  pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
  OFF=$(official_dir) || { say "no official press_button demos after fetch.py: stop (report)"; exit 1; }
  say "official demos: $OFF ($(ls $OFF/data | wc -l) hdf5, $(wc -w < $OFF/seed.txt) seeds)"
  identity || { say "no official IDENTITY.json (local or relay): stop (report)"; exit 1; }
  say "official reader config: $IDN"
  ;;
render)
  OFF=$(official_dir) || { say "no official demos (part 'official' first): stop"; exit 1; }
  identity || { say "no official IDENTITY.json: stop"; exit 1; }
  if [ ! -s $G/GEN_CHECK_RENDER.json ]; then
    RS=$(cat $OFF/seed.txt | tr -s ' \n' ' ' | xargs -n1 | head -n 3 | tr '\n' ' ')
    if [ ! -f $G/render/demo_clean/$T/aloha_agilex/data/episode_0000002.hdf5 ]; then
      mkdir -p $G/render; gen $G/render --gen-seeds $RS; say "render seeds $RS: gen exit $?"
    fi
    $PY scripts/fullft/gen_check.py --task $T --gen $G/render/demo_clean/$T/aloha_agilex/data --official $OFF/data --n 3 \
      --gate background --identity $IDN --out $G/GEN_CHECK_RENDER.json; say "card 8's render gate (background): exit $?"
  fi
  cp -p $G/GEN_CHECK_RENDER.json $F/PRESS_GEN_MORE_RENDER.json 2>/dev/null
  $PY -c "import json,sys; sys.exit(0 if json.load(open('$G/GEN_CHECK_RENDER.json')).get('pass') is True else 1)" \
    || { say "RENDER GATE FAIL (report)"; exit 1; }
  say "render gate PASS"
  ;;
worker)
  case "$K" in [0-3]) ;; *) say "worker index 0-3"; exit 2;; esac
  S=$((BASE + K * STEP)); W=$G/w$K; TR=$W/demo_clean/$T/aloha_agilex
  if [ -s $TR/GEN.json ]; then say "already generated: $(ls $TR/data | wc -l) hdf5"; exit 0; fi
  mkdir -p $W; say "worker $K: quota $QUOTA per pair (45 pairs = $((45 * QUOTA)) scenes) from seed $S (at most 6000 seeds)"
  gen $W --start-seed $S --episodes $((45 * QUOTA)) --gen-press-quota $QUOTA --gen-max-tries 6000; rc=$?
  say "worker $K: gen exit $rc; $(ls $TR/data/*.hdf5 2>/dev/null | wc -l) hdf5"
  [ $rc = 0 ] && [ -s $TR/GEN.json ] || { say "worker $K: generation did not finish (report)"; exit 1; }
  ;;
probe)
  PR=$G/probe/demo_clean/$T/aloha_agilex
  if [ ! -s $PR/GEN.json ]; then
    mkdir -p $G/probe; gen $G/probe --start-seed $PROBE_START --episodes 8 --gen-press-probe --gen-max-tries 1000
    say "probe gen exit $?"
  fi
  [ -s $PR/GEN.json ] || { say "probe set did not finish (report)"; exit 1; }
  ;;
finish)
  OFF=$(official_dir) || { say "no official demos: stop"; exit 1; }
  identity || { say "no official IDENTITY.json: stop"; exit 1; }
  rule || { say "no PRESS_FAST_RULE.json (here or diag/press_fast): stop (report)"; exit 1; }
  for k in $(seq 0 $((WORKERS - 1))); do
    [ -s $G/w$k/demo_clean/$T/aloha_agilex/GEN.json ] || { say "worker $k not finished: stop"; exit 1; }
  done
  PR=$G/probe/demo_clean/$T/aloha_agilex
  [ -s $PR/GEN.json ] || { say "probe set not finished: stop"; exit 1; }
  [ -s $G/GEN_CHECK_RENDER.json ] || { say "no render gate (part 'render'): stop"; exit 1; }
  # ---- merge (links; seed.txt, cards.jsonl and instructions in worker order; episode index renumbered)
  M=$G/merged/demo_clean/$T/aloha_agilex
  if [ ! -s $M/seed.txt ]; then
    rm -rf $G/merged; mkdir -p $M/data $M/instruction
    i=0; : > $M/seed.txt.tmp; : > $M/cards.jsonl
    for k in $(seq 0 $((WORKERS - 1))); do
      W=$G/w$k/demo_clean/$T/aloha_agilex; j=0
      cat $W/cards.jsonl >> $M/cards.jsonl
      for s in $(cat $W/seed.txt); do
        f=$(printf "%s/data/episode_%07d.hdf5" $W $j)
        if [ -f $f ]; then
          ln -s $f $(printf "%s/data/episode_%07d.hdf5" $M $i)
          [ -f $W/instruction/episode_$j.json ] && cp $W/instruction/episode_$j.json $M/instruction/episode_$i.json
        fi
        echo $s >> $M/seed.txt.tmp; i=$((i + 1)); j=$((j + 1))
      done
    done
    $PY - $G $WORKERS $M/GEN.json <<'PYEOF'
import json, sys
from pathlib import Path
g, n, out = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
parts = [json.loads((g / f"w{k}" / "demo_clean/press_button/aloha_agilex/GEN.json").read_text()) for k in range(n)]
out.write_text(json.dumps({"merged_from": [f"w{k}" for k in range(n)], "parts": parts}, indent=1) + "\n")
PYEOF
    mv $M/seed.txt.tmp $M/seed.txt
    say "merged: $(ls $M/data | wc -l) episodes, $(wc -l < $M/seed.txt) seeds, $(grep -c '"kept"' $M/cards.jsonl) kept in cards.jsonl"
  fi
  # ---- card 40's checks, quota 28 (4 x 7), check 2 in the cards mode (user 12-01 22:44)
  if [ ! -s $G/PRESS_GEN_CHECK.json ]; then
    $PY scripts/fullft/press_gen_check.py --train $M --probe $PR --official $OFF --rule $F/PRESS_FAST_RULE.json \
      --render $G/GEN_CHECK_RENDER.json --events-out $EV --out $G/PRESS_GEN_CHECK.json --check-button cards \
      --quota $((WORKERS * QUOTA)) --identity $IDN 2>&1 | tail -n 6
  fi
  cp -p $G/PRESS_GEN_CHECK.json $F/PRESS_GEN_MORE_CHECK.json 2>/dev/null
  $PY -c "import json,sys; sys.exit(0 if json.load(open('$G/PRESS_GEN_CHECK.json'))['pass'] is True else 1)" \
    || { say "PRESS GEN CHECK FAIL: nothing cached or uploaded (report)"; exit 1; }
  [ -s $EV ] || { say "no events file written by the check: stop (report)"; exit 1; }
  say "PRESS GEN CHECK PASS; events file sha256 $(sha256sum $EV | cut -c1-16)"
  # ---- the dense cache (episode ids gen_pb_<seed>, as card 40's)
  L=$G/links;
  if [ ! -f $P/$NAME/CACHE.json ]; then
    rm -rf $L; mkdir -p $L/data $L/instruction
    i=0
    for s in $(cat $M/seed.txt); do
      f=$(printf "%s/data/episode_%07d.hdf5" $M $i); [ -e $f ] && ln -s $(readlink -f $f) $L/data/gen_pb_${s}.hdf5
      j=$M/instruction/episode_$i.json; [ -f $j ] && cp $j $L/instruction/gen_pb_${s}.json
      i=$((i + 1))
    done
    say "$NAME: $(ls $L/data | wc -l) episodes -> build_dense (val 0) on GPU $GPU ($(df -h $R | tail -n 1 | awk '{print $4}') free)"
    ( CUDA_VISIBLE_DEVICES=$GPU $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $L/data --out $P/$NAME --val 0 \
        > $G/build_$NAME.log 2>&1; echo $? > $G/build_$NAME.rc ) &
    bp=$!
    n=0; while kill -0 $bp 2>/dev/null; do sleep 60; n=$((n + 1)); [ $((n % 10)) = 0 ] && say "building: $(tail -n 1 $G/build_$NAME.log | cut -c1-120)"; done
    say "build exit $(cat $G/build_$NAME.rc 2>/dev/null)"
  fi
  [ -f $P/$NAME/CACHE.json ] || { say "$NAME: no CACHE.json: stop (report)"; exit 1; }
  say "$NAME built ($(du -sh $P/$NAME | cut -f1))"
  # ---- this machine's part of the readiness check (the new H200 job checks all three caches again)
  rm -f $F/READY_arprop_press_g1260_preA40
  CUDA_VISIBLE_DEVICES= $PY scripts/fullft/ledger_ready.py --variant arprop --tasks $T --roots $P/$NAME --events $EV \
    --event-max 32 --marker READY_arprop_press_g1260_preA40 --skip-tests 2>&1 | grep -v '^\.\+$' | tail -n 6
  PASS=false; [ -f $F/READY_arprop_press_g1260_preA40 ] && PASS=true
  echo "{\"pass\": $PASS, \"check\": \"ledger_ready.py --tasks $T --roots $NAME --events $(basename $EV) --event-max 32 (A40)\", \"events_sha256\": \"$(sha256sum $EV | cut -d' ' -f1)\"}" > $F/PRESS_G1260_PRECHECK.json
  [ "$PASS" = true ] || { say "PRECHECK FAIL: nothing uploaded (report)"; exit 1; }
  # ---- relay: the cache, then the small files (PRESS_G1260_PRECHECK.json last)
  if ! $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME; then
    say "uploading $NAME ($(du -sh $P/$NAME | cut -f1)) to the cache relay"
    ( while sleep 600; do say "uploading $NAME"; done ) & hb=$!
    $HFPY scripts/fullft/cache_relay.py put $P/$NAME 2>&1 | tail -n 2
    pkill -P $hb 2>/dev/null; kill $hb 2>/dev/null
  fi
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $NAME || { say "$NAME: UPLOAD FAILED"; exit 1; }
  for f in $EV $F/PRESS_GEN_MORE_CHECK.json $F/PRESS_GEN_MORE_RENDER.json $F/PRESS_G1260_PRECHECK.json; do
    $HFPY scripts/memory_v2/migrate/relay.py put $f --prefix diag/press_button_fast_g1260 2>&1 | tail -n 1
  done
  $HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/press_button_fast_g1260 2>/dev/null | grep -q "^PRESS_G1260_PRECHECK.json " \
    && say "PASS: $NAME on the cache relay; events / checks on diag/press_button_fast_g1260" || { say "upload of the small files FAILED"; exit 1; }
  ;;
*) say "unknown part"; exit 2;;
esac
