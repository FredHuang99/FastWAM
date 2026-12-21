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
# 12-21 23:xx (Opus; B1 moved to the A40, where nothing of cards 25 / 30 exists: all 311 + 2 groups come from parts
# W0..W3): stages, so the A40 queue can run them as separate tasks and encode the cache on several GPUs at once
# (build_dense.py MWAM_BUILD_SHARD; each episode is still encoded once; the last stage verifies all and writes CACHE.json):
#   bash fs_cf1555_build_5090.sh [all | official | render | select | prep | shard K N | finish]      PARTS="W0 W1 W2 W3"
#   all (default) = the 5090's one-go path as before (select -> render gate -> checks -> cache -> relay -> probe cache).
#   official: the official observe_and_pickup demos (fetch.py) where the render gate reads them; render: card 8's render
#   gate with the current code (FAIL -> exit 1, before anything is generated); select: the selection, the seed checks and
#   cards 25 / 30's checks on every part; prep: links + build_dense prepare; shard K N: encode records i % N == K;
#   finish: the full build (verifies, CACHE.json), the cache relay, the probe cache.
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
G=$F/gen_cf1555
STAGE=${1:-all}; SK=${2:-}; SN=${3:-}
PARTS=${PARTS:-A2 B2}
LOG=$F/FS1555_BUILD_${STAGE}${SK}_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[fs1555-build] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
[ -f /opt/oidn-2.0.1-sass120/lib/libOpenImageDenoise.so.2 ] && export MWAM_OIDN_LIB=/opt/oidn-2.0.1-sass120/lib   # the 5090s only
PY=/opt/mwam/bin/python
HFPY=/opt/hf-tools/bin/python
. $R/scripts/fullft/duty_5090.sh   # 12-21 22:5x (user 22:42): one card at a time, alternating, with rests
T=observe_and_pickup
GPU=${GPU:-0}
TRAIN_NAME=dense_${T}_cf1555_v1; PROBE_NAME=dense_${T}_cf10probe2_v1
say() { echo "[fs1555-build] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $GPU; stage $STAGE $SK $SN; parts $PARTS"
( while sleep 600; do say "alive ($STAGE $SK)"; done ) & HB=$!      # the A40 pool's no-output rule
trap 'rc=$?; kill $HB 2>/dev/null; echo "[fs1555-build] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
# the selection, the seed checks and the link list, in one place (python): writes $G/GROUPS.json and $G/links.tsv
select_groups() {
$PY - "$F" "$G" "$PARTS" <<'PYEOF' || { say "selection / seed check FAIL: stop (report)"; exit 1; }
import json, sys
from pathlib import Path
F, G = Path(sys.argv[1]), Path(sys.argv[2])
PARTS = sys.argv[3].split()           # 12-21: the new parts, in order ("A2 B2" on the 5090; "W0 W1 W2 W3" on the A40)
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
new = {p: episodes(G / p) if (G / p).exists() else {} for p in PARTS}   # 12-21 20:5x: A2 / B2 (A / B died at once); 23:xx W0..W3
probe30 = [s for s in listed(F / "gen_cf800/GROUPS.json", "probe") if s in (episodes(F / "gen_cf800/cf") if (F / "gen_cf800/cf").exists() else {})]
need = 311 - len(train)
newseeds = [s for p in PARTS for s in sorted(new[p])]
last = PARTS[-1]
probe_new = []
if len(probe30) < 2:                       # the last 2 of the last part are the probe groups
    probe_new = sorted(new[last])[-2:]
    newseeds = [s for s in newseeds if s not in probe_new]
take = newseeds[:need]
if len(take) < need:
    print(f"only {len(take)} new groups for {need} missing"); sys.exit(1)
for s in take:
    part = next(p for p in PARTS if s in new[p])
    train.append(s); origin[s] = part; links.append((s, new[part][s]))
probe = probe30[:2] if len(probe30) >= 2 else probe_new
# seed checks: new seeds >= 40,000,000; reused ones as their cards checked them; all disjoint from the evaluation banks
# (st_seed = 100000 x (1 + seed): seed 0 -> 100,000..<4,300,000 is far below; seed 42 -> 4,300,000+), from each other
bad = [s for s in train + probe if 4_300_000 <= s < 10_000_000 or 100_000 <= s < 4_300_000 or s < 100_000]
fresh_low = [s for s in take + probe_new if s < 40_000_000]
dup = len(set(train + probe)) != len(train + probe)
rep = {"train_groups": len(train), "scenes": 5 * len(train), "from": {k: sum(1 for v in origin.values() if v == k) for k in ["c25", "c30"] + PARTS},
       "probe": probe, "probe_from": "c30" if len(probe30) >= 2 else last, "seed_check": {"in_eval_ranges": bad, "new_below_40M": fresh_low, "duplicates": dup},
       "train": " ".join(map(str, train))}
json.dump(rep, open(G / "GROUPS.json", "w"), indent=1)
with open(G / "links.tsv", "w") as f:
    for s, eps in links:
        for k in range(5):
            f.write(f"{s}\t{k}\t{eps[k][0]}\t{eps[k][1]}\n")
with open(G / "probe_links.tsv", "w") as f:
    pe = episodes(F / "gen_cf800/cf") if len(probe30) >= 2 else new[last]
    for s in probe:
        for k in range(5):
            f.write(f"{s}\t{k}\t{pe[s][k][0]}\t{pe[s][k][1]}\n")
print(json.dumps({k: v for k, v in rep.items() if k != "train"}))
sys.exit(0 if len(train) == 311 and not bad and not fresh_low and not dup else 1)
PYEOF
say "selection: $(python3 -c "import json; d=json.load(open('$G/GROUPS.json')); print(d['train_groups'], 'groups', d['from'], 'probe', d['probe'], d['probe_from'])")"
}
official_dir() {
  for d in /workspace/FastWAM/resources/RMBench/data/demo_clean/$T/aloha_agilex $P/demo_clean/$T/aloha_agilex; do
    [ -f $d/seed.txt ] && [ -d $d/data ] && { echo $d; return 0; }
  done
  return 1
}
official() {    # the official demos where the render gate reads them (RMBench at the pinned revision; press/fetch.py)
  OFF=$(official_dir) && { say "official demos here: $OFF ($(ls $OFF/data | wc -l) hdf5)"; return 0; }
  $PY scripts/memory_v2/press/fetch.py --task $T 2>&1 | tail -n 20
  OFF=$(official_dir) || { say "no official $T demos after fetch.py: stop (report)"; exit 1; }
  say "official demos: $OFF ($(ls $OFF/data | wc -l) hdf5, $(wc -w < $OFF/seed.txt) seeds)"
}
identity() {    # 12-22 02:5x: the official cache's IDENTITY.json (reader config): local, else from the cache relay (manifest
                # sha256 checked), as press_gen_more_a40.sh does -- the A40 has no local official observe_and_pickup cache
  IDN=$P/dense_${T}_v1/IDENTITY.json
  [ -f $IDN ] && return 0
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
    raise SystemExit(f"[fs1555] {name}/IDENTITY.json sha256 {got[:12]} != manifest {want[:12]}")
out.parent.mkdir(parents=True, exist_ok=True); shutil.copy(ident, out)
print(f"[fs1555] {name}/IDENTITY.json fetched from the cache relay, sha256 {got[:12]} as in its manifest -> {out}")
PYEOF
  [ -s $IDN ] || { say "no IDENTITY.json for dense_${T}_v1 (local or relay): stop (report)"; exit 1; }
}
render_gate() { # check 4: card 8's render gate on the official seeds 0-2 re-generated with the current code
  OFF=$(official_dir) || { say "no official seed.txt: the render gate cannot be re-run; stop (report)"; exit 1; }
  identity
  RS=$(tr -s ' \n' '\n' < $OFF/seed.txt | grep -v '^$' | head -n 3 | tr '\n' ' ')
  if [ ! -f $G/render/demo_clean/$T/aloha_agilex/data/episode_0000002.hdf5 ]; then
    mkdir -p $G/render
    C=$(duty_turn)
    CUDA_VISIBLE_DEVICES=$C $PY -m fastwam.memory_v2.online gen --tasks $T --output $G/render --gen-seeds $RS >> $G/render.log 2>&1
    say "render seeds $RS: gen exit $? (card $(duty_card $C))"; duty_rest
  fi
  $PY scripts/fullft/gen_check.py --gen $G/render/demo_clean/$T/aloha_agilex/data --official $OFF/data --n 3 \
    --gate background --identity $IDN --out $G/GEN_CHECK_RENDER.json; say "card 8's render gate (background): exit $?"
}
part_checks() { # checks 1-3 (+ 4 read from the render gate's file) on each NEW part that holds groups
  local p
  identity
  for p in $PARTS; do
    [ -d $G/$p/t0 ] || continue
    $PY scripts/fullft/card25_check.py --base $G/$p --render $G/GEN_CHECK_RENDER.json --out $G/FS1555_CHECK_$p.json --gate8 --max-seeds 40 --identity $IDN
    $PY -c "import json,sys; sys.exit(0 if json.load(open('$G/FS1555_CHECK_$p.json'))['pass'] is True else 1)" \
      || { say "FS1555 CHECK $p FAIL: nothing cached or uploaded (report)"; exit 1; }
    say "FS1555 CHECK $p PASS"
  done
}
links() {   # name, links file -> $G/links_<name>/data (symlinks) + instruction copies
  local name=$1 L=$G/links_$1
  rm -rf $L; mkdir -p $L/data $L/instruction
  while IFS=$'\t' read -r s k h j; do
    ln -s $h $L/data/gen_cf_${s}_t$k.hdf5; [ -f "$j" ] && cp $j $L/instruction/gen_cf_${s}_t$k.json
  done < $2
  say "$name: $(ls $L/data | wc -l) episodes linked"
}
encode() {  # name [env...]: build_dense on the linked episodes (resumes per episode, COMPLETE.json)
  local name=$1; shift
  # on the dual 5090 in turns of DUTY_WORK s on alternating cards with DUTY_REST between (duty_5090.sh); elsewhere one run
  env "$@" bash -c '. '"$R"'/scripts/fullft/duty_5090.sh; duty_run "$0" "${@}"' build_$name \
    $PY scripts/memory_v2/press/build_dense.py build --task $T --raw $G/links_$name/data --out $P/$name --val 0 \
    >> $G/build_$name${SK:+_shard$SK}.log 2>&1
  local rc=$?
  say "build_dense $name $* exit $rc ($(tail -n 1 $G/build_$name${SK:+_shard$SK}.log | cut -c1-160))"
  return $rc
}
build() {   # name, links file: the whole cache in one go (the 5090 path, the probe cache, and the A40's finish)
  local name=$1
  [ -d $G/links_$name/data ] || links $name $2
  encode $name GPU=$GPU || true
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
probe_name() {  # card 30's probe groups keep card 30's probe cache name (same scenes); new probe groups get their own name
  [ "$(python3 -c "import json; print(json.load(open('$G/GROUPS.json'))['probe_from'])")" = c30 ] || PROBE_NAME=dense_${T}_cf1555probe2_v1
}
finish() {
  [ -f $P/$TRAIN_NAME/CACHE.json ] || build $TRAIN_NAME $G/links.tsv || exit 1
  [ "$(ls $P/$TRAIN_NAME/ 2>/dev/null | wc -l)" -gt 0 ] && relay $TRAIN_NAME || exit 1
  probe_name
  [ -f $P/$PROBE_NAME/CACHE.json ] || build $PROBE_NAME $G/probe_links.tsv || exit 1
  say "FS1555 BUILD DONE: $TRAIN_NAME ($(python3 -c "import json; print(json.load(open('$G/GROUPS.json'))['scenes'])") scenes) on the relay; probe cache $PROBE_NAME here"
  echo "$(TZ=Asia/Shanghai date '+%F %T') $TRAIN_NAME" > $G/BUILD_DONE
}
case $STAGE in
  all)      select_groups; render_gate; part_checks; finish;;
  official) official;;
  render)   render_gate
            $PY -c "import json,sys; sys.exit(0 if json.load(open('$G/GEN_CHECK_RENDER.json')).get('pass') is True else 1)" \
              || { say "card 8's render gate FAIL on this machine: nothing generated (report)"; exit 1; }
            say "card 8's render gate PASS";;
  select)   select_groups; part_checks; echo "$(TZ=Asia/Shanghai date '+%F %T')" > $G/SELECT_PASS;;
  prep)     [ -f $G/SELECT_PASS ] || { say "no SELECT_PASS: run the select stage first"; exit 1; }
            links $TRAIN_NAME $G/links.tsv; encode $TRAIN_NAME GPU=$GPU MWAM_BUILD_PREPARE_ONLY=1 || exit 1
            [ -f $P/$TRAIN_NAME/PREPARED.json ] || { say "no PREPARED.json"; exit 1; }
            probe_name; links $PROBE_NAME $G/probe_links.tsv;;
  shard)    [ -f $P/$TRAIN_NAME/PREPARED.json ] || { say "no PREPARED.json: run the prep stage first"; exit 1; }
            encode $TRAIN_NAME GPU=$GPU MWAM_BUILD_SHARD=$SK/$SN || exit 1;;
  finish)   [ -f $G/SELECT_PASS ] || { say "no SELECT_PASS"; exit 1; }; finish;;
  *) echo "stage: all | official | render | select | prep | shard K N | finish"; exit 2;;
esac
