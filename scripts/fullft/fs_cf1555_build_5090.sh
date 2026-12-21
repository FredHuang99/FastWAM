#!/usr/bin/env bash
# mwam5090, 12-21 17:3x (Opus; Fable v35 item B1; registered reading: the obs_cf1600 line of scripts/fullft/h200_queue.txt).
# After fs_cf_gen_5090.sh A and B: pick the 311 training groups (card 25's intact 31, card 30's intact 151, then parts
# A and B in seed order) and the 2 probe groups (card 30's cf10probe2 when intact, else the last 2 of part B), run
# cards 25 / 30's checks on the NEW groups before any cache is built (card 30's set: 1 target fixed; 2 same table with
# the threshold the user approved on 11-27 (--gate8, first 40 common seeds); 3 expert >= 90 % per target; 4 card 8's
# render gate re-run on the official seeds 0-2 with the current code), check the seeds against the evaluation banks,
# then build one cache (dense_observe_and_pickup_cf1555_v1, 1,555 scenes, val 0) and put it on the cache relay; the
# probe cache is rebuilt only when it is not already here. FAIL anywhere -> stop, nothing cached or uploaded (report).
#   q5090.txt: fs1555-build | gpu | test -f outputs/fullft/gen_cf1555/A/DONE && test -f outputs/fullft/gen_cf1555/B/DONE | export GPU=...; bash scripts/fullft/fs_cf1555_build_5090.sh
# Own log: outputs/fullft/FS1555_BUILD_<time>.txt ; result outputs/fullft/gen_cf1555/GROUPS.json, FS1555_CHECK*.json
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
G=$F/gen_cf1555
LOG=$F/FS1555_BUILD_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[fs1555-build] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python
. $R/scripts/fullft/duty_5090.sh   # 12-21 22:5x (user 22:42): one card at a time, alternating, with rests
T=observe_and_pickup
GPU=${GPU:-0}
TRAIN_NAME=dense_${T}_cf1555_v1; PROBE_NAME=dense_${T}_cf10probe2_v1
say() { echo "[fs1555-build] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU"
# the selection, the seed checks and the link list, in one place (python): writes $G/GROUPS.json and $G/links.tsv
$PY - "$F" "$G" <<'PYEOF' || { say "selection / seed check FAIL: stop (report)"; exit 1; }
import json, sys
from pathlib import Path
F, G = Path(sys.argv[1]), Path(sys.argv[2])
T = "observe_and_pickup"
def tdir(base, k): return base / f"t{k}" / "demo_clean" / T / "aloha_agilex"
def episodes(base):
    """seed -> {k: (hdf5, instruction json)} for the complete groups under base (all 5 saved, 5 candidates)."""
    per, five = [], set()
    for k in range(5):
        d = tdir(base, k)
        seeds = [int(x) for x in (d / "seed.txt").read_text().split()] if (d / "seed.txt").exists() else []
        per.append({s: (d / "data" / f"episode_{i:07d}.hdf5", d / "instruction" / f"episode_{i}.json")
                    for i, s in enumerate(seeds) if (d / "data" / f"episode_{i:07d}.hdf5").exists()})
        if (d / "targets.jsonl").exists():
            for x in map(json.loads, (d / "targets.jsonl").read_text().splitlines()):
                if x["phase"] == "plan" and x["candidates"] == 5:
                    five.add(x["seed"])
    ok = set(per[0]).intersection(*per[1:]) & five
    return {s: {k: per[k][s] for k in range(5)} for s in sorted(ok)}
def listed(j, key):
    return [int(s) for s in json.load(open(j))[key].split()] if j.exists() else []
src = {"c25": (F / "gen_cf/cf", listed(F / "gen_cf/GROUPS.json", "train")),
       "c30": (F / "gen_cf800/cf", listed(F / "gen_cf800/GROUPS.json", "train"))}
train, links, origin = [], [], {}
for name, (base, seeds) in src.items():
    have = episodes(base) if base.exists() else {}
    for s in seeds:
        if s in have:
            train.append(s); origin[s] = name; links.append((s, have[s]))
new = {p: episodes(G / p) for p in ("A2", "B2")}   # 12-21 20:5x: the parts that run on one card (A / B died at once)
probe30 = [s for s in listed(F / "gen_cf800/GROUPS.json", "probe") if s in (episodes(F / "gen_cf800/cf") if (F / "gen_cf800/cf").exists() else {})]
need = 311 - len(train)
newseeds = sorted(new["A2"]) + sorted(new["B2"])
probe_new = []
if len(probe30) < 2:                       # the last 2 of part B are the probe groups
    probe_new = sorted(new["B2"])[-2:]
    newseeds = [s for s in newseeds if s not in probe_new]
take = newseeds[:need]
if len(take) < need:
    print(f"only {len(take)} new groups for {need} missing"); sys.exit(1)
for s in take:
    part = "A2" if s in new["A2"] else "B2"
    train.append(s); origin[s] = part; links.append((s, new[part][s]))
probe = probe30[:2] if len(probe30) >= 2 else probe_new
# seed checks: new seeds >= 40,000,000; reused ones as their cards checked them; all disjoint from the evaluation banks
# (st_seed = 100000 x (1 + seed): seed 0 -> 100,000..<4,300,000 is far below; seed 42 -> 4,300,000+), from each other
bad = [s for s in train + probe if 4_300_000 <= s < 10_000_000 or 100_000 <= s < 4_300_000 or s < 100_000]
fresh_low = [s for s in take + probe_new if s < 40_000_000]
dup = len(set(train + probe)) != len(train + probe)
rep = {"train_groups": len(train), "scenes": 5 * len(train), "from": {k: sum(1 for v in origin.values() if v == k) for k in ("c25", "c30", "A2", "B2")},
       "probe": probe, "probe_from": "c30" if len(probe30) >= 2 else "B", "seed_check": {"in_eval_ranges": bad, "new_below_40M": fresh_low, "duplicates": dup},
       "train": " ".join(map(str, train))}
json.dump(rep, open(G / "GROUPS.json", "w"), indent=1)
with open(G / "links.tsv", "w") as f:
    for s, eps in links:
        for k in range(5):
            f.write(f"{s}\t{k}\t{eps[k][0]}\t{eps[k][1]}\n")
with open(G / "probe_links.tsv", "w") as f:
    pe = episodes(F / "gen_cf800/cf") if len(probe30) >= 2 else new["B2"]
    for s in probe:
        for k in range(5):
            f.write(f"{s}\t{k}\t{pe[s][k][0]}\t{pe[s][k][1]}\n")
print(json.dumps({k: v for k, v in rep.items() if k != "train"}))
sys.exit(0 if len(train) == 311 and not bad and not fresh_low and not dup else 1)
PYEOF
say "selection: $(python3 -c "import json; d=json.load(open('$G/GROUPS.json')); print(d['train_groups'], 'groups', d['from'], 'probe', d['probe'], d['probe_from'])")"
# check 4 (render gate, current code), then checks 1-3 on each NEW part that holds groups
OFF=""
for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex; do
  [ -f $d/seed.txt ] && [ -d $d/data ] && { OFF=$d; break; }
done
[ -n "$OFF" ] || { say "no official seed.txt: the render gate cannot be re-run; stop (report)"; exit 1; }
RS=$(cat $OFF/seed.txt | tr -s ' \n' ' ' | xargs -n1 | head -n 3 | tr '\n' ' ')
if [ ! -f $G/render/demo_clean/$T/aloha_agilex/data/episode_0000002.hdf5 ]; then
  mkdir -p $G/render
  C=$(duty_turn)
  CUDA_VISIBLE_DEVICES=$C $PY -m fastwam.memory_v2.online gen --tasks $T --output $G/render --gen-seeds $RS >> $G/render.log 2>&1
  say "render seeds $RS: gen exit $? (card $(duty_card $C))"; duty_rest
fi
$PY scripts/fullft/gen_check.py --gen $G/render/demo_clean/$T/aloha_agilex/data --official $OFF/data --n 3 \
  --gate background --out $G/GEN_CHECK_RENDER.json; say "card 8's render gate (background): exit $?"
for p in A2 B2; do
  [ -d $G/$p/t0 ] || continue
  $PY scripts/fullft/card25_check.py --base $G/$p --render $G/GEN_CHECK_RENDER.json --out $G/FS1555_CHECK_$p.json --gate8 --max-seeds 40
  $PY -c "import json,sys; sys.exit(0 if json.load(open('$G/FS1555_CHECK_$p.json'))['pass'] is True else 1)" \
    || { say "FS1555 CHECK $p FAIL: nothing cached or uploaded (report)"; exit 1; }
  say "FS1555 CHECK $p PASS"
done
build() {   # name, links file
  local name=$1 L=$G/links_$1
  rm -rf $L; mkdir -p $L/data $L/instruction
  while IFS=$'\t' read -r s k h j; do
    ln -s $h $L/data/gen_cf_${s}_t$k.hdf5; [ -f "$j" ] && cp $j $L/instruction/gen_cf_${s}_t$k.json
  done < $2
  say "$name: $(ls $L/data | wc -l) episodes -> build_dense (val 0)"
  # resumes per episode (COMPLETE.json), so it runs in turns of DUTY_WORK s on alternating cards with DUTY_REST between
  duty_run build_$name $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $L/data --out $P/$name --val 0 \
    >> $G/build_$name.log 2>&1; say "build exit $? ($(grep -c 'turn .* on card' $G/build_$name.log) turn(s); $(tail -n 1 $G/build_$name.log | cut -c1-160))"
  [ -f $P/$name/CACHE.json ] || { say "$name: no CACHE.json"; return 1; }
}
relay() {
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $1 && { say "$1 on the cache relay"; return 0; }
  local i rc
  for i in $(seq 1 36); do      # NO ROOM (exit 3, after its own 10-min wait): RoboMME's caches go first; try again, 6 h at most
    $HFPY scripts/fullft/cache_relay.py put $P/$1 > $G/relay_put.log 2>&1; rc=$?; tail -n 2 $G/relay_put.log
    [ $rc -eq 3 ] || break
  done
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $1 && say "$1 on the cache relay" || { say "$1: UPLOAD FAILED"; return 1; }
}
[ -f $P/$TRAIN_NAME/CACHE.json ] || build $TRAIN_NAME $G/links.tsv || exit 1
[ "$(ls $P/$TRAIN_NAME/ 2>/dev/null | wc -l)" -gt 0 ] && relay $TRAIN_NAME || exit 1
# card 30's probe groups keep card 30's probe cache name (same scenes); new probe groups get their own name
[ "$(python3 -c "import json; print(json.load(open('$G/GROUPS.json'))['probe_from'])")" = B ] && PROBE_NAME=dense_${T}_cf1555probe2_v1
[ -f $P/$PROBE_NAME/CACHE.json ] || build $PROBE_NAME $G/probe_links.tsv || exit 1
say "FS1555 BUILD DONE: $TRAIN_NAME ($(python3 -c "import json; print(json.load(open('$G/GROUPS.json'))['scenes'])") scenes) on the relay; probe cache $PROBE_NAME here"
