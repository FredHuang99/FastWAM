#!/usr/bin/env bash
# Results snapshot -> the branch results-<machine> of the project repo, so Opus can read results and machine health
# while the user is away. 11-18 (Opus, plan v14 7.5, user 18:33) for the A40; 11-25 14:10 (user: "a100, old h200, new
# h200, h100, 5090 like the A40: results synced automatically, with a heartbeat / health check; watch the 1 TB HF space")
# generalised to every machine. Only small, whitelisted files: verdict / report JSONs, the tails of recent logs, training
# progress lines, export names, queue / runner state, GPU and disk use, the HF storage report; never episodes, videos,
# models or caches. The branch holds ONE commit, replaced each time (force push to results-<machine> only; memory2 is
# never pushed from here). Separate clone in $W (own git config and credential file; nothing in the work repo changes).
# From 11-25 the loop runs `results_push.sh once` each round, so a newer version of this file is used without a restart.
#   setup (once, interactive; the user types a GitHub fine-grained token with Contents read/write on FredHuang99/FastWAM;
#   stored only in $W/.git/credentials, mode 600, never printed), then the loop starts:
#     results_push.sh setup <machine>        machine: a40 | a100 | h100 | h200o | h200n | g5090 | x8 (12-19: the 8-GPU 5090)
#   then: results_push.sh start [minutes] | restart [minutes] | status | stop | once
# Containers: R=/workspace/FastWAM-memory2, W=/workspace/mwam_results. New H200 (GaaS, no container): R / W under
# ~/mwam (W=~/mwam/results_push); there the loop runs inside each slot job (gaas_run.pbs), never on the login node.
# Log: $R/outputs/fullft/RESULTS_PUSH.log
set -u
if [ -z "${R:-}" ]; then
  if [ -d /workspace/FastWAM-memory2 ]; then R=/workspace/FastWAM-memory2; else R=$HOME/mwam/FastWAM-memory2; fi
fi
if [ -z "${W:-}" ]; then
  if [ "$R" = /workspace/FastWAM-memory2 ]; then W=/workspace/mwam_results; else W=$HOME/mwam/results_push; fi
