#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-19 05:3x (Opus; the user 05:20: "要么你就自己搞成自动化流程"): the machine's own queue,
# so jobs need no hand on the keyboard. Every 10 minutes:
#   1 git pull of ~/mwam/FastWAM-memory2 (this script runs from a COPY, ~/mwam/bin/autopilot.sh, so a pull never
#     rewrites the file bash is reading; restart it to take a new version of itself)
#   2 scripts/robomme/q8x.txt: one job per line, "name | condition | command" ('#' = comment, a line removed = off).
#     A job starts when its condition (bash, run in the checkout) exits 0 and it has neither a .running nor a .done
#     marker in ~/mwam/q8x/. Its command runs in the checkout with nohup; log ~/mwam/q8x/<name>.log; at its end
#     <name>.done holds "rc <code> <time>" (rc != 0 is still done: it does not retry by itself; a new name retries).
#   3 at most 8 jobs at once, and at most one new job per round of 4 minutes, so a job that picks a GPU (the shared
#     machine's rule, 12-19 01:50: a card idle for 3 minutes; robomme_8x_eval.sh / robomme_8x_run.sh) sees the card
#     the previous one took as busy.
#   4 ~/mwam/q8x/STATUS.txt: the time, the code, the jobs running / done (rc) / waiting.
# ~/mwam/q8x/PAUSE present: no new job starts (running ones go on). Nothing here deletes anything. One loop at a time (flock on ~/mwam/q8x/.lock). Stop: kill the loop's process
# (the pid in its first log line); running jobs go on.
#   mkdir -p ~/mwam/bin && cp ~/mwam/FastWAM-memory2/scripts/robomme/robomme_8x_autopilot.sh ~/mwam/bin/autopilot.sh && nohup bash ~/mwam/bin/autopilot.sh >> ~/mwam/autopilot.log 2>&1 &
#   cat ~/mwam/q8x/STATUS.txt; tail -n 20 ~/mwam/autopilot.log
set -u
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
Q=$D/q8x
mkdir -p $Q
say() { echo "[autopilot] $(date '+%F %T') $*"; }
exec 9> $Q/.lock
flock -n 9 || { say "another autopilot holds $Q/.lock: exit"; exit 0; }
say "start; pid $$; checkout $R"
last_start=0
while true; do
  git -C $R pull -q --ff-only origin memory2 > /dev/null 2>&1 || say "git pull failed (kept the checkout)"
  QF=$R/scripts/robomme/q8x.txt
  running=0
  for f in $Q/*.running; do
    [ -e "$f" ] || continue
    pid=$(cut -d' ' -f1 "$f")
    if kill -0 "$pid" 2>/dev/null; then running=$((running + 1))
    else n=$(basename "$f" .running); [ -f $Q/$n.done ] || echo "rc lost $(date '+%F %T')" > $Q/$n.done; rm -f "$f"; fi
  done
  if [ -f $Q/PAUSE ]; then say "paused ($Q/PAUSE): no new job"
  elif [ -s "$QF" ]; then
    while IFS= read -r line; do
      case "$line" in ''|\#*) continue;; esac
      name=$(echo "$line" | cut -d'|' -f1 | xargs); cond=$(echo "$line" | cut -d'|' -f2); cmd=$(echo "$line" | cut -d'|' -f3-)
      [ -n "$name" ] && [ -n "$cmd" ] || continue
      [ -f $Q/$name.done ] || [ -f $Q/$name.running ] && continue
      [ $running -ge 8 ] && break
      [ $(( $(date +%s) - last_start )) -lt 240 ] && break
      (cd $R && bash -c "$cond") < /dev/null > /dev/null 2>&1 9>&- || continue
      say "start $name"
      ( exec 9>&-; cd $R && nohup bash -c "$cmd" < /dev/null > $Q/$name.log 2>&1; echo "rc $? $(date '+%F %T')" > $Q/$name.done ) > /dev/null 2>&1 &
      echo "$! $(date '+%F %T')" > $Q/$name.running
      running=$((running + 1)); last_start=$(date +%s)
    done < "$QF"
  fi
  {
    echo "autopilot $(date '+%F %T'); code $(git -C $R log --oneline -1 | cut -c1-70)"
    echo "running:"; for f in $Q/*.running; do [ -e "$f" ] && echo "  $(basename $f .running) since $(cut -d' ' -f2- $f)"; done
    echo "done:"; for f in $Q/*.done; do [ -e "$f" ] && echo "  $(basename $f .done): $(cat $f)"; done
    echo "waiting:"; [ -s "$QF" ] && grep -v '^\s*#' "$QF" | grep . | cut -d'|' -f1 | xargs -n1 | while read -r n; do
      [ -f $Q/$n.done ] || [ -f $Q/$n.running ] || echo "  $n"; done
    echo "GPUs: $(nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | tr '\n' ';')"
  } > $Q/STATUS.txt.tmp 2>/dev/null && mv $Q/STATUS.txt.tmp $Q/STATUS.txt
  sleep 600 9>&-          # 12-19 05:3x: a child must not keep the lock (a killed loop's sleep held it for minutes)
done
