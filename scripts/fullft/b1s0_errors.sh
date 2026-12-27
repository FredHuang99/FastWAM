#!/usr/bin/env bash
# mwam-a40, CPU, 12-27 (Opus): B1's seed-0 runs (closed_loop/b1s0, the seed-0 official observe_and_pickup list) have
# episodes that end in ERROR.json at environment setup (setup_demo -> _init_task_env_). For each such seed: the
# exception (last lines), and whether other models' runs on the same list (closed_loop/w05s0/*) finished that seed.
# -> outputs/fullft/B1S0_ERRORS.txt (in the A40 snapshot). Read-only.
O=/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop
OUT=/workspace/FastWAM-memory2/outputs/fullft/B1S0_ERRORS.txt
{
  echo "[b1s0-errors] $(date '+%F %T')"
  for e in $(ls $O/b1s0/*/on/observe_and_pickup/seed_*/ERROR.json 2>/dev/null); do
    d=$(dirname $e); s=$(basename $d); lab=$(echo $e | awk -F/ '{print $(NF-4)}')
    echo "== $lab $s  (result.json: $([ -f $d/result.json ] && echo yes || echo no))"
    /opt/mwam/bin/python - "$e" <<'PY'
import json, sys
j = json.loads(open(sys.argv[1]).read())
t = j.get("traceback") or j.get("error") or json.dumps(j)[:3000]
lines = [l for l in str(t).splitlines() if l.strip()]
print("\n".join("   " + l[:220] for l in lines[-8:]))
PY
    for r in $O/w05s0/*/on/observe_and_pickup/$s; do
      [ -d "$r" ] && echo "   other run $(echo $r | awk -F/ '{print $(NF-3)}'): $([ -f $r/result.json ] && echo finished || echo NOT finished)$([ -f $r/ERROR.json ] && echo ' (ERROR.json)')"
    done
  done
  echo "[b1s0-errors] finished episodes per label:"
  for l in $O/b1s0/*/on/observe_and_pickup $O/w05s0/*/on/observe_and_pickup; do
    echo "   $(echo $l | awk -F/ '{print $(NF-4)"/"$(NF-3)}'): $(ls $l/seed_*/result.json 2>/dev/null | wc -l) result.json, $(ls $l/seed_*/ERROR.json 2>/dev/null | wc -l) ERROR.json"
  done
} > $OUT 2>&1
cat $OUT
