#!/usr/bin/env bash
# 12-16 (Opus; paper skeleton H-12, TaskPlan 10): the v3c events files (joint9's writer: delta 0.012, min_path 0.015,
# provisional 0.002) of the generated demos that go into joint9g_s17, written from the raw demos that only the 5090 holds,
# each checked against the official demos by gen_events.py's own sanity check and put on the relay as
# diag/<task>_<tag> (the new H200's prepare_data fetches them from there). CPU only, read-only on the demos, minutes.
#   find-same gen155 / gen600 / gen800b: links gen_<seed>.hdf5 as gen_obs_5090.sh build() made them (rebuilt the same way
#     into a scratch folder if the links folder is gone), keys observe_and_pickup/gen_<seed> = the dense cache ids;
#   swap_T g400: outputs/fullft/gen_swap_T/links/data (gen_<seed>.hdf5), as events_swap_T_g400.json (writer A) was;
#   press_button g360: outputs/fullft/gen_press/links_dense_press_button_g360_v1/data (gen_pb_<seed>.hdf5).
# Also (12-16 13:2x) puts the three find-same generated caches on the cache relay (see below).
# Writes outputs/fullft/GEN_V3C_5090.json {tag: exit code}; exit 0 only when all eight steps passed.
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
export PYTHONPATH=$R/src
PY=/opt/mwam/bin/python
say() { echo "[gen-v3c] $(date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60)"
links() {   # name, batch -> folder of gen_<seed>.hdf5 for a find-same batch
  local L=$F/gen_obs/links_$1 src=$F/gen_obs/$2/demo_clean/observe_and_pickup/aloha_agilex
  if ls $L/data/gen_*.hdf5 >/dev/null 2>&1; then echo $L/data; return; fi
  L=$F/gen_obs/v3c_links_$2; rm -rf $L; mkdir -p $L/data
  for f in $src/data/episode_*.hdf5; do
    k=$(basename $f .hdf5); k=${k#episode_}; s=$(cat $src/seed.txt | xargs -n1 | sed -n "$((10#$k + 1))p")
    ln -s $f $L/data/gen_$s.hdf5
  done
  echo $L/data
}
declare -A RC
# 12-16 13:2x (user 13:17 "5090可以跑"): the new H200 no longer holds the find-same generated caches (its relay_up_gen
# found no local folder; the relay copies were pruned 12-08) -> put them on the cache relay from here, where they were
# built (gen_obs_5090.sh: $R/outputs/memory_v2/press/<name>); joint9g_s17 (new H200) and obs_s1600_s18 (old H200) fetch
# them from the relay. A cache already on the relay is skipped; a missing local one is reported (exit code 1 at the end).
HFPY=/opt/hf-tools/bin/python
P=$R/outputs/memory_v2/press
ON=$($HFPY scripts/fullft/cache_relay.py ls 2>/dev/null)
for c in dense_observe_and_pickup_gen155_v1 dense_observe_and_pickup_gen600_v1 dense_observe_and_pickup_gen800b_v1; do
  if echo "$ON" | grep -qx $c; then say "$c: already on the cache relay"; RC[put_$c]=0; continue; fi
  if [ ! -f $P/$c/CACHE.json ]; then say "$c: no local cache ($P/$c)"; RC[put_$c]=1; continue; fi
  say "$c: put ($(du -sh $P/$c | cut -f1))"
  $HFPY scripts/fullft/cache_relay.py put $P/$c 2>&1 | tail -n 2
  $HFPY scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx $c && { say "$c on the cache relay"; RC[put_$c]=0; } \
    || { say "$c: UPLOAD FAILED"; RC[put_$c]=1; }
done
run() {     # task, tag, data folder
  local d=$3
  say "$1 $2: $(ls $d 2>/dev/null | wc -l) demos in $d"
  $PY scripts/fullft/gen_events.py --task $1 --writer v3c --tag $2 --data $d --relay 2>&1 | tail -n 4
  RC[$1_$2]=${PIPESTATUS[0]}
  say "$1 $2: exit code ${RC[$1_$2]}"
}
run observe_and_pickup gen155_v3c $(links dense_observe_and_pickup_gen155_v1 gen155)
run observe_and_pickup gen600_v3c $(links dense_observe_and_pickup_gen600_v1 gen600)
run observe_and_pickup gen800b_v3c $(links dense_observe_and_pickup_gen800b_v1 gen800b)
run swap_T g400_v3c $F/gen_swap_T/links/data
run press_button g360_v3c $F/gen_press/links_dense_press_button_g360_v1/data
$PY - "$F/GEN_V3C_5090.json" <<EOF
import json, sys
rc = {$(for k in "${!RC[@]}"; do printf '"%s": %s, ' "$k" "${RC[$k]}"; done)}
json.dump(rc, open(sys.argv[1], "w"), indent=1)
print("GEN V3C 5090:", rc)
sys.exit(0 if rc and all(v == 0 for v in rc.values()) else 1)
EOF
