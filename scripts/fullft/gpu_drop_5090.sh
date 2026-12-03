#!/usr/bin/env bash
# 5090 HOST (not inside a container). 12-02 02:3x (Opus; user 02:30: GPU0 dropped again -- stop GPU 1's work
# gracefully, keep the logs of the drop (power or something else? something else -> the vendor), then reboot).
#   save   : q5090 starts nothing new; our running q5090 tasks get SIGTERM (press-gen-2's cache build writes one
#            COMPLETE.json per episode, so a re-run continues where it stopped; an episode cut in the middle is redone);
#            the kernel log, PCIe state, driver version, nvidia-bug-report (safe mode) and the user's power log
#            ~/gpu_watch_5090*.csv go to ~/gpu_drop_5090_<time>/; a short summary is printed. Copies this script to
#            ~/gpu_drop_5090.sh for the steps after the reboot (the container is down then).
#   reboot : sync, then the forced reboot used on 11-27 / 11-30 (sysrq b; a normal reboot can hang with a GPU off the bus).
#   up     : after the reboot: GPUs listed; persistence mode + power limit 450 W on every GPU listed (user 11-30 17:57);
#            docker start mwam5090; the tasks stopped by `save` and the queue pause cleared; auto_pull, results_push,
#            q5090 started; docker restart mwam_robomme (it uses mwam5090's network); a power log
#            ~/gpu_watch_5090_<date>.csv every 2 s (timestamp, index, power, temperature, SM clock, PCIe gen, Xid-free).
# Run (save):   docker exec mwam5090 bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && bash -c "$(docker exec mwam5090 cat /workspace/FastWAM-memory2/scripts/fullft/gpu_drop_5090.sh)" _ save
# Then:         bash ~/gpu_drop_5090.sh reboot        and after it:   bash ~/gpu_drop_5090.sh up
set -u
C=mwam5090
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
inside() { docker exec $C bash -c "$1"; }
say() { echo "[gpu-drop] $(date '+%F %T') $*"; }

case "${1:-}" in
save)
  sudo -v || { say "sudo needed (kernel log, bug report)"; exit 1; }
  T=$(date +%Y%m%d_%H%M); D=$HOME/gpu_drop_5090_$T; mkdir -p $D
  docker exec $C cat $R/scripts/fullft/gpu_drop_5090.sh > $HOME/gpu_drop_5090.sh && say "script copied to ~/gpu_drop_5090.sh"
  # 1 queue: nothing new; our running tasks get SIGTERM
  inside "bash $R/scripts/fullft/q5090.sh stop"
  ids=$(inside "cd $F/q5090 && for f in *.running; do [ -f \"\$f\" ] && kill -0 \$(cut -d' ' -f1 \$f) 2>/dev/null && echo \${f%.running}; done" 2>/dev/null)
  say "our q5090 tasks running: ${ids:-none}"
  inside "printf '%s\n' $ids > $F/q5090/STOPPED_FOR_REBOOT"
  if [ -n "$ids" ]; then
    # [p] / [s]: the pattern must not match the shell that runs pkill / pgrep itself
    inside "pkill -TERM -f '[p]ress/build_dense.py' ; pkill -TERM -f '[s]cripts/fullft/press_gen_5090.sh' ; true"
    for i in $(seq 1 12); do
      left=$(inside "pgrep -f '[p]ress/build_dense.py|[s]cripts/fullft/press_gen_5090.sh' | wc -l")
      [ "$left" = 0 ] && break; sleep 5
    done
    [ "$left" = 0 ] && say "stopped (SIGTERM); the build continues from the finished episodes after the reboot" \
                    || say "$left process(es) did not exit on SIGTERM within 60 s (likely stuck in a CUDA call); the reboot ends them"
  fi
  # 2 logs
  sudo dmesg -T > $D/dmesg_T.txt 2>&1
  sudo journalctl -k -b -o short-iso --no-pager > $D/kernel_this_boot.txt 2>&1
  sudo journalctl -k -b -1 -o short-iso --no-pager > $D/kernel_previous_boot.txt 2>&1
  cat /proc/driver/nvidia/version > $D/driver_version.txt 2>&1
  lspci -nn -d 10de: > $D/lspci_short.txt 2>&1
  sudo lspci -vvv -d 10de: > $D/lspci_vvv.txt 2>&1
  timeout 30 nvidia-smi > $D/nvidia_smi_now.txt 2>&1
  timeout 30 nvidia-smi -q -d POWER,TEMPERATURE,PERFORMANCE,CLOCK > $D/nvidia_smi_q.txt 2>&1
  for w in $HOME/gpu_watch_5090*.csv; do [ -f "$w" ] && cp -p "$w" $D/; done
  say "nvidia-bug-report (safe mode, up to 10 min)..."
  (cd $D && sudo timeout 600 nvidia-bug-report.sh --safe-mode --output-file $D/nvidia-bug-report.log > $D/bug_report_run.txt 2>&1)
  sudo chown -R "$(id -u):$(id -g)" $D
  # 3 summary (facts only)
  echo "================ summary ($D)"
  echo "-- GPUs the driver lists now:"; timeout 30 nvidia-smi -L 2>&1 | sed 's/^/   /'
  echo "-- NVIDIA PCI devices:"; sed 's/^/   /' $D/lspci_short.txt
  echo "-- kernel lines about the GPUs (Xid / fallen off / lost / AER / PCIe errors), first 30:"
  grep -iE 'xid|fallen off|lost from the bus|gpu has fallen|aer|pcie bus error|nvrm: .*(error|failed)' $D/dmesg_T.txt | head -n 30 | cut -c1-220 | sed 's/^/   /'
  first=$(grep -iE 'xid|fallen off|lost from the bus|gpu has fallen' $D/kernel_this_boot.txt | head -n 1 | cut -c1-25)
  echo "-- first such kernel line (ISO time): ${first:-none found}"
  for w in $D/gpu_watch_5090*.csv; do
    [ -f "$w" ] || continue
    echo "-- power log $(basename $w): $(wc -l < $w) lines; header / first line:"; head -n 1 "$w" | sed 's/^/   /'
    echo "   last 12 readings of GPU index 0 (after a drop the dropped card repeats its last values):"
    awk -F', *' '$2 == "0"' "$w" | tail -n 12 | sed 's/^/   /'
    echo "   last 12 readings of GPU index 1:"; awk -F', *' '$2 == "1"' "$w" | tail -n 12 | sed 's/^/   /'
    echo "   last 4 lines of the file as written:"; tail -n 4 "$w" | cut -c1-200 | sed 's/^/   /'
  done
  echo "-- saved:"; ls -la $D | sed 's/^/   /'
  echo "Next (after you paste this): bash ~/gpu_drop_5090.sh reboot   (ends everything on this machine, your own jobs too)"
  ;;
