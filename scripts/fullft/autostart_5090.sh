#!/usr/bin/env bash
# 5090 HOST, 12-07 (Opus; plan v24b part 5 section 5.2 item 2: "让恢复不用人到场"). After every boot, bring the work back
# without anyone at the machine: wait until nvidia-smi answers (at most 5 min), then run the same `up` step the user runs
# by hand (gpu_drop_5090.sh up: persistence mode, the container, the queue pause cleared, auto_pull, results_push, q5090,
# mwam_robomme, the power log). Nothing else; it never deletes anything and never touches another user's process.
#   install : one @reboot line in root's crontab (needs sudo once; shown before it is written)
#   remove  : that line removed again
#   show    : root's crontab lines of this script, and the last lines of its log
#   boot    : what the @reboot line runs (log ~/autostart_5090.log of the user who installed it)
#   bash ~/autostart_5090.sh install      (copy it out first: docker exec mwam5090 cat /workspace/FastWAM-memory2/scripts/fullft/autostart_5090.sh > ~/autostart_5090.sh)
# To be installed while the user is at the machine (v24b 5.4 step 4), together with one rtcwake test (check 45).
set -u
ME=$(readlink -f "$0")
H=$(eval echo ~${SUDO_USER:-$(id -un)})
LOG=$H/autostart_5090.log
TAG="# mwam autostart_5090"
say() { echo "[autostart] $(date '+%F %T') $*"; }
case "${1:-}" in
install)
  [ -s $H/gpu_drop_5090.sh ] || { say "$H/gpu_drop_5090.sh missing (copy it out of mwam5090 first)"; exit 1; }
  LINE="@reboot HOME=$H bash $ME boot >> $LOG 2>&1 $TAG"
  say "adding to root's crontab: $LINE"
  ( sudo crontab -l 2>/dev/null | grep -v "$TAG"; echo "$LINE" ) | sudo crontab - && say "installed" || { say "FAILED"; exit 1; }
  sudo crontab -l | grep "$TAG"
  ;;
remove)
  ( sudo crontab -l 2>/dev/null | grep -v "$TAG" ) | sudo crontab - && say "removed"
  ;;
show)
  sudo crontab -l 2>/dev/null | grep "$TAG" || say "not installed"
  tail -n 15 $LOG 2>/dev/null
  ;;
boot)
  say "boot: waiting for nvidia-smi"
  for i in $(seq 1 30); do timeout 20 nvidia-smi -L > /dev/null 2>&1 && break; sleep 10; done
  say "nvidia-smi: $(timeout 20 nvidia-smi -L 2>&1 | tr '\n' ';' | cut -c1-200)"
  sleep 30
  bash $H/gpu_drop_5090.sh up
  say "boot: done (exit $?)"
  ;;
*) echo "usage: install | remove | show | boot"; exit 2;;
esac
