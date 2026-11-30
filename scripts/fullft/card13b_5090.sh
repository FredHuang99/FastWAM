#!/usr/bin/env bash
# mwam5090, 11-26 02:10 (Opus, unattended round 3). Plan v20 card 13b = supplement 3 (P1, descriptive only): the train /
# held-out split probe that findsame_split_5090.sh ran on obs_pose (FINDSAME_SPLIT, 11-24), now on the three-frame model
# obs_ar e30 and the no-history model obs_none e30, both windows (wait = before the arm moves, onset = the start of the
# reach). Question: is "memorising the training scenes" general on observe_and_pickup, not a product of the pose head?
# Reading (plan v20 3.3, descriptive): per model and split, (swap - true) / true of the action loss (2 % line, obs_probe's
# rule) and the action loss itself, train demos against held-out demos. The val_action curves of supplement 3 live in
# the H200s' training logs (not on this machine): not part of this script.
# Read-only; fetches the two exports from the relay if they are not here (sha256 checked); one GPU ($GPU from q5090.sh).
#   q5090.txt line: card13b | gpu | - | bash scripts/fullft/card13b_5090.sh
# 11-26 08:10: RUNS / TAG (default obs_ar obs_none / e30) also serve card 8's early look (plan v20 card 8: "on held-out
# generated demos the frame-0 swap at the onset (>= 2 % = frame 0 is used)"): RUNS=obs_s200 TAG=e10 ...
# Own log: outputs/fullft/CARD13B_5090_<time>.txt
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
LOG=$F/CARD13B_5090_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; echo "[13b] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
export PYTHONPATH=$R/src PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G=${GPU:-${PF_GPUS:-1}}
echo "[13b] $(date '+%F %T') start; checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU $G"
TAG=${TAG:-e30}
FAIL=0     # 11-27 21:30: a failed probe part makes the script fail (09:57 a GPU loss mid-run still ended "exit code 0")
for RUN in ${RUNS:-obs_ar obs_none}; do
  RUN=$RUN TAG=$TAG POLL=60 bash scripts/fullft/export_fetch.sh || { echo "[13b] ${RUN}_$TAG: fetch failed"; exit 1; }
  CK=$F/exports/${RUN}_$TAG/export_$TAG.pt
  # 11-30 16:33 (Opus): SPLITS (default "val train", unchanged). GPU1 fell off the bus three times in a row 2-7 min
  # into this script, each time in the train half (11-27 09:57 obs_s800 e10, 11-30 00:41 obs_s1600 e5, 11-30 14:56
  # obs_cf800 e5); q5090.txt now runs the held-out half alone (SPLITS=val) and the train half only under a power cap.
  for S in ${SPLITS:-val train}; do
    n=6; [ $S = val ] && n=20
    for W in wait onset; do
      echo "[13b] $(date '+%F %T') ${RUN}_$TAG split $S window $W"
      CUDA_VISIBLE_DEVICES=$G /opt/mwam/bin/python scripts/fullft/obs_probe.py --export $CK --window $W --split $S --choice $n \
        2>&1 | grep -v "Warning\|warn(\|^  [0-9]*/[0-9]*$"
      rc=${PIPESTATUS[0]}; [ "$rc" = 0 ] || { echo "[13b] ${RUN}_$TAG split $S window $W: probe FAILED (exit code $rc)"; FAIL=1; }
    done
  done
done
echo "[13b] $(date '+%F %T') CARD 13B done"
exit $FAIL
