#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-24 (Opus): stop a relay download that has STOPPED MOVING. Called each round by
# results_push.sh (x8 only; it runs from the checkout, so this needs no restart).
# History: 12-23 22:54 the e3 download printed nothing for 2.5 h while all lanes waited; 01:3x I took it for a hang
# (first version: stop after 2 h of age). It was only slow: it finished by itself at 01:28:40 after 9,269 s (e1 1,045 s,
# e2 1,419 s). So age alone must never stop a download. 02:5x second version, stops only on NO PROGRESS:
#   a container of the image mwam-policy whose process list has "relay.py get --prefix exports/<RUN>_<TAG>" running for
#   more than LIMIT s (default 3600) AND whose download folder (exports/<RUN>_<TAG>, the partial file lives in
#   .relay_tmp inside it) has not grown for STALL_MIN minutes (default 40; this script runs about every 30 min, so a
#   stop needs two looks at least 40 min apart with the same size): docker stop. Nothing else is stopped or deleted.
# A stopped fetch fails, the lane says so, the next lane takes the lock and fetches again; hf_hub_download resumes the
# partial file. Since 12-24 each download attempt also has its own cap (export_fetch.sh GET_TIMEOUT, 4500 s here; the
# next attempt resumes), so this is a backstop. State: ~/mwam/q8x/fetch_watch/<container>; log: ~/mwam/q8x/FETCH_WATCHDOG.log
set -u
LIMIT=${FETCH_WATCHDOG_LIMIT:-3600}
STALL_MIN=${FETCH_WATCHDOG_STALL_MIN:-40}
R=${R:-$HOME/mwam/FastWAM-memory2}
LOG=$HOME/mwam/q8x/FETCH_WATCHDOG.log
ST=$HOME/mwam/q8x/fetch_watch
mkdir -p $ST
command -v docker > /dev/null || exit 0
now=$(date +%s)
docker ps --filter ancestor=mwam-policy:latest --format '{{.ID}} {{.Names}}' 2>/dev/null | while read -r id name; do
  line=$(docker top "$id" -eo pid,etimes,args 2>/dev/null | grep -m1 'relay\.py get')
  [ -n "$line" ] || { rm -f $ST/$id; continue; }
  et=$(echo "$line" | awk '{print $2}')
  pre=$(echo "$line" | grep -o -- '--prefix [^ ]*' | awk '{print $2}')
  case "$et" in ''|*[!0-9]*) continue;; esac
  [ -n "$pre" ] || continue
  size=$(du -sb "$R/outputs/fullft/$pre" 2>/dev/null | awk '{print $1}'); size=${size:-0}
  if [ -f $ST/$id ]; then read -r old_size old_t < $ST/$id; else old_size=-1; old_t=$now; fi
  if [ "$size" != "$old_size" ]; then echo "$size $now" > $ST/$id; continue; fi   # moved since the last look: reset
  idle_min=$(( (now - old_t) / 60 ))
  if [ "$et" -gt "$LIMIT" ] && [ "$idle_min" -ge "$STALL_MIN" ]; then
    echo "[fetch-watchdog] $(date '+%F %T') $name ($id): $pre stuck at $size bytes for $idle_min min (relay.py get ${et} s): docker stop" >> $LOG
    docker stop -t 20 "$id" >> $LOG 2>&1
    rm -f $ST/$id
  fi
done
# forget containers that are gone
for f in $ST/*; do [ -e "$f" ] || continue; docker ps -q --no-trunc 2>/dev/null | grep -q "^$(basename $f)" || rm -f "$f"; done
exit 0
