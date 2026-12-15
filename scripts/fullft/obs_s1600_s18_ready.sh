#!/usr/bin/env bash
# mwam2 (old H200), 12-15 (Opus; user 20:28 "旧 H200 GPU0 也计划起来"; 20:37 GPU0 = bus 81:00.0 is ours): queue-line
# condition of obs_s1600_s18 = obs_s1600's exact line (find-same, 1600 independent generated scenes, three-frame
# recipe, 10 frame-epochs) with seed 18 -- the second training of the main row's find-same cell (89), for the mean
# and best reported to the user. Described only (no verdict). 0 GO file; 1 the four caches (cache_ready.sh, sha256).
set -u
R=/workspace/FastWAM-memory2
cd $R
GO=GO_obs_s1600_s18_h200o
[ -f scripts/fullft/$GO ] || exit 1
ok=0
for c in dense_observe_and_pickup_v1 dense_observe_and_pickup_gen155_v1 dense_observe_and_pickup_gen600_v1 dense_observe_and_pickup_gen800b_v1; do
  [ -f outputs/memory_v2/press/$c/.verified ] || { bash scripts/fullft/cache_ready.sh $GO $c || ok=1; }
done
exit $ok