reboot)
  sudo -v || exit 1
  say "sync, then forced reboot (sysrq b) in 3 s"
  sync; sleep 3; sync
  echo 1 | sudo tee /proc/sys/kernel/sysrq > /dev/null
  echo b | sudo tee /proc/sysrq-trigger > /dev/null
  ;;
up)
  sudo -v || exit 1
  say "GPUs after the reboot:"; timeout 30 nvidia-smi -L || true
  n=$(timeout 30 nvidia-smi -L 2>/dev/null | grep -c '^GPU')
  [ "$n" = 2 ] || say "WARNING: $n GPU(s) listed, not 2 (q5090 runs on the second card); continuing so the logs come back"
  sudo nvidia-smi -pm 1 > /dev/null
  # 12-03 19:34 (user 19:32: "功率就不限了，感觉没用"): no cap by default (a reboot restores the card's default limit);
  # PL=450 sets one again on every GPU listed.
  if [ -n "${PL:-}" ] && [ "${PL}" != none ]; then
    for i in $(seq 0 $((n - 1))); do sudo nvidia-smi -i $i -pl $PL > /dev/null; done; say "power limit set to $PL W"
  else
    say "no power limit set (default after the reboot)"
  fi
  say "power limits now:"; nvidia-smi --query-gpu=index,power.limit,power.min_limit,power.max_limit --format=csv,noheader
  W=$HOME/gpu_watch_5090_$(date +%Y%m%d).csv
  # 12-02: the 11-30 power log stopped at 18:58 the same day (1 h), so it had nothing at the 12-01 23:14 drop: own session.
  # 12-03 18:50 (user: "频繁的log可能也是一个问题"): one nvidia-smi -l process, every WATCH_S seconds (default 10, was 2);
  # WATCH_S=0 -> no power log. 7 of the 8 drops so far happened with no logger running, so this is caution, not a fix.
  WS=${WATCH_S:-10}
  if [ "$WS" != 0 ]; then
    setsid nohup nvidia-smi --query-gpu=timestamp,index,power.draw,temperature.gpu,clocks.sm,pcie.link.gen.current --format=csv,noheader -l $WS >> $W 2>&1 < /dev/null &
    sleep 3; say "power log -> $W every $WS s ($(pgrep -fc 'query-gpu=timestamp,index,power.draw') writer running)"
  else
    say "no power log (WATCH_S=0)"
  fi
  docker start $C > /dev/null; sleep 5
  inside "nvidia-smi --query-gpu=index,memory.used --format=csv,noheader"
  inside "cd $F && for id in \$(cat q5090/STOPPED_FOR_REBOOT 2>/dev/null); do rm -f q5090/\$id.failed q5090/\$id.running; echo cleared \$id; done; rm -f q5090/STOPPED_FOR_REBOOT Q5090_PAUSED Q5090_STOP"
  inside "bash $R/scripts/fullft/auto_pull.sh start"
  inside "bash $R/scripts/fullft/results_push.sh restart"
  inside "bash $R/scripts/fullft/q5090.sh start"
  docker restart mwam_robomme > /dev/null 2>&1 && sleep 15 && docker logs --tail 2 mwam_robomme
  inside "bash $R/scripts/fullft/q5090.sh status | head -n 12"
  ;;
*) echo "usage: gpu_drop_5090.sh save | reboot | up"; exit 2;;
esac
