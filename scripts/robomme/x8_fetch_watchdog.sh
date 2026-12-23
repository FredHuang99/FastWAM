#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-24 01:4x (Opus): stop a stalled relay download. 12-23 22:54 the e3 export download
# (robomme_8x_fetch.sh -> export_fetch.sh -> relay.py get) printed nothing for 2.5 h; every H-33 lane waited on its lock
# with all 8 GPUs idle, and the autopilot could start no rescue job (8 jobs running). Called each round by
# results_push.sh (x8 only; it runs from the checkout, so this needs no restart).
# Touches ONLY containers of the image mwam-policy whose process list has "relay.py get" running for more than LIMIT s
# (default 7200; a normal 12 GB fetch takes 6-24 min): docker stop. The fetch then fails, the lane says so, the next lane
# takes the lock and fetches again (x8_lane.sh retries failed evaluations at its end). Nothing else is stopped or deleted.
# Log: ~/mwam/q8x/FETCH_WATCHDOG.log
set -u
LIMIT=${FETCH_WATCHDOG_LIMIT:-7200}
LOG=$HOME/mwam/q8x/FETCH_WATCHDOG.log
mkdir -p $(dirname $LOG)
command -v docker > /dev/null || exit 0
docker ps --filter ancestor=mwam-policy:latest --format '{{.ID}} {{.Names}}' 2>/dev/null | while read -r id name; do
  et=$(docker top "$id" -eo pid,etimes,args 2>/dev/null | awk '/relay\.py get/ {print $2; exit}')
  case "$et" in ''|*[!0-9]*) continue;; esac
  if [ "$et" -gt "$LIMIT" ]; then
    echo "[fetch-watchdog] $(date '+%F %T') $name ($id): relay.py get running ${et} s > ${LIMIT} s: docker stop" >> $LOG
    docker stop -t 20 "$id" >> $LOG 2>&1
  fi
done
exit 0
