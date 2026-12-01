#!/bin/bash
# NTU GaaS login node, 12-01 (Opus; plan v23 part 5 automation item 2, user step 1). Tops every lane up to FOUR follower
# slot jobs behind the job that trains now, so no GPU waits for a human. Idempotent: a slot that already has a job file
# (used before: running, held or finished) is never submitted again; new followers chain (afterany) behind the LAST live
# job of the lane; a lane never holds more than one GPU. Lists: scripts/gaas/slots.txt (read when each job starts).
#   cd ~/mwam/FastWAM-memory2 && git pull -q --ff-only origin memory2 && bash scripts/gaas/submit_v23.sh
# DRY=1: print what would be submitted, submit nothing. Log: ~/mwam/logs/SUBMIT_V23_<time>.txt
set -u
W=$HOME/mwam
R=$W/FastWAM-memory2
SD=$W/slots
WANT=${WANT:-4}
mkdir -p $W/logs $SD
LOG=$W/logs/SUBMIT_V23_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
say() { echo "[v23] $(date '+%F %T') $*"; }
cd $R
ME=$(id -un)
say "code $(git log --oneline -1 | cut -c1-70); home $(df -h $HOME | tail -n 1 | awk '{print $4}') free; DRY=${DRY:-0}"
grep -q '^joint4p |' scripts/gaas/gaas_queue.txt && grep -q '^A15[[:space:]]*|' scripts/gaas/slots.txt \
  || { say "gaas_queue.txt / slots.txt are not the plan v23 ones (git pull): stop"; exit 1; }
live() { [ -n "$1" ] && qstat "$1" > /dev/null 2>&1; }
jstate() { qstat -f "$1" 2>/dev/null | awk -F' = ' '/job_state/{print $2}'; }
listed() { grep -q "^$1[[:space:]]*|" scripts/gaas/slots.txt; }
qstat -u "$ME" -w 2>/dev/null | tail -n +4
total_new=0
for lane in "D D8 D9 D10 D11 D12 D13 D14 D15 D16 D17 D18 D19 D20 D21 D22 D23" \
            "A A8 A9 A10 A11 A12 A13 A14 A15 A16 A17 A18 A19 A20 A21 A22 A23" \
            "B B8 B9 B10 B11 B12 B13 B14 B15 B16 B17 B18 B19 B20 B21 B22 B23" \
            "C C6 C7 C8 C9 C10 C11 C12 C13 C14 C15 C16 C17 C18 C19 C20 C21"; do
  set -- $lane; L=$1; shift
  last=""; lastslot=""; running=0; waiting=0
  for s in "$@"; do
    j=$(cat $SD/$s.job 2>/dev/null)
    if live "$j"; then
      last=$j; lastslot=$s
      case "$(jstate $j)" in R) running=$((running + 1));; *) waiting=$((waiting + 1));; esac
    fi
  done
  say "lane $L: running $running, followers waiting $waiting, last live ${lastslot:-none} ${last:-}"
  if [ -z "$last" ]; then say "lane $L: no live job (its GPU is free or the lane ended): not topped up here, tell Opus"; continue; fi
  need=$((WANT - waiting)); [ $need -le 0 ] && continue
  for s in "$@"; do
    [ $need -le 0 ] && break
    [ -f $SD/$s.job ] && continue                     # used before: never again
    listed $s || { say "lane $L: slot $s has no list in slots.txt: stop this lane"; break; }
    if [ "${DRY:-0}" = 1 ]; then say "DRY slot $s would follow ${last%%.*}"; last="DRY_$s"; need=$((need - 1)); continue; fi
    j=$(cd $W && qsub -W depend=afterany:$last -l walltime=96:00:00 -v RUN=@$s,WALL_H=96 $R/scripts/gaas/gaas_run.pbs) \
      || { say "slot $s: qsub FAILED"; break; }
    echo "$j" > $SD/$s.job
    say "slot $s: job $j, starts when ${last%%.*} ends"
    last=$j; need=$((need - 1)); total_new=$((total_new + 1))
  done
done
say "submitted $total_new new follower jobs"
for j in $(qselect -u "$ME" 2>/dev/null); do
  printf '  %-12s %-3s %s\n' "${j%%.*}" "$(jstate $j)" "$(qstat -f $j | tr -d '\n\t' | grep -o 'RUN=[^,]*' | head -1)"
done
