#!/usr/bin/env bash
# mwam5090, 12-01 (Opus; plan v23 tonight-doc 5 step 4 / cards 41 and 42): the timely writer's events files
# (task_v3c_events.py --relay; rearr_joint3's thresholds = D2's writer: delta 0.012, min_path 0.015, provisional 0.002)
# for swap_T (card 41), battery_try, cover_blocks, observe_and_pickup (card 42) -> relay diag/<task>_v3c, where the
# new / old H200 jobs fetch them (gaas_run.pbs prepare_data; ledger_ready.py checks each file against the cache in the
# job, marker READY_arprop_events_<task>_v3c, as for rearr_joint3's three files). Checks here (as v20_prep_5090.sh part 3):
# demos, events per demo against the 32-entry record, episode keys against the task's rule-A file events_<task>.json.
# blocks_ranking_try / put_back_block / swap_blocks / rearrange_blocks / press_button already have theirs (v20 prep, D2).
# CPU / network only.  q5090.txt: v23-events | cpu | - | bash scripts/fullft/v23_events_5090.sh
# Own log: outputs/fullft/V23_EVENTS_5090_<time>.txt ; summary outputs/fullft/V23_EVENTS_5090.json
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
LOG=$F/V23_EVENTS_5090_$(date +%Y%m%d_%H%M).txt
mkdir -p $F/events
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[v23ev] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
say() { echo "[v23ev] $(date '+%F %T') $*"; }
rc=0
for t in ${TASKS:-swap_T battery_try cover_blocks observe_and_pickup}; do
  say "===== $t"
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/task_v3c_events.py --task $t --relay 2>&1 | tail -n 4
  [ -s $F/events/events_${t}_v3c.json ] || { say "$t: no events file written"; rc=1; continue; }
  /opt/mwam/bin/python - $t <<'PY' || rc=1
import json, sys
from pathlib import Path
t = sys.argv[1]
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
v = json.loads((F / "events" / f"events_{t}_v3c.json").read_text())
new = v["episodes"]
n = sorted(len(x) for x in new.values())
row = {"rule": v.get("rule"), "demos": len(new), "events_per_demo": {"min": n[0], "median": n[len(n) // 2], "max": n[-1]},
       "demos_above_32": sum(x > 32 for x in n)}
old = F / "events" / f"events_{t}.json"
if old.exists():
    o = json.loads(old.read_text())
    o = o.get("episodes", o)
    a, b = set(new), set(o)
    row["keys_vs_rule_A"] = {"same": len(a & b), "only_new": len(a - b), "only_old": len(b - a)}
ok = ("provisional=0.002" in str(v.get("rule"))) and "delta=0.012" in str(v.get("rule")) and len(new) >= 50 \
    and (row.get("keys_vs_rule_A") is None or (row["keys_vs_rule_A"]["only_new"] == 0 and row["keys_vs_rule_A"]["only_old"] == 0))
row["pass"] = ok
p = F / "V23_EVENTS_5090.json"
d = json.loads(p.read_text()) if p.exists() else {}
d[t] = row
p.write_text(json.dumps(d, indent=1) + "\n")
print(f"[v23ev] {t}: {json.dumps(row)}")
sys.exit(0 if ok else 1)
PY
  say "relay diag/${t}_v3c: $($HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/${t}_v3c 2>/dev/null | tr '\n' ' ')"
  # pre-check of the training job's own check (ledger_ready.py against the dense cache), if the cache is here
  if [ -f $R/outputs/memory_v2/press/dense_${t}_v1/CACHE.json ]; then
    c3=""; case "$t" in cover_blocks|rearrange_blocks) c3="--check3 subset";; esac
    rm -f $F/READY_arprop_events_${t}_v3c_precheck5090
    PYTHONPATH=src CUDA_VISIBLE_DEVICES= /opt/mwam/bin/python scripts/fullft/ledger_ready.py --variant arprop --tasks $t \
      --events $F/events/events_${t}_v3c.json --event-max 32 $c3 --marker READY_arprop_events_${t}_v3c_precheck5090 \
      --skip-tests 2>&1 | grep -v '^\.\+$' | tail -n 6
    [ -f $F/READY_arprop_events_${t}_v3c_precheck5090 ] && say "$t: ledger_ready pre-check PASSED" || { say "$t: ledger_ready pre-check FAILED"; rc=1; }
  else
    say "$t: dense_${t}_v1 not on this machine: ledger_ready pre-check not run (the training job checks it)"
  fi
done
say "DONE (exit $rc)"
exit $rc