fi
OUT=$R/outputs/fullft
URL=${URL:-https://github.com/FredHuang99/FastWAM.git}
[ "${1:-}" = setup ] && [ -n "${2:-}" ] && MACHINE=$2
MACHINE=${MACHINE:-$(cat $W/MACHINE 2>/dev/null || echo a40)}
# 12-19 05:3x: on the 8-GPU 5090 (host, no container) outputs/fullft is created by our containers as root, so the push's
# own log / pid / stop files live in ~/mwam/push_x8 there (the user's first setup failed writing RESULTS_PUSH.log)
[ "$MACHINE" = x8 ] && OUT=${PUSH_OUT:-$HOME/mwam/push_x8}
mkdir -p $OUT
PIDF=$OUT/RESULTS_PUSH.pid
LOG=$OUT/RESULTS_PUSH.log
BR=results-$MACHINE
G() { git -c safe.directory='*' -C $W "$@"; }
say() { echo "[push] $(TZ=Asia/Shanghai date '+%F %T') $*" >> $LOG; }
running() { [ -f $PIDF ] && kill -0 "$(cat $PIDF)" 2>/dev/null && grep -q results_push /proc/$(cat $PIDF)/cmdline 2>/dev/null; }
age_min() { [ -e "$1" ] && echo $(( ( $(date +%s) - $(stat -c %Y "$1") ) / 60 )) || echo -1; }
pid_alive() { local f=$1; [ -f "$f" ] && kill -0 "$(cut -d' ' -f1 "$f" | tr -dc 0-9)" 2>/dev/null; }
pyhf() { local p; for p in /opt/hf-tools/bin/python $HOME/mwam/envs/hf-tools/bin/python /opt/mwam/bin/python; do [ -x $p ] && { echo $p; return; }; done; }

common() {      # every machine
  local S=$1 f n
  mkdir -p $S/fullft $S/logs $S/report
  echo "$(TZ=Asia/Shanghai date '+%F %T') $(hostname) $MACHINE $(git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-60)" > $S/STAMP.txt
  { df -h $R/outputs 2>/dev/null | tail -n 1; df -h $HOME 2>/dev/null | tail -n 1; } > $S/report/disk.txt
  nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu,temperature.gpu --format=csv,noheader > $S/report/gpus.txt 2>/dev/null
  nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader >> $S/report/gpus.txt 2>/dev/null
  tail -n 60 $OUT/AUTO_PULL.log > $S/fullft/AUTO_PULL.log 2>/dev/null
  tail -n 20 $LOG > $S/fullft/RESULTS_PUSH.log 2>/dev/null
  tail -n 30 $OUT/RELAY_RETRY.log > $S/fullft/RELAY_RETRY.log 2>/dev/null
  # small result files of the last 4 days (verdicts, reports, splits, checks)
  find $OUT -maxdepth 1 -name '*.json' -size -1500k -mtime -4 -exec cp -p {} $S/fullft/ \; 2>/dev/null
  find $OUT -maxdepth 1 -name '*.tsv' -size -1500k -mtime -4 -exec cp -p {} $S/fullft/ \; 2>/dev/null
  # tails of the 45 most recent top-level logs (queues, launchers, night scripts, builds)
  n=0
  for f in $(ls -t $OUT/*.txt $OUT/*.log 2>/dev/null | grep -v "QUEUE_.*\.log$\|RESULTS_PUSH\|AUTO_PULL" | head -n 45); do
    [ $(age_min $f) -le $((4 * 1440)) ] || continue
    tail -n 400 "$f" | tail -c 120000 > $S/logs/$(basename "$f"); n=$((n + 1))
  done
  # training progress: the last progress line of every trainer log of the last 4 days, its age, finished / failed
  : > $S/report/TRAINING.txt
  for f in $(ls -t $OUT/QUEUE_*.log 2>/dev/null); do
    [ $(age_min $f) -le $((4 * 1440)) ] || continue
    local run=${f##*/QUEUE_}; run=${run%.log}
    printf '%-24s last write %5s min ago | %s | %s %s\n' "$run" "$(age_min $f)" \
      "$(grep -a -o 'u [0-9]*/[0-9]*[^|]\{0,60\}' $f | tail -n 1)" \
      "$([ -f $OUT/$run/SUMMARY.json ] && echo FINISHED)" "$([ -f $OUT/$run/QUEUE_FAILED ] && echo FAILED)" >> $S/report/TRAINING.txt
    tail -n 30 "$f" | tail -c 20000 > $S/logs/QUEUE_$run.tail
  done
  ls -l --time-style='+%m-%d %H:%M' $OUT/exports/*/export_e*.pt 2>/dev/null | awk '{print $6, $7, $5, $8}' | tail -n 200 > $S/report/EXPORTS.txt
  # 12-21 (writer's part 17 section 3; read only): for the finished runs named in push_run_summaries.txt, wherever they
  # are, copy SUMMARY.json, the eval lines of metrics.jsonl, the config line of the first train log and the file list
  local rn rd
  [ -f $R/scripts/fullft/push_run_summaries.txt ] && while read -r rn _; do
    case "$rn" in ''|\#*) continue;; esac
    rd=$OUT/$rn; [ -d $rd ] || continue
    mkdir -p $S/fullft/runs/$rn
    cp -p $rd/SUMMARY.json $S/fullft/runs/$rn/ 2>/dev/null
    [ -f $rd/metrics.jsonl ] && grep -a '"eval"' $rd/metrics.jsonl | tail -n 80 > $S/fullft/runs/$rn/eval_lines.jsonl
    f=$(ls -tr $rd/logs/train_*.txt 2>/dev/null | head -n 1)
    [ -n "$f" ] && grep -a -m 1 "config:" "$f" | cut -c1-12000 > $S/fullft/runs/$rn/config_line.txt
    ls -l --time-style='+%F %T' $rd > $S/fullft/runs/$rn/ls.txt 2>/dev/null
  done < $R/scripts/fullft/push_run_summaries.txt
  # health: one line per check; "BAD" marks what needs a look
  {
    echo "machine $MACHINE host $(hostname) at $(TZ=Asia/Shanghai date '+%F %T')"
    if [ "$MACHINE" != h200n ] && [ "$MACHINE" != x8 ]; then  # new H200: each job pulls; x8: the autopilot pulls
      pid_alive $OUT/AUTO_PULL.pid && echo "ok   auto_pull alive (last log $(age_min $OUT/AUTO_PULL.log) min)" || echo "BAD  auto_pull not running"
    fi
    case $MACHINE in
      a40|a100) pgrep -f "[p]ool5.py" >/dev/null && echo "ok   pool5 dispatcher alive" || echo "BAD  pool5 dispatcher not running";;
      h100) f=$(ls -t $OUT/H100_QUEUE_*.txt 2>/dev/null | grep -v _dry | head -1)
            pgrep -f "[h]100_queue.sh" >/dev/null && echo "ok   h100_queue alive (log $(age_min "$f") min)" || echo "BAD  h100_queue not running";;
      h200o) f=$(ls -t $OUT/H200_QUEUE_*.txt 2>/dev/null | grep -v _dry | head -1)
             pgrep -f "[h]200_queue.sh" >/dev/null && echo "ok   h200_queue alive (log $(age_min "$f") min)" || echo "BAD  h200_queue not running";;
      g5090) pid_alive $OUT/Q5090.pid && echo "ok   q5090 runner alive" || echo "BAD  q5090 runner not running";;
      h200n) echo "info pushed from slot job ${PBS_JOBID:-?} on $(hostname)";;
      x8) pgrep -f "[b]in/autopilot.sh" > /dev/null && echo "ok   autopilot alive (STATUS $(age_min $HOME/mwam/q8x/STATUS.txt) min old)" \
            || echo "BAD  autopilot not running (start: see scripts/robomme/robomme_8x_autopilot.sh)";;
    esac
    # 11-28 (plan v22b part 3 section 4 item 3): a container whose nvidia-smi fails cannot start any training (the old
    # H200 and the H100 sat 26 h like this before anyone knew); the user's fix is one command (container_restart.sh)
    if grep -qiE "Failed to initialize NVML|NVIDIA-SMI has failed|couldn't communicate with the NVIDIA driver" $S/report/gpus.txt 2>/dev/null; then
      echo "BAD  nvidia-smi fails inside the container: $(grep -iE 'NVML|NVIDIA-SMI|driver' $S/report/gpus.txt | head -1 | cut -c1-100) -- fix: scripts/fullft/container_restart.sh (user, on the host)"
    fi
    # 12-04 02:33: the 5090's GPU0 fell off the bus at ~23:24 (12-03, idle) and HEALTH said nothing: nvidia-smi simply
    # listed GPU 1 alone. A machine whose GPUs are all ours to watch must list them all.
    local want have
    want=$(case $MACHINE in g5090) echo 2;; h100) echo 4;; x8) echo 8;; *) echo 0;; esac)
    have=$(awk -F', ' 'NF >= 5 && $1 ~ /^[0-9]+$/' $S/report/gpus.txt 2>/dev/null | wc -l)
    [ "$want" -gt 0 ] && [ "$have" -lt "$want" ] && echo "BAD  nvidia-smi lists $have of $want GPUs (one fell off the bus?)"
    awk -F', ' 'NF >= 5 && $1 ~ /^[0-9]+$/ {u = $5; gsub(/[^0-9]/, "", u); m = $3; gsub(/[^0-9]/, "", m);
      printf "%s  GPU %s: %s MiB, %s %%\n", (u + 0 == 0 && m + 0 < 1500 ? "idle" : "ok  "), $1, m, u}' $S/report/gpus.txt
    awk '{p = $5; gsub("%", "", p); if (p + 0 >= 90) print "BAD  disk " $6 " " $5 " used (" $4 " free)"; else print "ok   disk " $6 " " $5 " used (" $4 " free)"}' $S/report/disk.txt
    awk -F'last write' '{split($2, a, " "); m = a[1] + 0; if ($0 ~ /FINISHED|FAILED/) next;
      if (m > 60 && m <= 1440) print "BAD  trainer silent " m " min: " $1; else if (m > 1440) print "info trainer idle " m " min (paused / waiting in its queue?): " $1}' $S/report/TRAINING.txt
    grep -h "FAILED" $S/report/TRAINING.txt | sed 's/^/BAD  /'
  } > $S/report/HEALTH.txt
}

hf_report() {   # the HF storage (1 TB); computed at most every 2 h, by the machines with an HF python
  local S=$1 py; py=$(pyhf)
  [ -n "$py" ] || return 0
  if [ ! -f $OUT/HF_USAGE.txt ] || [ $(age_min $OUT/HF_USAGE.txt) -ge 120 ]; then
    (cd $R && timeout 900 $py scripts/fullft/hf_usage.py > /dev/null 2>> $LOG)
  fi
  cp -p $OUT/HF_USAGE.txt $OUT/HF_USAGE.json $S/report/ 2>/dev/null
  grep -h "^WARN\|^BAD" $OUT/HF_USAGE.txt >> $S/report/HEALTH.txt 2>/dev/null
}

pool5_part() {  # A40 / A100: pool5 report, verdict / report / smoke / check card logs, task states
  local S=$1 Q=$R/outputs/memory_v2/queue5 f pre=$2
  mkdir -p $S/tasks
  for f in $Q/tasks/*verdict*.log $Q/tasks/*report*.log $Q/tasks/*scales*.log $Q/tasks/*smoke*.log $Q/tasks/*check*.log \
           $Q/tasks/*entries*.log $Q/tasks/*prep*.log $Q/tasks/*BANK*.log $Q/tasks/*index-matters*.log $Q/tasks/*clock-put*.log \
           $Q/tasks/*fetch*.log; do
    [ -f "$f" ] && tail -c 200000 "$f" > $S/tasks/$(basename "$f")
  done
  (cd $R && PYTHONPATH=src timeout 600 /opt/mwam/bin/python scripts/memory_v2/pool5.py report --hours 24 2>/dev/null | tail -n 1) > $S/report/latest_path.txt
  local rp; rp=$(tail -n 1 $S/report/latest_path.txt)
  [ -f "$rp" ] && head -c 3000000 "$rp" > $S/report/LATEST_REPORT.md
  (cd $Q/state 2>/dev/null && PRE="$pre" /opt/mwam/bin/python - > $S/report/STATES.tsv <<'PY'
import json, glob, os
pre = tuple(os.environ.get("PRE", "A40").split(","))
for f in sorted(glob.glob("*.json")):
    try:
        s = json.load(open(f))
    except Exception:
        continue
    if not str(s.get("id", "")).startswith(pre):
        continue
    print("\t".join(str(s.get(k, "")) for k in ("id", "status", "verdict", "start", "end", "attempt", "gpu")))
PY
  )
  # 12-23 09:xx (Opus): progress of the RoboMME closed loops that are running (episodes written so far, the last
  # episode's seconds and steps), so a slow task can be told from a stuck one without waiting for its end; 12-23 12:10:
  # an error row also carries its error text (12:5x: its first 60 and last 220 characters -- a traceback's last line is
  # the exception), so a voided run's cause shows in the snapshot
  (cd $R/outputs/robomme/closed_loop 2>/dev/null && for d in $(ls -td */ 2>/dev/null | head -n 40); do
     f=$d/episodes.jsonl; [ -f $f ] || continue
     [ $(( $(date +%s) - $(stat -c %Y $f) )) -lt 86400 ] || continue
     echo -e "${d%/}\t$(wc -l < $f) episodes\tlast $(date -d @$(stat -c %Y $f) '+%F %T')\t$(tail -n 1 $f | /opt/mwam/bin/python -c 'import json,sys; r=json.loads(sys.stdin.read() or "{}"); print(r.get("status"), r.get("steps"), r.get("seconds"), (lambda e: e if len(e) <= 280 else e[:60] + " ... " + e[-220:])(" ".join(str(r.get("error") or "").split())) if r.get("status") == "error" else "")' 2>/dev/null)"
   done) > $S/report/ROBOMME_PROGRESS.tsv 2>/dev/null
}

