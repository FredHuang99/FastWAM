#!/usr/bin/env bash
# A40, 12-23 20:4x (Opus; D-1223-1, user 20:15 approved; Status 14.153): H-33's choice is made on the 8-GPU 5090 (all four
# epochs there; scripts/robomme/x8_h33.sh) because the A40 is taken by another user's jobs. This task waits for that
# choice in the 5090's results snapshot (origin/results-x8: snap/x8/H33_DAGGER_CHOSEN_X8.json, tag e1..e4) and copies it
# to outputs/fullft/H33_DAGGER_CHOSEN.json, which the A40's H-24 test tasks read as before. A line every 10 min (the pool
# stops a task silent for 120 min); gives up after 96 h (exit 1).
set -u
cd /workspace/FastWAM-memory2 || exit 1
OUT=outputs/fullft/H33_DAGGER_CHOSEN.json
TMP=/tmp/h33_from_x8.$$.json
end=$(( $(date +%s) + 96 * 3600 ))
while [ $(date +%s) -lt $end ]; do
  if git fetch -q origin +results-x8:refs/remotes/origin/results-x8 2> /dev/null \
     && git show origin/results-x8:snap/x8/H33_DAGGER_CHOSEN_X8.json > $TMP 2> /dev/null \
     && python3 -c "import json, sys; sys.exit(0 if json.load(open(sys.argv[1])).get('tag') in ('e1', 'e2', 'e3', 'e4') else 1)" $TMP; then
    cp $TMP $OUT && rm -f $TMP
    echo "[h33-from-x8] $(TZ=Asia/Shanghai date '+%F %T') chosen $(python3 -c "import json; d = json.load(open('$OUT')); print(d['tag'], '|', d.get('machine'))") -> $OUT"
    exit 0
  fi
  echo "[h33-from-x8] $(TZ=Asia/Shanghai date '+%F %T') no choice in the 5090 snapshot yet; next look in 10 min"
  sleep 600
done
echo "[h33-from-x8] no choice after 96 h"
exit 1
