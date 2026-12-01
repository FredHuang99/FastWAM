#!/usr/bin/env bash
# H100 container (mwam-h100n), 12-01 (Opus; plan v23 card 38, side process; registered in h100_queue.txt above
# rearr_pw_h100_wa19). One per weight-averaging run (RUN=rearr_pw_h100_waNN), started by export_watch.sh for *_waNN runs
# (so it starts with the run, from the current code). CPU only, no GPU.
#   for K = 21..30: wait for export_eK.pt (the trainer writes it atomically) -> avg_fold.py fold (fp32 sums AVG10 /
#   AVG3, each with its epoch list) -> once avg_fold.py folded says so, delete export_eK.pt for K < 30 (e30 stays: the
#   raw arm, relayed by export_watch.sh) -> after e30: avg_fold.py finish -> export_avg10.pt / export_avg3.pt (exact
#   counts 10 / 3, else AVG_INVALID.json and nothing is relayed) -> export_relay.sh TAG=avg10 / avg3 (relay
#   exports/<run>_avg10/export_avg10.pt + .sha256, as every export) -> sums removed after both are listed on the relay.
#   The run ends without an export (SUMMARY.json, export missing) -> AVG_INVALID.json, stop.
#   RUN=rearr_pw_h100_wa19 bash scripts/fullft/avg_side.sh        (own log outputs/fullft/AVG_SIDE_<run>_<time>.txt)
set -u
R=${R:-/workspace/FastWAM-memory2}
OUT=$R/outputs/fullft
RUN=${RUN:?RUN=rearr_pw_h100_waNN}; POLL=${POLL:-300}
D=$OUT/$RUN
mkdir -p $D
LOG=$OUT/AVG_SIDE_${RUN}_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
LOCK=$D/.avg_side.lock
if ! mkdir $LOCK 2>/dev/null; then
  p=$(cat $LOCK/pid 2>/dev/null); kill -0 "$p" 2>/dev/null && { echo "[avgside] already running (pid $p)"; exit 0; }
  rm -rf $LOCK; mkdir $LOCK
fi
echo $$ > $LOCK/pid
trap 'rc=$?; rm -rf $LOCK; echo "[avgside] $(date "+%F %T") finished, exit code $rc; log $LOG"' EXIT
cd $R
PY=${PY:-/opt/mwam/bin/python}
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=$PY
say() { echo "[avgside] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "run $RUN; checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60)"
if [ -f $D/.relayed_avg10 ] && [ -f $D/.relayed_avg3 ]; then say "already done (avg10 / avg3 on the relay)"; exit 0; fi
if [ -f $D/export_avg10.pt ] && [ -f $D/export_avg3.pt ]; then say "averaged files here already: relay only"; else
for K in 21 22 23 24 25 26 27 28 29 30; do
  if PYTHONPATH=src $PY scripts/fullft/avg_fold.py folded --run-dir $D --epoch $K; then
    say "e$K already folded"
  else
    until [ -f $D/export_e$K.pt ]; do
      if [ -f $D/SUMMARY.json ] || [ -f $D/QUEUE_FAILED ]; then
        [ -f $D/export_e$K.pt ] && break
        echo "{\"why\": \"the run ended without export_e$K.pt; no averaged file\"}" > $D/AVG_INVALID.json
        say "INVALID: the run ended without export_e$K.pt"; exit 1
      fi
      sleep $POLL
    done
    until PYTHONPATH=src $PY scripts/fullft/avg_fold.py fold --run-dir $D --epoch $K --min-free-gb ${MIN_FREE_GB:-40}; do
      rc=$?; [ $rc = 3 ] || { say "fold e$K failed (exit $rc): stop"; exit 1; }
      sleep ${RETRY:-600}
    done
  fi
  if [ $K -lt 30 ] && [ -f $D/export_e$K.pt ]; then
    PYTHONPATH=src $PY scripts/fullft/avg_fold.py folded --run-dir $D --epoch $K && rm -f $D/export_e$K.pt && say "e$K folded: export_e$K.pt removed"
  fi
done
until PYTHONPATH=src $PY scripts/fullft/avg_fold.py finish --run-dir $D --min-free-gb ${MIN_FREE_GB:-40}; do
  rc=$?; [ $rc = 3 ] || { say "finish failed or INVALID (exit $rc; AVG_INVALID.json?): stop"; exit 1; }
  sleep ${RETRY:-600}
done
fi
ok=1
for TAG in avg10 avg3; do
  M=$D/.relayed_$TAG
  [ -f $M ] && continue
  for try in 1 2 3; do
    RUN=$RUN TAG=$TAG bash scripts/fullft/export_relay.sh > /dev/null 2>&1
    L=$($HFPY scripts/memory_v2/migrate/relay.py ls --prefix exports/${RUN}_$TAG --repo hhyfred/memwam-fullft 2>/dev/null)
    if echo "$L" | grep -q "^export_$TAG.pt " && echo "$L" | grep -q "^export_$TAG.pt.sha256 "; then touch $M; say "$TAG relayed"; break; fi
    sleep ${RETRY:-600}
  done
  [ -f $M ] || { say "$TAG NOT relayed after 3 tries"; ok=0; }
done
[ $ok = 1 ] && rm -f $D/AVG10_SUM.pt $D/AVG3_SUM.pt && say "DONE: avg10 / avg3 on the relay; sums removed"