g5090_part() {  # 5090: the q5090 runner's state and task logs
  local S=$1 f
  mkdir -p $S/q5090
  [ -f $OUT/Q5090_STATE.txt ] && cp -p $OUT/Q5090_STATE.txt $S/report/
  for f in $(ls -t $OUT/q5090/*.log 2>/dev/null | head -n 40); do tail -n 200 "$f" | tail -c 60000 > $S/q5090/$(basename "$f"); done
  ls $OUT/q5090/ 2>/dev/null | grep -v '\.log$' > $S/q5090/MARKERS.txt
  for f in $(ls -t $R/outputs/memory_v2/closed_loop/*.log 2>/dev/null | head -n 12); do tail -n 60 "$f" | tail -c 30000 > $S/q5090/cl_$(basename "$f"); done
}

h200n_part() {  # new H200 (GaaS): slot pick / run logs on the shared home, our jobs
  local S=$1 f L=$HOME/mwam/logs
  mkdir -p $S/gaas
  for f in $(ls -t $L/PICK_*.txt $L/RUN_*.txt $L/SUBMIT_*.txt 2>/dev/null | head -n 40); do
    tail -n 300 "$f" | tail -c 80000 > $S/gaas/$(basename "$f")
  done
  { qstat -u "$(id -un)" 2>&1 | tail -n +3; } > $S/report/QSTAT.txt 2>/dev/null
  ls $HOME/mwam/slots/ 2>/dev/null | while read -r x; do echo "$x $(cat $HOME/mwam/slots/$x 2>/dev/null)"; done > $S/report/SLOTS.txt
  # 11-25 21:50: the shared /home is at 94 % (59 G free); what of it is ours (read-only; at most every 3 h, 5-minute cap)
  local C=$L/DU_OURS.txt
  if [ ! -f $C ] || [ $(( $(date +%s) - $(stat -c %Y $C 2>/dev/null || echo 0) )) -gt 10800 ]; then
    { echo "du of our trees, $(date '+%F %T')"; quota -s 2>&1 | tail -n 4
      timeout 300 du -xsh $HOME/mwam/* 2>/dev/null | sort -h | tail -n 15
      timeout 300 du -xsh $R/outputs/* $R/outputs/fullft/* 2>/dev/null | sort -h | tail -n 30; } > $C.tmp 2>&1
    mv -f $C.tmp $C
  fi
  cp $C $S/report/DU_OURS.txt 2>/dev/null
  # 12-01 plan v23 automation item 2: followers per lane (slot job files whose job is still queued / held); < 2 -> BAD
  local q lane n st
  q=$(qstat -u "$(id -un)" 2>/dev/null | tail -n +6)
  for lane in A B C D; do
    n=0
    for f in $HOME/mwam/slots/$lane*.job; do
      [ -f "$f" ] || continue
      case "$(basename $f .job)" in $lane|$lane[0-9]*) ;; *) continue;; esac
      st=$(echo "$q" | awk -v j="$(cut -d. -f1 $f)" '$1 ~ "^"j"[.]" {print $10}')
      case "$st" in H|Q|W) n=$((n + 1));; esac
    done
    if [ $n -ge 2 ]; then echo "ok   lane $lane: $n followers waiting" >> $S/report/HEALTH.txt
    else echo "BAD  lane $lane: only $n followers waiting (submit_v23.sh on the login node tops it up to 4)" >> $S/report/HEALTH.txt; fi
  done
  # 12-07 plan v24b 5.3 (Opus): (1) a 96-hour STOP hand-over must resume within 30 minutes: a run whose trainer log
  # went quiet 30-60 min ago and is not finished is BAD here (the common check marks > 60 min); (2) the slot lists must
  # hold at least one run that a follower starting now could pick (a line, a go file whose test passes, not finished,
  # not running in another job), else a follower waits up to 3 h and then ends, wasting itself.
  awk -F'last write' '{split($2, a, " "); m = a[1] + 0; if ($0 ~ /FINISHED|FAILED/) next;
    if (m > 30 && m <= 60) print "BAD  trainer silent " m " min (a STOP hand-over must resume within 30 min): " $1}' \
    $S/report/TRAINING.txt >> $S/report/HEALTH.txt
  local cands c line ready="" runningj
  cands=$(grep -v '^[[:space:]]*#' $R/scripts/gaas/slots.txt | awk -F'|' '{x = $1; gsub(/[[:space:]]/, "", x)} x ~ /^[ABCD][0-9]+$/ {print $2}' | tail -n 1)
  for c in $cands; do
    line=$(grep -v '^[[:space:]]*#' $R/scripts/gaas/gaas_queue.txt | awk -F'|' -v r="$c" '{x = $1; gsub(/[[:space:]]/, "", x)} x == r')
    [ -n "$line" ] && [ -f $R/scripts/gaas/go/$c ] && [ ! -f $OUT/$c/SUMMARY.json ] || continue
    runningj=$(cat $OUT/$c/.claimed_by 2>/dev/null)
    if [ -n "$runningj" ] && echo "$q" | awk -v j="${runningj%%.*}" '$1 ~ "^"j"[.]" && $10 == "R"' | grep -q .; then continue; fi
    if [ -s $R/scripts/gaas/go/$c ] && ! (cd $R && timeout 120 bash $R/scripts/gaas/go/$c) > /dev/null 2>&1; then continue; fi
    ready="$ready $c"
    [ $(echo $ready | wc -w) -ge 3 ] && break
  done
  if [ -n "$ready" ]; then echo "ok   slot lists: ready now:$ready" >> $S/report/HEALTH.txt
  else echo "BAD  slot lists: no run a follower could pick now (it would wait up to 3 h, then end)" >> $S/report/HEALTH.txt; fi
  # 12-01 plan v23 automation item 1: disk forecast for the next two hand-overs (read-only, seconds)
  local P=$HOME/mwam/envs/hf-tools/bin/python; [ -x $P ] || P=python3
  # 12-08 (Opus): --next = the ready runs above, in order, so the caches hand-over 1 / 2 must fetch are counted
  timeout 120 $P $R/scripts/gaas/disk_forecast.py --root $R --next $ready > $S/report/DISK_FORECAST.txt 2>&1
  local last; last=$(tail -n 1 $S/report/DISK_FORECAST.txt 2>/dev/null)
  case "$last" in
    "FORECAST OK") echo "ok   disk forecast: next two hand-overs pass the gate (report/DISK_FORECAST.txt)" >> $S/report/HEALTH.txt;;
    "FORECAST BAD"*) echo "BAD  disk ${last#FORECAST } (report/DISK_FORECAST.txt)" >> $S/report/HEALTH.txt;;
    *) echo "BAD  disk forecast did not run (report/DISK_FORECAST.txt)" >> $S/report/HEALTH.txt;;
  esac
}

h100_part() {  # 12-02 14:4x: the H100 queue left GPU 2 idle for ~45 min (12-02 11:5x-12:4x Beijing) with card 38
  # (rearr_pw_h100_wa19) next in h100_queue.txt; why a line does not start, read-only: the markers its condition reads,
  # freezes / claims / QUEUE_GPU files, and each unfinished line's condition exit code (the same test the queue runs).
  local S=$1 f run sets cond rc
  # 12-20 05:0x: the three newest relay put logs of the RoboMME16 relay (a failing put retried every 5 min, cause unseen)
  for f in $(ls -t /mnt/hf/robomme16/logs/relay_put_*.log 2>/dev/null | head -n 3); do
    tail -n 60 "$f" | tail -c 20000 > $S/logs/$(basename "$f"); done
  {
    echo "h100 queue state $(date '+%F %T') (container clock)"
    for f in $OUT/READY_rearr_v3c $OUT/events/events_rearrange_blocks_v3c.json \
             $R/outputs/memory_v2/press/dense_rearrange_blocks_v1/.verified $OUT/H100_MB $OUT/QUEUE_STOP_H100; do
      [ -e "$f" ] && echo "present  $f" || echo "missing  $f"
    done
    ls -la --time-style=+%F_%T $OUT/H100_HOLD_* $OUT/H100_CLAIM_* 2>/dev/null
    for f in $OUT/*/QUEUE_GPU; do [ -f "$f" ] && echo "QUEUE_GPU $f: $(cat "$f")"; done
    echo "dispatcher pid file: $(cat $OUT/H100_QUEUE.pid 2>/dev/null) (alive: $(kill -0 "$(cat $OUT/H100_QUEUE.pid 2>/dev/null)" 2>/dev/null && echo yes || echo no))"
    echo "-- unfinished lines of h100_queue.txt, in file order (condition exit code; 0 = runnable):"
    ( cd $R
    while IFS='|' read -r run sets cond; do
      case "$run" in [[:space:]]*\#*|\#*) continue;; esac
      run=$(echo "$run" | xargs); cond=$(echo "${cond:-}" | xargs)
      [ -z "$run" ] && continue
      [ -f $OUT/$run/SUMMARY.json ] && continue
      if [ -f $OUT/$run/QUEUE_FAILED ]; then echo "  $run: FAILED earlier"; continue; fi
      if [ -n "$cond" ]; then timeout 120 bash -c "$cond" > /dev/null 2>&1; rc=$?; else rc=0; fi
      echo "  $run: condition exit $rc"
    done < <(grep -v '^[[:space:]]*$' $R/scripts/fullft/h100_queue.txt) )
    echo "-- REARR_V3C_READY.log (tail):"; tail -n 12 $OUT/REARR_V3C_READY.log 2>/dev/null
  } > $S/report/H100_QUEUE_STATE.txt 2>&1
}

