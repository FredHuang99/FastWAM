#!/usr/bin/env bash
# A40 HOST (outside the containers). Keeps the resident RoboMME clients working without the user.
# 12-21 11:1x (Opus) v1: user 11:07 "以后重启容器……都可以自行处理，不要再麻烦我来手动处理" (12-20 23:39 -> 12-21 11:06
#   every A40 RoboMME episode failed with "vk::createInstanceUnique: ErrorIncompatibleDriver" until a docker restart).
# 12-21 11:3x v2: user 11:16 "这东西你能否自动化？" -- this script now
#   (1) updates itself: every round it reads scripts/robomme/a40_client_watchdog.sh from mwam-a40's checkout (A40
#       auto_pull keeps that current); a different copy that passes `bash -n` replaces this file and is exec'ed. So
#       after this version is started once, no change to the watchdog needs the user again.
#   (2) keeps the clients that scripts/robomme/a40_clients.txt lists ("<container> <port> <render GPU>" per line):
#       creates a missing one exactly as robomme_setup_a40.sh daemon does (robomme:582ab30, mwam-a40's network,
#       daemon code copied out of mwam-a40), starts a stopped one; containers named mwam_robomme_a40_* that the list
#       no longer has are stopped (not removed). More lines = more evaluations at once (robomme_eval_5090.sh takes
#       any free port of the list).
#   (3) restarts a client whose log of the last 10 min shows the renderer failing (vk::...Error, ErrorIncompatible
#       Driver, VK_ERROR_), and every client when mwam-a40 was restarted after it (they borrow its network).
#   Per client at most one restart per 20 min; after 3 restarts in 2 h it only logs (then a person looks).
# Log: ~/a40_client_watchdog.log, and a copy inside mwam-a40 at outputs/fullft/A40_CLIENT_WATCHDOG.log (snapshot).
# Start (once; replaces a running older watchdog):
#   pkill -f a40_client_watchdog.sh; docker exec mwam-a40 cat /workspace/FastWAM-memory2/scripts/robomme/a40_client_watchdog.sh > ~/a40_client_watchdog.sh && (nohup bash ~/a40_client_watchdog.sh > /dev/null 2>&1 &)
set -u
SELF=$HOME/a40_client_watchdog.sh
C=${C:-mwam-a40}
REPO=/workspace/FastWAM-memory2
IMG=robomme:582ab30
NOFILE=65536:65536
LOG=$HOME/a40_client_watchdog.log
IN=$REPO/outputs/fullft/A40_CLIENT_WATCHDOG.log
STATE=$HOME/.a40_client_watchdog.state           # "<container> <last restart> <restart times...>"
say() {
  local m="[a40-watchdog] $(date '+%F %T') $*"
  echo "$m" >> $LOG
  docker exec $C bash -c "echo '$m' >> $IN" > /dev/null 2>&1 || true
}
exec 9> $HOME/.a40_client_watchdog.lock
# 12-21 11:3x: wait for the lock (up to 7 min) instead of giving up: when the user replaced v1 with pkill, v1's
# `sleep 300` lived on as an orphan holding the lock, and v2 exited at once ("another watchdog is running").
flock -w 420 9 || { echo "another watchdog is running"; exit 0; }
say "up (pid $$, $(md5sum < $SELF | cut -c1-8)): $(docker exec $C cat $REPO/scripts/robomme/a40_clients.txt 2>/dev/null | grep -vc '^#') client(s) listed"
touch $STATE
started_at() { docker inspect -f '{{.State.StartedAt}}' $1 2>/dev/null | xargs -I{} date -d {} +%s 2>/dev/null || echo 0; }
hist_of() { awk -v c=$1 '$1 == c {for (i = 3; i <= NF; i++) printf "%s ", $i}' $STATE; }
last_of() { awk -v c=$1 '$1 == c {print $2}' $STATE | tail -n 1; }
note_restart() {   # container now
  local h; h=$(for t in $(hist_of $1); do [ $(($2 - t)) -lt 7200 ] && echo $t; done | tr '\n' ' ')
  grep -v "^$1 " $STATE > $STATE.tmp; echo "$1 $2 $h $2" >> $STATE.tmp; mv $STATE.tmp $STATE
}
restart_ok() {     # container now -> 0 if a restart is allowed now
  local last n; last=$(last_of $1); last=${last:-0}
  n=$(for t in $(hist_of $1); do [ $(($2 - t)) -lt 7200 ] && echo $t; done | wc -l)
  [ $n -ge 3 ] && { say "$1: 3 restarts in the last 2 h already: not restarting again (a person has to look)"; return 1; }
  [ $(($2 - last)) -lt 1200 ] && return 1
  return 0
}
create() {         # container port gpu
  mkdir -p $HOME/robomme_cl_a40/daemon
  docker cp $C:$REPO/scripts/robomme/robomme_daemon.py $HOME/robomme_cl_a40/daemon/robomme_daemon.py > /dev/null 2>&1 \
    || { say "$1: cannot copy robomme_daemon.py out of $C"; return 1; }
  docker run -d --name $1 --restart unless-stopped --ulimit nofile=$NOFILE --gpus "\"device=$3\"" --network container:$C \
    -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -e MWAM_RPC_KEY=mwam-robomme-resident \
    -v $HOME/robomme_cl_a40/daemon:/cl $IMG bash -c "uv run --no-sync python /cl/robomme_daemon.py --port $2" > /dev/null 2>&1 \
    && say "$1: created (port $2, render GPU $3)" || say "$1: docker run FAILED (port $2, GPU $3)"
}
while :; do
  # (1) self-update
  if docker exec $C cat $REPO/scripts/robomme/a40_client_watchdog.sh > $SELF.new 2> /dev/null && [ -s $SELF.new ] \
     && ! cmp -s $SELF.new $SELF && bash -n $SELF.new; then
    mv $SELF.new $SELF; say "updating to $(md5sum < $SELF | cut -c1-8) (the repo's copy changed)"
    exec 9>&-; exec bash $SELF
  fi
  rm -f $SELF.new
  # (2) + (3)
  RAW=$(docker exec $C cat $REPO/scripts/robomme/a40_clients.txt 2>/dev/null | grep -v '^#')
  # 12-29 14:5x: a line that is just PAUSED stops every client, the first one (mwam_robomme_a40) too, and keeps them
  # stopped (not removed; user 14:45: our compute work is over, leave the GPUs to his other work). Removing the line
  # brings them back on the next round (create / start as above).
  if echo "$RAW" | grep -qx 'PAUSED'; then
    for name in $(docker ps --format '{{.Names}}' | grep -E '^mwam_robomme_a40(_[0-9]+)?$'); do
      docker stop $name > /dev/null 2>&1 && say "$name: list says PAUSED: stopped" || say "$name: list says PAUSED: docker stop FAILED"
    done
    sleep 300 9>&-
    continue
  fi
  LIST=$(echo "$RAW" | awk 'NF >= 3')
  [ -n "$LIST" ] || LIST="mwam_robomme_a40 47613 $(docker inspect mwam_robomme_a40 --format '{{range .HostConfig.DeviceRequests}}{{range .DeviceIDs}}{{.}}{{end}}{{end}}' 2>/dev/null | tr -d '"')"
  now=$(date +%s)
  echo "$LIST" | while read -r name port gpu; do
    [ -n "$name" ] || continue
    if ! docker inspect $name > /dev/null 2>&1; then create $name $port $gpu; continue; fi
    why=""
    if [ "$(docker inspect -f '{{.State.Running}}' $name 2>/dev/null)" != "true" ]; then why="not running"
    elif docker logs --since 10m $name 2>&1 | grep -qE "vk::[A-Za-z]+.*Error|ErrorIncompatibleDriver|VK_ERROR_"; then
      why="renderer failing in the last 10 min of its log"
    elif [ "$(started_at $C)" -gt "$(started_at $name)" ]; then why="$C was restarted after it"
    fi
    [ -n "$why" ] || continue
    restart_ok $name $now || continue
    if docker restart $name > /dev/null 2>&1; then say "$name: $why -> docker restart: ok"; else say "$name: $why -> docker restart: FAILED"; fi
    note_restart $name $now
  done
  for name in $(docker ps --format '{{.Names}}' | grep '^mwam_robomme_a40_'); do
    echo "$LIST" | awk '{print $1}' | grep -qx $name || { docker stop $name > /dev/null 2>&1; say "$name: not listed any more: stopped"; }
  done
  sleep 300 9>&-                 # the sleep must not hold the lock (see above)
done
