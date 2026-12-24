#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-23 20:4x (Opus; D-1223-1 / D-1223-2, user 20:15 approved): one "lane" = one GPU running
# a list of RoboMME evaluations one after another. The autopilot starts at most one job per 10-min round, so 64 + 144
# one-task jobs would spend ~35 h just starting; 8 lanes start in ~80 min and then keep their GPU busy.
#   bash scripts/robomme/x8_lane.sh <GPU> <list>
#   list (scripts/robomme/x8_lanes/*.txt): one evaluation per line, "RUN TAG TASK DATASET SEED LABEL" ('#' = comment);
#     TAG @CHOSEN = the H-33 choice made on this machine (x8_h33.sh chosen; the lane waits for it); SEED - = none.
# A missing export is fetched first (robomme_8x_fetch.sh: waits until it is on the relay, sha256 checked), one lane per
# export (a lock); ~/mwam/q8x/ok/<RUN>_<TAG>.ok marks a finished fetch. Each evaluation is robomme_8x_eval.sh pinned to
# this GPU (PIN_GPU) with the seed in MWAM_INFER_SEED; it resumes the episodes still missing, so a run already complete
# returns at once. A failed evaluation is retried once at the end. Exit code = the number still failed (0 = all done).
set -u
cd $HOME/mwam/FastWAM-memory2 || exit 1
G=${1:?GPU}; LIST=${2:?list}
ROOT=scripts/robomme/eval_roots/robomme16_lite
OK=$HOME/mwam/q8x/ok; mkdir -p $OK
say() { echo "[x8-lane g$G] $(date '+%F %T') $*"; }

run_one() {   # RUN TAG TASK DATASET SEED LABEL [SENS]  (12-24: optional 7th field = MWAM_SENS, the sensitivity change)
  local run=$1 tag=$2 task=$3 ds=$4 seed=$5 label=$6 sens=${7:-} ck rc
  if [ "$tag" = @CHOSEN ]; then
    until tag=$(bash scripts/robomme/x8_h33.sh chosen); do say "$label waits for the H-33 choice"; sleep 900; done
  fi
  ck=outputs/fullft/exports/${run}_${tag}/export_${tag}.pt
  if [ ! -f $OK/${run}_${tag}.ok ]; then
    (
      flock 8
      [ -f $OK/${run}_${tag}.ok ] && exit 0
      say "fetch ${run} ${tag}"
      bash scripts/robomme/robomme_8x_fetch.sh export $run $tag < /dev/null && [ -f $ck ] && touch $OK/${run}_${tag}.ok
    ) 8> $HOME/mwam/q8x/fetch_${run}_${tag}.lock
    [ -f $OK/${run}_${tag}.ok ] || { say "FAILED: export ${run} ${tag} not fetched"; return 1; }
  fi
  say "start $label ($run $tag $task $ds seed $seed)"
  if [ "$seed" = - ]; then
    PIN_GPU=$G CK=$ck ROOT=$ROOT TASK=$task DATASET=$ds LABEL=$label bash scripts/robomme/robomme_8x_eval.sh < /dev/null
  else
    PIN_GPU=$G MWAM_INFER_SEED=$seed MWAM_SENS=$sens CK=$ck ROOT=$ROOT TASK=$task DATASET=$ds LABEL=$label \
      bash scripts/robomme/robomme_8x_eval.sh < /dev/null
  fi
  rc=$?
  say "end $label rc $rc"
  return $rc
}

failed=()
while read -r run tag task ds seed label sens <&3; do
  case "$run" in ''|\#*) continue;; esac
  run_one $run $tag $task $ds $seed $label $sens || failed+=("$run $tag $task $ds $seed $label $sens")
done 3< $LIST
left=0
for f in "${failed[@]+"${failed[@]}"}"; do
  say "retry: $f"
  run_one $f || left=$((left + 1))
done
say "lane done: ${#failed[@]} failed once, $left still failed"
exit $left