x8_part() {     # 12-19 05:4x (Opus; the user 05:31 "把这台机器加入巡检"): the 8-GPU RTX 5090 server (host, no container)
  local S=$1 f d H=$HOME/mwam
  mkdir -p $S/q8x $S/x8 $S/closed_loop_8x
  timeout 120 bash $R/scripts/robomme/x8_fetch_watchdog.sh < /dev/null > /dev/null 2>&1   # 12-24: stalled downloads
  tail -n 40 $H/q8x/FETCH_WATCHDOG.log > $S/x8/FETCH_WATCHDOG.log 2>/dev/null
  docker ps --filter ancestor=mwam-policy:latest -q 2>/dev/null | while read -r c; do
    echo "== $c"; docker top $c -eo pid,etimes,args 2>/dev/null | cut -c1-200; done > $S/x8/docker_top.txt 2>&1
  du -sb $R/outputs/fullft/exports/*/ 2>/dev/null | tail -n 12 > $S/x8/exports_du.txt
  # 12-24: one line per closed-loop run (all of them, not only the 40 newest copied below): label, episodes, requested,
  # success, errors from its SUMMARY_ALL.json -- enough to tabulate the 144 test runs without copying every folder.
  { printf 'label\tepisodes\trequested\tsuccess\terrors\n'
    for f in $R/outputs/robomme/closed_loop_8x/*/SUMMARY_ALL.json; do
      [ -f "$f" ] || continue
      v=$(tr -d ' \n' < "$f")
      g() { echo "$v" | grep -o "\"$1\":[0-9]*" | head -n 1 | cut -d: -f2; }
      printf '%s\t%s\t%s\t%s\t%s\n' "$(basename $(dirname "$f"))" "$(g episodes)" "$(g requested)" "$(g success)" "$(g errors)"
    done; } > $S/x8/RUNS_8X.tsv 2>/dev/null
  # 12-24: per-episode outcomes of every test-set run (label, episode, success 1/0) for the paired H-24 / sensitivity
  # readings (scripts/robomme/h24_verdict.py --x8); about 11k lines.
  { printf 'label\tepisode\tsuccess\n'
    for f in $R/outputs/robomme/closed_loop_8x/*_test_s*/episodes.jsonl; do
      [ -f "$f" ] || continue
      l=$(basename $(dirname "$f"))
      sed -nE 's/.*"episode": *([0-9]+).*"success": *(true|false).*/\1\t\2/p' "$f" | sed -e 's/true$/1/' -e 's/false$/0/' -e "s/^/$l\t/"
    done; } > $S/x8/EPISODES_8X.tsv 2>/dev/null
  cp -p $H/q8x/STATUS.txt $S/report/Q8X_STATUS.txt 2>/dev/null
  ls $H/q8x/ 2>/dev/null | grep -v '\.log$' > $S/q8x/MARKERS.txt
  for f in $H/q8x/*.done; do [ -e "$f" ] && echo "$(basename $f .done): $(cat $f)"; done > $S/q8x/DONE.txt 2>/dev/null
  for f in $(ls -t $H/q8x/*.log 2>/dev/null | head -n 30); do tail -n 80 "$f" | tail -c 30000 > $S/q8x/$(basename "$f"); done
  tail -n 60 $H/autopilot.log > $S/x8/autopilot.log 2>/dev/null
  cp -p $H/results/FETCH_TIMES.tsv $S/x8/ 2>/dev/null
  find $H/results -maxdepth 1 -name '*.json' -size -1500k -exec cp -p {} $S/x8/ \; 2>/dev/null
  for f in $H/results/*.log $H/SETUP_8X.txt $H/ENVCHECK.log $H/TESTS_policy.log; do
    [ -f "$f" ] && grep -a "^\[\|passed\|FAILED\|Error" "$f" | tail -n 120 | tail -c 40000 > $S/x8/$(basename "$f"); done
  tail -n 40 $HOME/robomme_setup_8x.log > $S/x8/robomme_setup_8x.log 2>/dev/null
  tail -n 40 $HOME/robomme_setup_8x_b.log > $S/x8/robomme_setup_8x_b.log 2>/dev/null
  for d in $(ls -td $R/outputs/robomme/closed_loop_8x/*/ 2>/dev/null | head -n 40); do
    f=$S/closed_loop_8x/$(basename $d); mkdir -p $f
    cp -p $d/SUMMARY_ALL.json $f/ 2>/dev/null
    [ -f $d/episodes.jsonl ] && tail -c 300000 $d/episodes.jsonl > $f/episodes.jsonl
    tail -n 40 $d/policy.log 2>/dev/null | tail -c 20000 > $f/policy.log
    grep -a "text for" $d/policy.log 2>/dev/null | head -n 60 > $f/text_lines.txt
    python3 $R/scripts/robomme/closed_loop_digest.py $d $f/digest.json > /dev/null 2>&1   # 12-19: rows, frame0, record lengths
    tail -n 30 $d/client.log 2>/dev/null | tail -c 20000 > $f/client.log
  done
  docker ps --format '{{.Names}} {{.Image}} {{.RunningFor}} {{.Status}}' > $S/x8/docker_ps.txt 2>/dev/null
}

