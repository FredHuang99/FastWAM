#!/usr/bin/env bash
# mwam2 (old H200, GPU0), 12-21 (Opus; Fable v35 item B1, user 16:57 approved, 17:05 "fastest overall"): queue-line
# condition of obs_cf1600 = obs_s1600's exact line with the generated scenes replaced by 1,555 counterfactual ones.
# 0 GO file; 1 the official cache and dense_observe_and_pickup_cf1555_v1 (cache_ready.sh: relay copy, sha256).
set -u
cd /workspace/FastWAM-memory2
exec bash scripts/fullft/cache_ready.sh GO_obs_cf1600_h200o dense_observe_and_pickup_v1 dense_observe_and_pickup_cf1555_v1
