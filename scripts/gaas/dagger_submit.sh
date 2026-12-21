#!/usr/bin/env bash
# 12-21 20:2x (Opus): submits the † run (robomme16_dagger, scripts/gaas/gaas_queue.txt) as ONE 4-GPU job, once, from a
# compute node (the fetch job calls this at its start and in its loop; never run on the login node). Only when
# scripts/gaas/GO_robomme16_dagger exists (committed by Opus after H-25 reads RELEASED) and the run has neither a
# SUMMARY.json nor a job submitted before (outputs/fullft/robomme16_dagger/SUBMITTED). PBS starts it when 4 of the
# project's GPUs are free (X ends ~12-22 03:40). The job resubmits itself with 4 GPUs at walltime (GAAS_NG=4).
# Log: outputs/fullft/DAGGER_SUBMIT.log
set -u
W=$HOME/mwam; R=$W/FastWAM-memory2; F=$R/outputs/fullft; D=$F/robomme16_dagger
say() { echo "[dagger-submit] $(date '+%F %T') $*" | tee -a $F/DAGGER_SUBMIT.log; }
[ -f $R/scripts/gaas/GO_robomme16_dagger ] || exit 0
[ -f $D/SUMMARY.json ] && exit 0
[ -f $D/SUBMITTED ] && exit 0
command -v qsub > /dev/null || { say "no qsub here"; exit 0; }
mkdir -p $D
if J=$(cd $W && qsub -l select=1:ncpus=48:ngpus=4:mem=900gb -l walltime=96:00:00 -v RUN=robomme16_dagger,GAAS_NG=4 $R/scripts/gaas/gaas_run.pbs 2>&1); then
  echo "$J $(date '+%F %T')" > $D/SUBMITTED; say "submitted $J (4 GPUs, 48 cores, 900 GB)"
else
  say "qsub failed: $J"
fi
