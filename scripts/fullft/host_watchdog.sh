#!/usr/bin/env bash
# HOST side, 12-07 (Opus; plan v24b part 5 section 5.1 "兜底", user item "geng", approved 12-07 01:03). Watches one of
# our containers every 10 minutes: GPUs readable on the host but not inside the container ("Failed to initialize
# NVML: Unknown Error") at two checks in a row -> runs that machine's existing restart script, read from inside the
# container (docker exec still works when NVML does not):
#   a40   scripts/memory_v2/jobs/a40_restart.sh (evaluations resume, finished episodes are skipped)
#   h100 / h200o  scripts/fullft/container_restart.sh (it refuses, and only logs, while one of our trainings, export
#         uploads or cache fetches runs: a running trainer keeps its GPUs)
# Never starts a stopped container (that may be on purpose), never touches anything else. After a restart that did not
# bring the GPUs back, waits 2 hours before trying again (a host GPU that needs a reset is the admin's). One line per
# check in ~/mwam_watchdog_<M>.log; one watchdog per machine (pid file).
#   docker exec <C> cat /workspace/FastWAM-memory2/scripts/fullft/host_watchdog.sh > ~/host_watchdog.sh
#   C=<container> M=<a40|h100|h200o> nohup setsid bash ~/host_watchdog.sh loop > /dev/null 2>&1 < /dev/null &
#   C=<container> M=<a40|h100|h200o> bash ~/host_watchdog.sh status | stop
set -u
C=${C:?container name}
M=${M:?machine: a40, h100 or h200o}
R=/workspace/FastWAM-memory2
LOG=$HOME/mwam_watchdog_$M.log
PIDF=$HOME/mwam_watchdog_$M.pid
EVERY=${EVERY:-600}
say() { echo "[watch] $(TZ=Asia/Shanghai date '+%F %T') $*" >> $LOG; }
running() { [ -f $PIDF ] && kill -0 "$(cat $PIDF)" 2>/dev/null && grep -q host_watchdog /proc/$(cat $PIDF)/cmdline 2>/dev/null; }
case $M in
  a40)   SCRIPT=scripts/memory_v2/jobs/a40_restart.sh; ENV="";;
  h100|h200o) SCRIPT=scripts/fullft/container_restart.sh; ENV="C=$C M=$M";;
  *) echo "M must be a40, h100 or h200o"; exit 2;;
esac

case "${1:-loop}" in
  status)
    running && echo "[watch] running (pid $(cat $PIDF)), every $((EVERY / 60)) min; log $LOG" || echo "[watch] NOT running; log $LOG"
    tail -n 5 $LOG 2>/dev/null; exit 0;;
  stop)
    running && kill "$(cat $PIDF)" && echo "[watch] stopped" || echo "[watch] was not running"; exit 0;;
  loop) ;;
  *) echo "usage: loop | status | stop"; exit 2;;
esac
running && { echo "[watch] already running (pid $(cat $PIDF))"; exit 0; }
echo $$ > $PIDF
say "started: container $C, machine $M, every $((EVERY / 60)) min, restart script $SCRIPT (pid $$)"
bad=0; hold_until=0
while true; do
  now=$(date +%s)
  host=$(nvidia-smi -L 2>/dev/null | grep -c '^GPU ')
  state=$(docker inspect $C --format '{{.State.Status}}' 2>/dev/null || echo missing)
  if [ "$state" != running ]; then
    say "container $state (not started by this watchdog); host GPUs $host"; bad=0
  elif [ "${host:-0}" -lt 1 ]; then
    say "host nvidia-smi lists no GPU: the host needs attention (nothing done)"; bad=0
  else
    inside=$(docker exec $C bash -c "nvidia-smi -L 2>/dev/null | grep -c '^GPU '" 2>/dev/null)
    if [ "${inside:-0}" -ge 1 ]; then
      [ $bad -gt 0 ] && say "ok again without a restart"
      bad=0; say "ok: host $host GPUs, inside $inside"
    else
      bad=$((bad + 1)); say "inside sees no GPU (host $host), check $bad of 2"
      if [ $bad -ge 2 ] && [ $now -lt $hold_until ]; then
        say "a restart failed less than 2 h ago: waiting until $(TZ=Asia/Shanghai date -d @$hold_until '+%H:%M')"
      elif [ $bad -ge 2 ]; then
        say "running $SCRIPT (output in $LOG.restart)"
        body=$(docker exec $C cat $R/$SCRIPT 2>/dev/null)
        if [ -z "$body" ]; then say "could not read $SCRIPT from inside $C"; else
          env $ENV bash -c "$body" >> $LOG.restart 2>&1; rc=$?
          inside=$(docker exec $C bash -c "nvidia-smi -L 2>/dev/null | grep -c '^GPU '" 2>/dev/null)
          if [ "${inside:-0}" -ge 1 ]; then say "restart done (exit $rc): inside $inside GPUs"; bad=0
          else say "restart exit $rc, inside still no GPU: next try after 2 h"; hold_until=$((now + 7200)); fi
        fi
      fi
    fi
  fi
  sleep $EVERY
done
