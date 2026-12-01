#!/usr/bin/env bash
# mwam2 (old H200), 12-01 (Opus; plan v23 card 42): queue-line condition of smoke_joint9 / joint9 (exit 0 = runnable).
#   1 h200o_v22_ready.sh GO_joint9_h200o joint9: the nine events files events_<task>_v3c.json from the relay
#     (diag/<task>_v3c) and the dense caches of data.roots (cache_ready.sh: verified copy or the cache relay, sha256)
#   2 per events file, the check every arprop run gets on the new H200 (gaas_run.pbs): ledger_ready.py against this
#     machine's cache of its task, with that task's record size (history.entries_by_task: blocks_ranking_try 69, the
#     others event_max 32) and deviation 44's --check3 subset for cover / rearrange -> marker READY_joint9_<file stem>_n<record size>
#   Cheap once every marker exists; otherwise at most one attempt per 30 min. CPU only (no GPU visible to the checks).
#   GO file: scripts/fullft/GO_joint9_h200o (user 12-01 16:08, item C of plan v23 1.12: the trial on the old H200);
#   removing it takes card 42 off this machine (the new H200 has no go file for joint9 until check 25 is done).
# Log: outputs/fullft/JOINT9_READY.log
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
[ -f scripts/fullft/GO_joint9_h200o ] || exit 1
LINE=$(grep "^joint9 |" scripts/fullft/h200_queue.txt | head -n 1)
[ -n "$LINE" ] || exit 1
SETS=$(echo "$LINE" | cut -d'|' -f2)
EVS=$(echo "$SETS" | grep -o 'data.events=\[[^]]*\]' | sed 's/data.events=\[//; s/\]//' | tr ',' ' ')
EMX=$(echo " $SETS " | grep -o ' history.event_max=[0-9]*' | cut -d= -f2); EMX=${EMX:-32}
BYT=$(echo " $SETS " | grep -o ' history.entries_by_task=\[[^]]*\]' | sed 's/.*=\[//; s/\]//' | tr ',' ' ')
capof() { local t=${1#events_}; t=${t%_v3c}; local c=$EMX x; for x in $BYT; do [ "${x%:*}" = "$t" ] && c=${x##*:}; done; echo $c; }
# 12-01 19:4x: the marker names the record size it was checked with (READY_joint9_<stem>_n<cap>), so a changed
# history.entries_by_task on the joint9 line re-runs the check for that file instead of reusing an old marker
all=1
for ev in $EVS; do STEM=$(basename $ev .json); [ -f $F/READY_joint9_${STEM}_n$(capof $STEM) ] || all=0; done
[ $all = 1 ] && bash scripts/fullft/h200o_v22_ready.sh GO_joint9_h200o joint9 && exit 0
T=$F/JOINT9_READY_TRIED
if [ -f $T ] && [ $(( $(date +%s) - $(stat -c %Y $T) )) -lt 1800 ]; then exit 1; fi
touch $T
exec >> $F/JOINT9_READY.log 2>&1
say() { echo "[joint9-ready] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "attempt; $(df -h $R/outputs | tail -n 1 | awk '{print $4}') free"
rm -f $F/H200O_V22_READY_TRIED_joint9                      # this script throttles; let the fetch run now
bash scripts/fullft/h200o_v22_ready.sh GO_joint9_h200o joint9 || { say "events / caches not all here yet (H200O_V22_READY.log, CACHE_READY.log)"; exit 1; }
ok=1
for ev in $EVS; do
  E=$R/${ev#/workspace/FastWAM-memory2/}; STEM=$(basename $E .json); T_=${STEM#events_}; T_=${T_%_v3c}
  cap=$(capof $STEM)
  [ -f $F/READY_joint9_${STEM}_n$cap ] && continue
  c3=""; case "$T_" in cover_blocks|rearrange_blocks) c3="--check3 subset";; esac
  say "$STEM: ledger_ready.py --tasks $T_ --event-max $cap $c3"
  PYTHONPATH=src CUDA_VISIBLE_DEVICES= /opt/mwam/bin/python scripts/fullft/ledger_ready.py --variant arprop --tasks $T_ \
    --events $E --event-max $cap $c3 --marker READY_joint9_${STEM}_n$cap --skip-tests 2>&1 | grep -v '^\.\+$' | tail -n 6
  [ -f $F/READY_joint9_${STEM}_n$cap ] || { say "$STEM: NOT READY (above)"; ok=0; }
done
[ $ok = 1 ] && { say "READY (all nine files checked)"; exit 0; }
exit 1
