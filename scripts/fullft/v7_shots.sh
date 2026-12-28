#!/usr/bin/env bash
# v7 figure request (12-28, Opus; project_docs/claude/MemWAM_Fig1_OpusRequest_v7_20261226.md, user 12-28 13:42
# "v7我同意你去执行"): replay the demos V7_PICK.json picked, through `online gen` (the benchmark's own expert, seed by
# seed, the same render environment as the evaluations) with gen_demos.py's capture hook: every saved frame also as a
# 1280 x 960 PNG from a camera with the head camera's pose / fovy / near / far. No model runs. Then v7_describe.py.
#   official picks    online gen --tasks <task> --gen-seeds <the official seeds>        (one call per task)
#   B1 groups         online gen --tasks observe_and_pickup --gen-seeds <seeds> --gen-target K, K = 0..4
# Resumable (a finished call leaves .done). GPU: the queue's ($CUDA_VISIBLE_DEVICES). Own log outputs/fullft/V7_SHOTS_<time>.txt
set -u
R=${R:-/workspace/FastWAM-memory2}
F=$R/outputs/fullft
V=$R/outputs/memory_v2/v7shots${V7_TAG:+_$V7_TAG}       # V7_TAG=r2 -> a separate run folder
mkdir -p $V/capture $V/gen
LOG=$F/V7_SHOTS_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
cd $R
export PYTHONPATH=$R/src MWAM_CAPTURE_DIR=$V/capture
PY=${PY:-/opt/mwam/bin/python}
say() { echo "[v7-shots] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU ${CUDA_VISIBLE_DEVICES:-?}"
[ -f $F/V7_PICK.json ] || { say "no outputs/fullft/V7_PICK.json (A40-v7-pick-check first)"; exit 1; }
$PY - $F/V7_PICK.json > $V/plan.tsv <<'PYEOF'
import json, sys
from collections import OrderedDict
p = json.load(open(sys.argv[1]))
by = OrderedDict()
for x in p.get("picks", []):
    if x.get("seed") is not None:
        by.setdefault(x["task"], []).append(int(x["seed"]))
for t, s in by.items():
    print(f"{t}\t{' '.join(map(str, s))}\t-1")
cf = [int(c["seed"]) for c in p.get("cf_picks", [])]
if cf:
    for k in range(5):
        print(f"observe_and_pickup\t{' '.join(map(str, cf))}\t{k}")
PYEOF
say "plan:"; cat $V/plan.tsv
FAIL=0
while IFS=$'\t' read -r task seeds target; do
  [ -n "$task" ] || continue
  if [ "$target" = "-1" ]; then out=$V/gen/$task; extra=(); unset MWAM_CAPTURE_TARGET
  else out=$V/gen/${task}_t$target; extra=(--gen-target $target); export MWAM_CAPTURE_TARGET=$target; fi
  if [ -f $out/.done ]; then say "$task target $target: done before, skipped"; continue; fi
  say "$task seeds [$seeds] target $target -> $out"
  if $PY -m fastwam.memory_v2.online gen --tasks $task --gen-seeds $seeds --output $out "${extra[@]}" < /dev/null; then
    date > $out/.done; say "$task target $target: ok"
  else
    FAIL=1; say "$task target $target: gen FAILED (the rest continues)"
  fi
done < $V/plan.tsv
unset MWAM_CAPTURE_TARGET
V7_DIR=$V $PY scripts/fullft/v7_describe.py || FAIL=1
say "PNG count: $(find $V/capture -name '*.png' | wc -l); disk $(du -sh $V | cut -f1)"
say "finished, FAIL=$FAIL"
exit $FAIL
