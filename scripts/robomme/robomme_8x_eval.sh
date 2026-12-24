#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-19 05:3x (Opus; FableAnswer v34 7.8: "one simulator + one policy pair per GPU"): one
# RoboMME closed-loop evaluation on ONE GPU idle for 3 minutes (the shared machine's rule, 12-19 01:50). The same two
# programs as on the A40 / the dual 5090 (src/fastwam/fullft/robomme_policy.py in the mwam-policy image,
# scripts/robomme/robomme_client.py in robomme:582ab30), talking over TCP on 127.0.0.1:47700+GPU with a random key.
#   1 a GPU idle for 3 minutes whose port / policy container is free
#   2 the episodes still to run: all of EPISODES (default 0..NEP-1) minus those already in episodes.jsonl (a run that
#     broke off resumes; FableAnswer 2.6 item 2)
#   3 the policy server (container mwam-pol-g<GPU>), "listening on" within 25 min
#   4 the client on the same GPU; every episode appends one row to episodes.jsonl
#   5 the policy container is stopped if the client left it running; SUMMARY_ALL.json over every row of episodes.jsonl
# Env: CK (export, repo-relative), ROOT (dense / lite root, repo-relative), TASK, DATASET (test | val), EPISODES (""),
#      NEP (50), LABEL, NOISE_SALT (opt.), MAXSTEPS (1300), EXECUTE (8), POLICY_IMG (mwam-policy:latest).
#      MWAM_INFER_SEED (opt.; 12-23, D-1223-1: the H-33 / H-24 inference seed, passed into the policy container as on the A40)
#      MWAM_SENS (opt.; 12-24: one evaluation-time sensitivity change, see robomme_policy.SENS_MODES; passed into the policy container)
#      PIN_GPU (opt.; 12-23: only this GPU, for x8_lane.sh -- one lane per GPU, so two lanes never pick the same card)
# Results: ~/mwam/FastWAM-memory2/outputs/robomme/closed_loop_8x/<LABEL>/ (episodes.jsonl, SUMMARY_ALL.json,
#          policy.log, decisions.jsonl, client.log). Exit 0 = every requested episode has a row.
set -u
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
RES=$(readlink -f $D/FastWAM)
CK=${CK:?CK=<export, repo-relative>}; ROOT=${ROOT:?ROOT=<root, repo-relative>}; TASK=${TASK:?TASK}
DATASET=${DATASET:-test}; NEP=${NEP:-50}; EPISODES=${EPISODES:-$(seq -s ' ' 0 $((NEP - 1)))}
MAXSTEPS=${MAXSTEPS:-1300}; EXECUTE=${EXECUTE:-8}; PIMG=${POLICY_IMG:-mwam-policy:latest}
LABEL=${LABEL:-$(basename "$(dirname "$CK")")_${TASK}_${DATASET}}
CW=/workspace/FastWAM-memory2
IN=outputs/robomme/closed_loop_8x/$LABEL
H=$R/$IN
say() { echo "[8x-eval] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
# 12-19 13:0x: outputs/ belongs to root on this machine (our containers made it; the 10:1x runs failed at mkdir), so the
# run folder is made inside the policy image and handed to this user; the containers still write in it as root
mkdir -p $H 2>/dev/null || docker run --rm -v $R:/r $PIMG bash -c "mkdir -p /r/$IN && chown $(id -u):$(id -g) /r/$IN" \
  || fail "cannot make $H"
[ -f $R/$CK ] || fail "no export $R/$CK"
[ -s $R/$ROOT/NORM_STATS.json ] && [ -s $R/$ROOT/IDENTITY.json ] || fail "no NORM_STATS.json / IDENTITY.json in $R/$ROOT"
docker image inspect $PIMG > /dev/null 2>&1 || fail "no image $PIMG (robomme_setup_8x5090_b.sh)"
todo=""
for e in $EPISODES; do
  grep -q "\"episode\": $e," $H/episodes.jsonl 2>/dev/null || todo="$todo $e"
done
todo=$(echo $todo)
[ -z "$todo" ] && { say "$LABEL: every requested episode already has a row"; exit 0; }
say "$LABEL: $(echo $todo | wc -w) episodes to run ($TASK $DATASET; export $CK; root $ROOT)"

idle_gpu() {
  local ok="" cand i
  for i in $(seq 1 18); do
    cand=$(nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F', ' -v pin="${PIN_GPU:-}" '$2 + 0 < 1000 && $3 + 0 == 0 && (pin == "" || $1 == pin) {print $1}' | sort)
    if [ $i = 1 ]; then ok="$cand"; else ok=$(comm -12 <(echo "$ok") <(echo "$cand")); fi
    [ -z "$ok" ] && return 1
    sleep 10
  done
  for c in $ok; do docker inspect mwam-pol-g$c > /dev/null 2>&1 || { echo $c; return 0; }; done
  return 1
}
G=""
for t in $(seq 1 36); do G=$(idle_gpu) && break; say "no GPU idle for 3 minutes ($t / 36); waiting 5 min"; sleep 300; done
[ -n "$G" ] || fail "no idle GPU for 3 h"
PORT=$((47700 + G)); PC=mwam-pol-g$G
KEY=$(head -c 24 /dev/urandom | od -An -tx1 | tr -d ' \n')
say "GPU $G, port $PORT; code $(git -C $R log --oneline -1 | cut -c1-60)"
docker run -d --rm --name $PC --gpus "device=$G" --network host --ipc host \
  -v $R:$CW -v $RES:/workspace/FastWAM:ro -e MWAM_RPC_KEY=$KEY ${NOISE_SALT:+-e MWAM_NOISE_SALT=$NOISE_SALT} \
  ${MWAM_INFER_SEED:+-e MWAM_INFER_SEED=$MWAM_INFER_SEED} ${MWAM_SENS:+-e MWAM_SENS=$MWAM_SENS} \
  -e PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True -e PYTHONPATH=$CW/src -e HOME=/tmp $PIMG \
  bash -c "cd $CW && exec /opt/mwam/bin/python -m fastwam.fullft.robomme_policy --checkpoint $CK --root $ROOT \
    --socket 127.0.0.1:$PORT --execute $EXECUTE --log $IN --accept-timeout 1200 >> $IN/policy.log 2>&1" > /dev/null \
  || fail "the policy container did not start"
trap 'docker stop -t 20 $PC > /dev/null 2>&1' EXIT
ok=0
for i in $(seq 1 150); do
  tail -n 5 $H/policy.log 2>/dev/null | grep -q "listening on 127.0.0.1:$PORT" && { ok=1; break; }
  docker inspect $PC > /dev/null 2>&1 || break
  sleep 10
done
[ $ok = 1 ] || { tail -n 25 $H/policy.log; fail "the policy server is not listening (log above)"; }
grep -a "\[robomme-policy\]" $H/policy.log | tail -n 3
say "client: episodes $todo"
docker run --rm --gpus "device=$G" --network host --ulimit nofile=65536:65536 \
  -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -e MWAM_RPC_KEY=$KEY \
  -v $R/scripts/robomme:/cl:ro -v $H:/out robomme:582ab30 \
  uv run --no-sync python /cl/robomme_client.py --socket 127.0.0.1:$PORT --task $TASK --dataset $DATASET \
  --episodes $todo --max-steps $MAXSTEPS --out /out >> $H/client.log 2>&1
rc=$?
tail -n 3 $H/client.log
python3 - "$H" "$EPISODES" <<'EOF'
import json, sys
from pathlib import Path
h, want = Path(sys.argv[1]), [int(x) for x in sys.argv[2].split()]
rows = {}
for l in open(h / "episodes.jsonl"):
    if l.strip():
        r = json.loads(l); rows[int(r["episode"])] = r
got = [rows[e] for e in want if e in rows]
s = {"episodes": len(got), "requested": len(want), "success": sum(bool(r["success"]) for r in got),
     "errors": sum(r["status"] == "error" for r in got), "missing": [e for e in want if e not in rows]}
(h / "SUMMARY_ALL.json").write_text(json.dumps(s) + "\n")
print("[8x-eval] SUMMARY_ALL", json.dumps(s))
sys.exit(0 if not s["missing"] else 1)
EOF
st=$?
say "client exit $rc; $( [ $st = 0 ] && echo 'every requested episode has a row' || echo 'episodes missing (rerun resumes)')"
exit $st
