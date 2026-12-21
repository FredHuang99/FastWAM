#!/usr/bin/env bash
# A40 HOST (outside the containers), 12-21 11:1x (Opus). Keeps the resident RoboMME client (container mwam_robomme_a40)
# working without the user: user 12-21 11:07 "以后重启容器……都可以自行处理，不要再麻烦我来手动处理".
# 12-20 23:39 -> 12-21 11:06 every A40 RoboMME episode failed with "vk::createInstanceUnique: ErrorIncompatibleDriver"
# (the renderer) until the user ran `docker restart mwam_robomme_a40`; the eval script had been asking for exactly that.
# Every 5 min:
#   - the container is not running                                       -> docker start
#   - its log of the last 10 min shows the renderer failing (vk::...Error, ErrorIncompatibleDriver, VK_ERROR_) -> restart
#   - mwam-a40 was restarted after it (the client borrows mwam-a40's network; setup notes) -> docker restart
# At most one restart per 20 min; after 3 restarts in 2 hours it stops restarting and only logs (then a person looks).
# Log: ~/a40_client_watchdog.log, and a copy inside mwam-a40 at outputs/fullft/A40_CLIENT_WATCHDOG.log (the A40
# results snapshot carries it).
# Start once on the A40 host:
#   docker exec mwam-a40 cat /workspace/FastWAM-memory2/scripts/robomme/a40_client_watchdog.sh > ~/a40_client_watchdog.sh
#   nohup bash ~/a40_client_watchdog.sh > /dev/null 2>&1 &        (look: tail -n 5 ~/a40_client_watchdog.log)
set -u
CL=${CL:-mwam_robomme_a40}
C=${C:-mwam-a40}
LOG=$HOME/a40_client_watchdog.log
IN=/workspace/FastWAM-memory2/outputs/fullft/A40_CLIENT_WATCHDOG.log
say() {
  local m="[a40-watchdog] $(date '+%F %T') $*"
  echo "$m" >> $LOG
  docker exec $C bash -c "echo '$m' >> $IN" > /dev/null 2>&1 || true
}
exec 9> $HOME/.a40_client_watchdog.lock
flock -n 9 || { echo "another watchdog is running"; exit 0; }
say "up (pid $$): watching $CL"
last=0; hist=""
started_at() { docker inspect -f '{{.State.StartedAt}}' $1 2>/dev/null | xargs -I{} date -d {} +%s 2>/dev/null || echo 0; }
while :; do
  now=$(date +%s); why=""
  if [ "$(docker inspect -f '{{.State.Running}}' $CL 2>/dev/null)" != "true" ]; then
    why="not running"
  elif docker logs --since 10m $CL 2>&1 | grep -qE "vk::[A-Za-z]+.*Error|ErrorIncompatibleDriver|VK_ERROR_"; then
    why="renderer failing in the last 10 min of its log"
  elif [ "$(started_at $C)" -gt "$(started_at $CL)" ]; then
    why="$C was restarted after it"
  fi
  if [ -n "$why" ]; then
    hist=$(for t in $hist; do [ $((now - t)) -lt 7200 ] && echo $t; done | tr '\n' ' ')
    if [ $(echo $hist | wc -w) -ge 3 ]; then
      say "$why; but 3 restarts in the last 2 h already: not restarting again (a person has to look)"
    elif [ $((now - last)) -lt 1200 ]; then
      : # restarted less than 20 min ago: give it time
    else
      if docker restart $CL > /dev/null 2>&1; then
        say "$why -> docker restart $CL: ok"
      else
        say "$why -> docker restart $CL: FAILED"
      fi
      last=$now; hist="$hist $now"
    fi
  fi
  sleep 300
done
