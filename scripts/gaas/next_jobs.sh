#!/usr/bin/env bash
# 12-22 00:1x (Opus; user 00:06 after submitting the dagger run by hand: "以后把这种事情都搞成自动化"). Submits the new
# H200's runs listed in scripts/gaas/autosubmit.txt once their condition holds -- from a compute node, never the login
# node -- so no run waits for the user to qsub it. Called at the start and at the end of every gaas_run.pbs job (its
# EXIT trap: success, failure, or the walltime resubmission) and by the keeper job (keeper.pbs).
#   scripts/gaas/autosubmit.txt: lines "run | gpus | condition" (condition "-" = none; a shell test in the repo root).
#   One job per run, once: outputs/fullft/<run>/SUBMITTED (job id, time) is written on qsub; a run that has
#   SUMMARY.json or SUBMITTED is skipped (rm SUBMITTED to submit it again). N GPUs -> 12 N cores, 225 N GB (GAAS_NG=N);
#   PBS starts it when the project's GPUs allow (4 at most).
#   The chain never dies quietly: when a listed run still waits on its condition and no other run of ours is submitted
#   and unfinished (so no job will call this at its end), a keeper job is queued to look again KEEP_MIN (60) min later
#   (1 GPU for about a minute; outputs/fullft/KEEPER_JOB; at most one keeper queued).
#   EXCLUDE=<run>: the calling job's own run (it is ending) does not count as "another run of ours".
# Log: outputs/fullft/NEXT_JOBS.log
set -u
W=$HOME/mwam; R=$W/FastWAM-memory2; F=$R/outputs/fullft; L=$R/scripts/gaas/autosubmit.txt
mkdir -p $F
say() { echo "[next-jobs] $(TZ=Asia/Shanghai date '+%F %T') ${PBS_JOBID:-nojob}: $*" | tee -a $F/NEXT_JOBS.log; }
command -v qsub > /dev/null || { say "no qsub on $(hostname)"; exit 0; }
git -C $R -c safe.directory='*' pull -q --ff-only origin memory2 > /dev/null 2>&1
[ -f $L ] || exit 0
now=$(date +%s); waiting=""
while IFS='|' read -r run g cond; do
  run=$(echo "$run" | xargs); g=$(echo "${g:-1}" | xargs); cond=$(echo "${cond:--}" | sed 's/^ *//; s/ *$//')
  [ -n "$run" ] || continue
  D=$F/$run
  { [ -f $D/SUMMARY.json ] || [ -f $D/SUBMITTED ]; } && continue
  if [ "$cond" != "-" ] && ! (cd $R && bash -c "$cond") > /dev/null 2>&1 < /dev/null; then waiting="$waiting $run"; continue; fi
  [[ "$g" =~ ^[1-4]$ ]] || { say "$run: gpus '$g' not 1-4: skipped"; continue; }
  mkdir -p $D
  if J=$(cd $W && qsub -l select=1:ncpus=$((12 * g)):ngpus=$g:mem=$((225 * g))gb -l walltime=96:00:00 \
           -v RUN=$run,GAAS_NG=$g $R/scripts/gaas/gaas_run.pbs 2>&1); then
    echo "$J $(TZ=Asia/Shanghai date '+%F %T')" > $D/SUBMITTED; say "submitted $run: $J ($g GPU)"
  else
    say "qsub failed for $run: $J"
  fi
done < <(grep -v '^[[:space:]]*#' $L)
[ -n "$waiting" ] || exit 0
# another run of ours that is submitted, unfinished and not failed after its submission (its job calls this at its end)
alive=""
for s in $F/*/SUBMITTED $F/*/GAAS_JOB; do
  [ -f "$s" ] || continue
  d=$(dirname $s); r=$(basename $d)
  [ "$r" = "${EXCLUDE:-}" ] && continue
  [ -f $d/SUMMARY.json ] && continue
  [ -f $d/GAAS_FAILED ] && [ $d/GAAS_FAILED -nt $s ] && continue
  [ $(( now - $(stat -c %Y $s) )) -lt $(( 100 * 3600 )) ] && alive="$alive $r"
done
if [ -n "$alive" ]; then say "waiting:$waiting; runs that will call this again:$(echo $alive | tr ' ' '\n' | sort -u | tr '\n' ' ')"; exit 0; fi
K=$F/KEEPER_JOB
if [ -f $K ] && [ "${KEEP:-0}" != 1 ] && [ $(( now - $(stat -c %Y $K) )) -lt $(( ${KEEP_MIN:-60} * 60 + 3 * 3600 )) ]; then
  say "waiting:$waiting; a keeper is queued ($(cat $K))"; exit 0
fi
at=$(TZ=Asia/Shanghai date -d "+${KEEP_MIN:-60} min" +%Y%m%d%H%M)
if J=$(cd $W && qsub -a $at $R/scripts/gaas/keeper.pbs 2>&1); then
  echo "$J start $at" > $K; say "waiting:$waiting; no other run of ours is queued: keeper $J at $at"
else
  say "waiting:$waiting; keeper qsub failed: $J"
fi
