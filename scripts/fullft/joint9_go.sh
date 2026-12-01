#!/usr/bin/env bash
# mwam2 (old H200), 12-01 (Opus; plan v23 card 42): condition of the joint9 line (no quotes in queue conditions:
# h200_queue.sh passes them through xargs). exit 0 = joint9 may start: its 200-update smoke passed (SMOKE.json pass
# true), RoboMME R1 has ended (SUMMARY.json or QUEUE_FAILED), and joint9_ready.sh says the data are here and checked.
# With argument "fallback": the condition of ranking_v3a_s18 here instead (GO_ranking_v3a_s18_h200o, committed by Opus
# only if the joint9 smoke failed; R1 ended; h200o_v22_ready.sh fetched its events / cache).
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
r1_ended() { [ -f $F/robomme_r1_pick/SUMMARY.json ] || [ -f $F/robomme_r1_pick/QUEUE_FAILED ]; }
if [ "${1:-}" = fallback ]; then
  [ -f scripts/fullft/GO_ranking_v3a_s18_h200o ] && r1_ended && bash scripts/fullft/h200o_v22_ready.sh GO_ranking_v3a_s18_h200o ranking_v3a_s18
  exit $?
fi
[ -f $F/smoke_joint9/SMOKE.json ] || exit 1
/opt/mwam/bin/python -c "import json, sys; sys.exit(0 if json.load(open(sys.argv[1])).get('pass') is True else 1)" $F/smoke_joint9/SMOKE.json || exit 1
r1_ended || exit 1
bash scripts/fullft/joint9_ready.sh
