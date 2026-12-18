#!/usr/bin/env bash
# H100 HOST (outside the containers), 12-19 (Opus). Today's CPU work for RoboMME (FableAnswer v34 section 7 items 2, 3,
# 5; the user's 12-19 decisions 1-4), once, in order. CPU only; reads the data, writes only V/audit2 and the status /
# result files below; GPUs and the running encoders are not touched; nothing is deleted.
#   1 checks    (now)  the frame convention of our generated data against the official data (off by one row?);
#                      the instruction token counts (the record sits on the text's padding positions); the A2 reference
#   2 audit v2  waits until scripts/robomme/AUDIT16_V2_REGISTERED.md is in the pulled checkout (the registration comes
#                      first), then (a) the 25 strip episodes: any window off the registered expectation -> STOP, nothing
#                      more runs; (b) the body: 16 tasks, no images, the three candidate event rules and the registered
#                      choice, A1 again; (c) B3 on every episode of the five image tasks (about 5 h, as v1)
# Results (also copied to outputs/fullft, so the results snapshot carries them): ROBOMME16_OFFBYONE.json,
# ROBOMME16_TOKENS.json, A2_REF.json, AUDIT16_V2_PRECHECK.json, AUDIT16_V2.json, AUDIT16_V2_B3.json; status lines in
# outputs/fullft/ROBOMME16_AUDIT2_H100.txt.
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_h100_1219.sh > ~/robomme_h100_1219.sh && nohup bash ~/robomme_h100_1219.sh > ~/robomme_h100_1219.log 2>&1 &
#   tail -n 20 ~/robomme_h100_1219.log
set -u
C=mwam-h100n
R=/workspace/FastWAM-memory2
V=/mnt/hf/robomme16
IMG=robomme:582ab30
VF="--volumes-from $C"
OUT=$R/outputs/fullft
ST=$OUT/ROBOMME16_AUDIT2_H100.txt
REG=scripts/robomme/AUDIT16_V2_REGISTERED.md
H=$HOME/robomme16
mkdir -p $H
X() { docker exec $C bash -c "$1"; }
say() { local m="[h100-1219] $(date '+%F %T') $*"; echo "$m"; echo "$m" | docker exec -i $C bash -c "cat >> $ST"; }
fail() { say "FAILED: $*"; exit 1; }
pull() { X "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1; }
tools() { X "mkdir -p $V/tools2 $V/audit2 && cp $R/scripts/robomme/robomme_audit16_v2.py $R/scripts/robomme/robomme_audit16.py $R/scripts/robomme/robomme_checks_1219.py $R/src/fastwam/fullft/robomme_events_v4.py $V/tools2/"; }
publish() { X "test -s $V/audit2/$1 && cp $V/audit2/$1 $OUT/$1" || say "no $1 to publish"; }
relay() { grep -E "^\[(checks|audit16v2)\]" "$1" | while IFS= read -r l; do say "$l"; done; }

command -v docker > /dev/null || fail "no docker on this host"
[ "$(docker inspect -f '{{.State.Running}}' $C 2>/dev/null)" = true ] || fail "$C is not running"
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG"
pull; tools || fail "copy the tools inside $C"
say "start: code $(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-70)"

# ---- 1 checks
X "cd $V/tools2 && /opt/mwam/bin/python robomme_checks_1219.py offbyone --official $V/convert_v4 --gen $V/gen16/convert_v4 --out $V/audit2/ROBOMME16_OFFBYONE.json" > $H/CHECKS_offbyone.log 2>&1 \
  || say "off-by-one check failed: $(tail -n 3 $H/CHECKS_offbyone.log | tr '\n' ' ')"
relay $H/CHECKS_offbyone.log; publish ROBOMME16_OFFBYONE.json
X "cd $V/tools2 && /opt/mwam/bin/python robomme_checks_1219.py tokens --dense $V/dense --out $V/audit2/ROBOMME16_TOKENS.json" > $H/CHECKS_tokens.log 2>&1 \
  || say "token count failed: $(tail -n 3 $H/CHECKS_tokens.log | tr '\n' ' ')"
relay $H/CHECKS_tokens.log; publish ROBOMME16_TOKENS.json
docker run --rm $VF $IMG uv run --no-sync python $V/tools2/robomme_checks_1219.py a2ref --data $V/data --out $V/audit2/A2_REF.json > $H/CHECKS_a2ref.log 2>&1 \
  || say "A2 reference failed: $(tail -n 3 $H/CHECKS_a2ref.log | tr '\n' ' ')"
relay $H/CHECKS_a2ref.log; publish A2_REF.json
say "checks done"

# ---- 2 audit v2 (after its registration)
n=0
until X "test -s $R/$REG"; do
  [ $((n % 6)) = 0 ] && say "waiting for $REG (the registration comes before the run); checking every 10 min"
  n=$((n + 1)); sleep 600; pull
done
pull; tools || fail "copy the tools inside $C"
say "registration in the checkout: $(X "git -c safe.directory='*' -C $R log -1 --format='%h %ci' -- $REG"); code $(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-60)"
say "audit v2 (a): the 25 strip episodes"
docker run --rm $VF $IMG uv run --no-sync python $V/tools2/robomme_audit16_v2.py --data $V/data --out $V/audit2 --part precheck > $H/AUDIT2_precheck.log 2>&1
rc=$?
relay $H/AUDIT2_precheck.log; publish AUDIT16_V2_PRECHECK.json
if [ $rc != 0 ]; then
  [ $rc = 3 ] && say "STOP: a window of the 25 strip episodes differs from the registered expectation; nothing more runs (AUDIT16_V2_PRECHECK.json)" \
              || say "STOP: the precheck failed (exit $rc): $(tail -n 3 $H/AUDIT2_precheck.log | tr '\n' ' ')"
  exit 3
fi
say "audit v2 (b): the body, 16 tasks"
docker run --rm $VF $IMG uv run --no-sync python $V/tools2/robomme_audit16_v2.py --data $V/data --out $V/audit2 --part body > $H/AUDIT2_body.log 2>&1 \
  || fail "audit v2 body: $(tail -n 3 $H/AUDIT2_body.log | tr '\n' ' ')"
relay $H/AUDIT2_body.log; publish AUDIT16_V2.json
say "audit v2 (c): B3 on every episode of the five image tasks (about 5 h)"
docker run --rm $VF $IMG uv run --no-sync python $V/tools2/robomme_audit16_v2.py --data $V/data --out $V/audit2 --part b3 > $H/AUDIT2_b3.log 2>&1 \
  || fail "audit v2 b3: $(tail -n 3 $H/AUDIT2_b3.log | tr '\n' ' ')"
relay $H/AUDIT2_b3.log; publish AUDIT16_V2_B3.json
say "done"