snapshot() {
  local S=$W/snap
  rm -rf $S; mkdir -p $S
  common $S
  case $MACHINE in
    a40) pool5_part $S A40; hf_report $S;;
    a100) pool5_part $S A100;;
    g5090) g5090_part $S; hf_report $S;;
    h200n) h200n_part $S;;
    h100) h100_part $S;;
    x8) x8_part $S;;
  esac
}

push_once() {
  [ -d $W/.git ] || { say "no clone in $W: run setup"; return 1; }
  snapshot
  G checkout -q --orphan tmp_$$ 2>/dev/null || return 1
  G rm -rq --cached . 2>/dev/null
  G add -A snap
  G -c user.name="mwam-$MACHINE" -c user.email="mwam-$MACHINE@localhost" commit -qm "$MACHINE results snapshot $(TZ=Asia/Shanghai date '+%F %T')" || return 1
  G branch -qD $BR 2>/dev/null; G branch -qm $BR
  timeout 300 git -c safe.directory='*' -C $W push -q -f origin $BR 2>> $LOG
}

case "${1:-}" in
  setup)
    [ -n "${2:-}" ] && MACHINE=$2 && BR=results-$MACHINE
    case $MACHINE in a40|a100|h100|h200o|h200n|g5090|x8) ;; *) echo "machine must be one of a40 a100 h100 h200o h200n g5090 x8"; exit 2;; esac
    mkdir -p $W
    [ -d $W/.git ] || git -c safe.directory='*' init -q $W
    echo "$MACHINE" > $W/MACHINE
    G remote get-url origin >/dev/null 2>&1 || G remote add origin $URL
    G config credential.helper "store --file=$W/.git/credentials"
    G config credential.useHttpPath false
    if [ ! -s $W/.git/credentials ]; then
      read -r -p "GitHub user name [FredHuang99]: " U; U=${U:-FredHuang99}
      read -r -s -p "fine-grained token (Contents read/write on FredHuang99/FastWAM; not shown): " TOK; echo
      [ -n "$TOK" ] || { echo "no token: nothing stored"; exit 1; }
      printf 'protocol=https\nhost=github.com\nusername=%s\npassword=%s\n\n' "$U" "$TOK" | G credential approve
      unset TOK; chmod 600 $W/.git/credentials
    fi
    echo "test push to $BR ..."
    if push_once; then echo "OK: $BR pushed ($(G log --oneline -1 | cut -c1-60))"; say "setup OK ($MACHINE)"; else echo "push FAILED (see $LOG); fix the token and run setup again (rm $W/.git/credentials first)"; tail -n 3 $LOG; exit 1; fi
    [ "$MACHINE" = h200n ] && { echo "h200n: the slot jobs push (gaas_run.pbs); nothing is started on the login node"; exit 0; }
    bash $R/scripts/fullft/results_push.sh start
    ;;
  once)
    push_once && { say "pushed"; echo "pushed"; } || { say "push FAILED"; echo "push FAILED (see $LOG)"; }
    # 11-25: exports that missed the (full) HF relay are retried on the container machines (relay_retry.sh, detached)
    case $MACHINE in h100|h200o) [ -f $R/scripts/fullft/relay_retry.sh ] && \
      setsid bash $R/scripts/fullft/relay_retry.sh > /dev/null 2>&1 < /dev/null & ;; esac
    ;;
  start)
    if running; then echo "[push] already running (pid $(cat $PIDF))"; tail -n 3 $LOG; exit 0; fi
    [ -s $W/.git/credentials ] || { echo "[push] run setup first"; exit 1; }
    rm -f $OUT/RESULTS_PUSH_STOP
    setsid bash $R/scripts/fullft/results_push.sh loop "${2:-30}" > /dev/null 2>&1 < /dev/null &
    sleep 3; running && echo "[push] started (pid $(cat $PIDF), every ${2:-30} min, $BR); log $LOG" || echo "[push] FAILED to start"
    ;;
  restart)      # an old loop (before 11-25 it kept its own copy of the code) is stopped at once and a new one started
    if running; then kill "$(cat $PIDF)" 2>/dev/null; sleep 2; rm -f $PIDF; echo "[push] old loop stopped"; fi
    bash $R/scripts/fullft/results_push.sh start "${2:-30}"
    ;;
  loop)
    echo $$ > $PIDF
    M=${2:-30}; say "loop start: every $M min ($BR)"
    while true; do
      [ -f $OUT/RESULTS_PUSH_STOP ] && { say "stop"; rm -f $OUT/RESULTS_PUSH_STOP $PIDF; exit 0; }
      bash $R/scripts/fullft/results_push.sh once > /dev/null 2>&1
      sleep $(( M * 60 ))
    done
    ;;
  status) running && echo "[push] running (pid $(cat $PIDF), $BR)" || echo "[push] NOT running ($BR)"; tail -n 5 $LOG 2>/dev/null;;
  stop) touch $OUT/RESULTS_PUSH_STOP; echo "[push] stop requested";;
  *) echo "usage: results_push.sh setup <machine> | once | start [minutes] | restart [minutes] | status | stop"; exit 2;;
esac
