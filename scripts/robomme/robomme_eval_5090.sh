#!/usr/bin/env bash
# mwam5090 (inside), 12-01 (Opus; plan v23 automation item 7): one RoboMME evaluation through the resident client
# (robomme_daemon.py in RoboMME's own image, started once by the user; it shares mwam5090's network namespace). A 5090
# queue task (gpu1): no host step. The closed loop itself is robomme_closed_loop_5090.sh's (the same policy server and
# the same client code, robomme_client.py, which the server hands to the resident stub); only the launch differs.
#   1 the resident client is up (robomme_presence.py: its ping on port PORT+1 within 60 s, checked while holding the
#     port's lock; 12-16), else wait and retry
#   2 the export: CK, or RUN + TAG fetched from the relay (export_fetch.sh, sha256)
#   3 the policy server with the job (task, dataset test, episodes, max_steps, label); the client connects, runs the
#     episodes and sends each row back; the server writes outputs/robomme/closed_loop/<LABEL>/episodes.jsonl,
#     SUMMARY.json, decisions.jsonl, policy.log and exits; no client within 20 min -> exit 4
# Env: CK | RUN TAG; TASK (PickXtimes); EPISODES ("" = all test episodes; "0 1" for a smoke); MAXSTEPS (1300);
#      EXECUTE (8); LABEL (<export folder>_<TASK>); PORT (47613); GPU (the queue's); NOISE_SALT (MWAM_NOISE_SALT, opt.)
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
PY=/opt/mwam/bin/python
TASK=${TASK:-PickXtimes}; EPISODES=${EPISODES:-}; MAXSTEPS=${MAXSTEPS:-1300}; EXECUTE=${EXECUTE:-8}; PORT=${PORT:-47613}
say() { echo "[robomme-eval] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
say "checkout $(git -c safe.directory='*' log --oneline -1 | cut -c1-60); GPU ${GPU:-?}"
# 12-16 21:4x (C2): the presence check moved inside the port's lock (below). Before, a second evaluation checked while
# the client was busy with the first one (a busy client sends no ping), got no ping and stopped: 7 evaluations lost
# their 3 attempts on 12-16 this way (card 54's BinFill e5 among them).
if [ -z "${CK:-}" ]; then
  RUN=${RUN:?CK or RUN + TAG}; TAG=${TAG:?TAG}
  RUN=$RUN TAG=$TAG POLL=60 bash scripts/fullft/export_fetch.sh || { say "export $RUN $TAG not fetched"; exit 1; }
  CK=$F/exports/${RUN}_${TAG}/export_${TAG}.pt
fi
[ -f "$CK" ] || { say "no export $CK"; exit 1; }
LABEL=${LABEL:-$(basename "$(dirname "$CK")")_${TASK}}
IN=$R/outputs/robomme/closed_loop/$LABEL
mkdir -p $IN
# 12-16 (Opus; E2 fix step 2): a run in which no episode ran or the client reported a client-level error (a row with
# episode -1: the environment could not be built, e.g. "vk::createInstanceUnique: ErrorIncompatibleDriver" when the
# resident client's container has lost its renderer) is NOT a result: its folder is moved to <label>_void<time> (never
# deleted) and the evaluation is retried every 15 min, for at most WAIT_CLIENT_H hours (default 6), so a chain does not
# burn its attempts while the user restarts the client. An existing folder of that kind is moved the same way.
WAIT_CLIENT_H=${WAIT_CLIENT_H:-6}
client_failed() {   # exit 0 = the run in folder $1 is a client-level failure
  $PY - "$1" <<'EOF'
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
s = json.loads((d / "SUMMARY.json").read_text())
rows = [json.loads(x) for x in open(d / "episodes.jsonl") if x.strip()] if (d / "episodes.jsonl").exists() else []
sys.exit(0 if int(s.get("episodes") or 0) == 0 or any(r.get("episode") == -1 for r in rows) else 1)
EOF
}
void_run() {
  local v=${IN}_void$(date +%s)
  mv $IN $v && mkdir -p $IN
  VOIDED=$v
  say "CLIENT FAILURE in $LABEL ($(grep -h -o 'RuntimeError[^\\]*' $v/episodes.jsonl 2>/dev/null | head -n 1 | cut -c1-120)): moved to $v"
}
if [ -s $IN/SUMMARY.json ]; then
  if client_failed $IN; then void_run
  else say "$LABEL already has SUMMARY.json: $(tr -d '\n ' < $IN/SUMMARY.json)"; exit 0; fi
fi
rm -f $IN/episodes.jsonl
# 12-15 (paper prep E2): NULL_EVENT (optional JSON, robomme_client.null_actions) goes into the job; unset = as before
# 12-19 (RoboMME 16 tasks): DATASET (test | val; default test, as before) and ROOT (the dense root whose NORM_STATS /
# IDENTITY the server reads; default the server's own, as before)
JOB=$($PY -c 'import json, sys; e = sys.argv[3].split(); j = {"task": sys.argv[1], "dataset": sys.argv[6],
"episodes": [int(x) for x in e] or None, "max_steps": int(sys.argv[2]), "label": sys.argv[4]}
if sys.argv[5].strip(): j["null_event"] = json.loads(sys.argv[5])
print(json.dumps(j))' "$TASK" "$MAXSTEPS" "$EPISODES" "$LABEL" "${NULL_EVENT:-}" "${DATASET:-test}")
say "job $JOB; export $CK"
# 12-15 (paper prep E2): one resident client = one evaluation at a time across chains (card 54's and E2's); wait for
# the port's lock with a line every 5 min (the queue stops tasks silent for 120 min)
# 12-15 18:4x: registered verdicts first -- a LOW_PRIORITY=1 evaluation (paper prep E2) also waits while any other
# evaluation has announced that it is waiting (a .want file), so card 54's chain is not starved by E2's long chain
# 12-21 11:3x (user 11:16, A40 in parallel): a POOL of resident clients, one port each, from scripts/robomme/
# a40_clients.txt ("<container> <port> <render GPU>"; the A40 host watchdog keeps those containers). The evaluation
# takes the first port whose lock is free AND whose client pings (presence, inside that lock as before); none ->
# wait 5 min and look again. PORTS (env) overrides; with no list it is PORT alone, as before.
PORTS=${PORTS:-$(grep -v '^#' scripts/robomme/a40_clients.txt 2>/dev/null | awk 'NF >= 3 {print $2}' | tr '\n' ' ')}
PORTS=${PORTS:-$PORT}
WANT=/tmp/robomme_eval_pool.want.$$
# 12-23 19:0x (Opus): hold the queue's GPU from the start. On a crowded A40 (12-23: other users' jobs on all 8 cards)
# the pool starts us on a GPU that has been empty for 180 s, but the GPU then stays empty while we wait for a client and
# load the model, and another user's job lands on it (e3 BinFill: OOM 2 and 9 min after the start, 2 attempts burnt).
# A small process holds HOLD_MIB (default 30000, the tasks' need_mib) on our GPU until the policy server starts; the
# server reserves the same amount first thing (MWAM_GPU_RESERVE_MIB, kept in PyTorch's cache). Memory only: the model,
# the noise and every number are unchanged. A hold that fails is logged and ignored. HOLD_MIB=0 = off.
HOLD_MIB=${HOLD_MIB:-30000}
HOLD_STOP=/tmp/robomme_hold_stop.$$
HOLD_PID=""
hold_gpu() {
  [ "$HOLD_MIB" -gt 0 ] && [ -z "$HOLD_PID" ] || return 0
  rm -f $HOLD_STOP
  CUDA_VISIBLE_DEVICES=${GPU:-1} $PY - $HOLD_MIB $HOLD_STOP > /tmp/robomme_hold.$$.log 2>&1 <<'EOF' &
import os, sys, time
import torch
try:
    x = torch.empty(int(sys.argv[1]) << 20, dtype=torch.uint8, device="cuda")
except Exception as e:
    print(f"[gpu-hold] not held: {type(e).__name__}: {str(e)[:200]}", flush=True)
    sys.exit(0)
print(f"[gpu-hold] holding {sys.argv[1]} MiB", flush=True)
t = time.time()
while not os.path.exists(sys.argv[2]) and time.time() - t < 8 * 3600:
    time.sleep(1)
EOF
  HOLD_PID=$!
}
release_gpu() {
  [ -n "$HOLD_PID" ] || return 0
  touch $HOLD_STOP
  for k in $(seq 60); do kill -0 $HOLD_PID 2> /dev/null || break; sleep 1; done
  wait $HOLD_PID 2> /dev/null
  HOLD_PID=""
  rm -f $HOLD_STOP
  say "$(head -n 1 /tmp/robomme_hold.$$.log 2> /dev/null)"
}
trap 'touch $HOLD_STOP' EXIT
T0=$(date +%s); try=1
while :; do
  hold_gpu
  [ "${LOW_PRIORITY:-0}" = 1 ] || touch $WANT
  while :; do
    got=""; down=""
    if [ "${LOW_PRIORITY:-0}" = 1 ] && ls /tmp/robomme_eval_*.want.* > /dev/null 2>&1; then
      say "low priority: a registered evaluation is waiting for a client"
    else
      for p in $PORTS; do
        exec 9> /tmp/robomme_eval_$p.lock
        flock -n 9 || continue
        # the client is idle (no other evaluation holds this port): it pings every 10 s; none within 60 s = down
        if $PY scripts/robomme/robomme_presence.py --port $((p + 1)) --wait 60; then got=$p; break; fi
        flock -u 9; down="$down $p"
      done
    fi
    [ -n "$got" ] && break
    if [ -n "$down" ]; then
      say "no free client up (down:$down; the A40 host watchdog restarts clients); waiting 5 min"
      [ $(( $(date +%s) - T0 )) -ge $(( WAIT_CLIENT_H * 3600 )) ] && { say "no client after $WAIT_CLIENT_H h: stop"; rm -f $WANT; exit 1; }
    else
      say "waiting for a RoboMME client (every port of: $PORTS is busy)"
    fi
    sleep 300
  done
  rm -f $WANT
  PORT=$got
  say "resident client is up"
  release_gpu
  env ${NOISE_SALT:+MWAM_NOISE_SALT=$NOISE_SALT} MWAM_GPU_RESERVE_MIB=$HOLD_MIB MWAM_RPC_KEY=mwam-robomme-resident CUDA_VISIBLE_DEVICES=${GPU:-1} PYTHONPATH=src \
    PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True $PY -m fastwam.fullft.robomme_policy --checkpoint "$CK" \
    ${ROOT:+--root "$ROOT"} --socket 127.0.0.1:$PORT --execute $EXECUTE --log $IN --job "$JOB" --accept-timeout 1200 > $IN/policy.log 2>&1
  rc=$?
  flock -u 9
  grep "\[robomme-policy\]" $IN/policy.log | tail -n 8
  [ $rc -eq 0 ] && [ -s $IN/SUMMARY.json ] || { say "FAILED (server exit $rc; $IN/policy.log)"; tail -n 20 $IN/policy.log; exit 1; }
  client_failed $IN || break
  void_run
  # 12-23 15:0x (Opus): a CUDA out-of-memory error is not a broken client: another process (another user's job that
  # started on this GPU right after ours) holds the memory, and waiting here keeps loading our model onto their GPU every
  # 15 min (A40 12-23: RouteStick on GPU 4, 8 voids 12:42-14:41). So exit non-zero: the pool retries the task on a GPU
  # that has been empty for free_seconds (the voided folder is kept, as for any void).
  if grep -qsE 'CUDA out of memory|OutOfMemoryError|reserved by PyTorch but unallocated' $VOIDED/episodes.jsonl $VOIDED/policy.log; then
    say "CUDA out of memory on GPU ${GPU:-1} (another process holds its memory): leave this GPU; the pool retries on an empty one"
    exit 1
  fi
  [ $(( $(date +%s) - T0 )) -ge $(( WAIT_CLIENT_H * 3600 )) ] && { say "the resident client still fails after $WAIT_CLIENT_H h (try $try): stop"; exit 1; }
  for k in 1 2 3; do sleep 300; say "waiting 15 min for the resident client to be fixed (try $try failed on port $PORT; the A40 host watchdog restarts it)"; done
  try=$((try + 1))
done
cp $IN/SUMMARY.json $F/ROBOMME_${LABEL}.json      # the results snapshot carries outputs/fullft/*.json
say "SUMMARY $(tr -d '\n ' < $IN/SUMMARY.json)"
