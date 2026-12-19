#!/usr/bin/env bash
# H100 HOST, 12-18 01:1x (Opus): after robomme_encode_h100.sh -- normalise the RoboMME 16-task roots and put them on the
# cache relay for the new H200 (which takes each one, checks it, and deletes the relay copy: robomme_fetch_h200.sh;
# user 12-18 00:38 approved). CPU / network only, inside mwam-h100n; never touches a root an encoder is writing.
#   1 every official root, once encoded: robomme_norm.py --stats-only (its own train split; angle-wrap check)
#   2 all 16 there: robomme_norm_pool.py -> V/dense/NORM16_STATS.json, the ONE normaliser of the † model (card 54's
#     rule: the official data's statistics for every root, official and generated; the A40's evaluation de-normalises
#     with the same file). Computed once, never again (its sha256 is in every root's CACHE.json). A STOP here (angle
#     wraps) stops this script: how to unwrap is decided after seeing them.
#   3 each root, once encoded and not being written: robomme_norm.py --stats-from NORM16_STATS.json (own statistics
#     kept beside), then cache_relay.py put. Generated roots go up in two parts: dense_robomme_g16_<T>_v1 when its first
#     200 are encoded, dense_robomme_g16_<T>_v1__rest (only the new files: --known) when all 400 are; a root encoded in
#     full before its first put goes up once. Official first, then first parts, then rests; one upload at a time.
# Every 10 min until all is up (DONE) or HOURS (96). Status: mwam-h100n:outputs/fullft/ROBOMME16_RELAY_H100.txt.
#   docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_relay_h100.sh > ~/robomme_relay_h100.sh && nohup bash ~/robomme_relay_h100.sh > ~/robomme_relay_h100.log 2>&1 &
#   tail -n 20 ~/robomme_relay_h100.log
set -u
# 12-20 05:0x: a failed put no longer ends the round (VideoRepick's rest failed every 5 min from 03:48 and starved
# InsertPeg / SwingXtimes behind it): the next root is tried; a round where every put failed sleeps 10 min.
C=mwam-h100n
R=/workspace/FastWAM-memory2
V=${V:-/mnt/hf/robomme16}
LIMIT=${LIMIT:-200}
HOURS=${HOURS:-96}
OFF=${OFF:-"BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"}
GEN=${GEN:-"ButtonUnmask PatternLock StopCube VideoPlaceButton VideoPlaceOrder VideoRepick VideoUnmask ButtonUnmaskSwap InsertPeg MoveCube PickHighlight RouteStick SwingXtimes VideoUnmaskSwap"}
POOL=$V/dense/NORM16_STATS.json
STATUS=$R/outputs/fullft/ROBOMME16_RELAY_H100.txt
say() { echo "[robomme-relay-h100] $(date '+%F %T') $*"; }
X() { docker exec $C bash -c "$1"; }
PY="cd $R && PYTHONPATH=src /opt/mwam/bin/python"
HFPY="cd $R && \$( [ -x /opt/hf-tools/bin/python ] && echo /opt/hf-tools/bin/python || echo /opt/mwam/bin/python)"
[ "$(docker inspect -f '{{.State.Running}}' $C 2>/dev/null)" = true ] || { echo "$C is not running"; exit 1; }
X "cd $R && git -c safe.directory='*' pull -q --ff-only origin memory2" > /dev/null 2>&1
X "test -s $R/scripts/robomme/robomme_norm_pool.py && test -s $R/scripts/fullft/cache_relay.py" || { say "FAILED: code missing in $C"; exit 1; }
X "mkdir -p $V/logs"

dst() { [ $1 = off ] && echo $V/dense/dense_robomme_off_$2_v1 || echo $V/dense/dense_robomme_g16_$2_v1; }
name() { basename $(dst $1 $2); }
rows() { X "python3 -c \"import json,sys; print(len(json.load(open(sys.argv[1]))))\" $1/RECORDS.json 2>/dev/null || echo 0"; }
rc_ok() { [ "$(X "cat $V/logs/encode_$1_$2.rc 2>/dev/null")" = 0 ]; }       # that encode job ended well
busy() {   # 0 if an encoder is writing this root now
  X "cd $R && /opt/mwam/bin/python scripts/robomme/encode_running.py" 2>/dev/null | awk -v k=$1 -v t=$2 \
    'BEGIN {f = 1} ($2 == "off") == (k == "off") && $3 == t {f = 0} END {exit f}'
}
encoded() {   # kind task -> 0 if the root is fully encoded for that stage and nobody writes it
  local d; d=$(dst $1 $2)
  busy $1 $2 && return 1
  local n c; n=$(rows $d); c=$(X "find $d/cache -name COMPLETE.json 2>/dev/null | wc -l")
  [ "$n" -gt 0 ] && [ "$c" = "$n" ] || return 1
  case $1 in off) rc_ok off $2;; g200) rc_ok g200 $2 || rc_ok gen $2;; gen) rc_ok gen $2;; esac
}
normed() {    # root -> 0 if CACHE.json carries the pooled sha and the episode count of RECORDS.json
  X "python3 - $1 $POOL <<'EOF'
import json, sys
from pathlib import Path
d, pool = Path(sys.argv[1]), json.load(open(sys.argv[2]))
c = json.loads((d / 'CACHE.json').read_text()) if (d / 'CACHE.json').exists() else {}
n = len(json.loads((d / 'RECORDS.json').read_text()))
sys.exit(0 if c.get('norm_sha256') == pool['sha256'] and c.get('episodes') == n else 1)
EOF"
}
norm_apply() {   # root log -> normalise with the pool (own stats first saved once as NORM_STATS_OWN.json if it has them)
  local d=$1
  X "test -s $d/NORM_STATS.json && ! grep -q borrowed_from $d/NORM_STATS.json && [ ! -e $d/NORM_STATS_OWN.json ] && cp $d/NORM_STATS.json $d/NORM_STATS_OWN.json; true"
  X "$PY scripts/robomme/robomme_norm.py --root $d --stats-from $POOL >> $V/logs/$2 2>&1"
}
put() {          # root relay-name [known] -> 0 when the relay has it
  local known=""; [ -n "${3:-}" ] && known="--known $3"
  X "$HFPY scripts/fullft/cache_relay.py put $1 --name $2 $known >> $V/logs/relay_put_$2.log 2>&1"
}
relayed() { X "test -s $1/.relayed_$2.json"; }
report() {
  { echo "== robomme_relay_h100 $(date '+%F %T'); pool: $(X "python3 -c \"import json; print(json.load(open('$POOL'))['sha256'][:16])\"" 2>/dev/null || echo 'not yet')"
    tail -n 8 $HOME/robomme_relay_h100.log 2>/dev/null
    echo "== root | episodes | normalised with the pool | on the relay"
    for t in $OFF; do d=$(dst off $t); echo "off $t | $(rows $d) | $(normed $d > /dev/null 2>&1 && echo yes || echo no) | $(relayed $d $(name off $t) && echo yes || echo no)"; done
    for t in $GEN; do d=$(dst gen $t); n=$(name gen $t); echo "g16 $t | $(rows $d) | $(normed $d > /dev/null 2>&1 && echo yes || echo no) | $(relayed $d $n && echo first) $(relayed $d ${n}__rest && echo rest)"; done
  } > /tmp/robomme_relay_h100_status.txt 2>&1
  docker exec -i $C bash -c "cat > $STATUS" < /tmp/robomme_relay_h100_status.txt
}

say "start on $(hostname); code $(X "git -c safe.directory='*' -C $R log --oneline -1" | cut -c1-50); pool $POOL"
T0=$(date +%s); TP=0
while [ $(( $(date +%s) - T0 )) -lt $(( HOURS * 3600 )) ]; do
  # 1 own statistics of each encoded official root (once)
  if ! X "test -s $POOL"; then
    have=0
    for t in $OFF; do
      d=$(dst off $t)
      if X "test -s $d/NORM_STATS.json || test -s $d/NORM_STATS_OWN.json"; then have=$((have + 1)); continue; fi
      encoded off $t || continue
      say "official $t: own statistics (--stats-only)"
      X "$PY scripts/robomme/robomme_norm.py --root $d --stats-only >> $V/logs/norm_off_$t.log 2>&1"
      X "tail -n 2 $V/logs/norm_off_$t.log" | sed 's/^/    /'
      X "test -s $d/NORM_STATS.json" && have=$((have + 1))
    done
    # 2 the pool, once all 16 have theirs
    if [ $have = $(echo $OFF | wc -w) ]; then
      roots=""; for t in $OFF; do roots="$roots $(dst off $t)"; done
      if X "$PY scripts/robomme/robomme_norm_pool.py --roots $roots --out $POOL > $V/logs/norm_pool.log 2>&1"; then
        say "pool written: $(X "tail -n 3 $V/logs/norm_pool.log" | tr '\n' ' ')"
      else
        say "FAILED: the pool stopped -- $(X "grep STOP $V/logs/norm_pool.log | head -n 4" | tr '\n' ' ') (a decision is needed; nothing normalised)"
        report; exit 1
      fi
    fi
  fi
  # 3 normalise + put, one root at a time: official, then first parts, then rests
  if X "test -s $POOL"; then
    did=0
    for t in $OFF; do
      d=$(dst off $t); n=$(name off $t)
      relayed $d $n && continue
      encoded off $t || continue
      normed $d || { say "official $t: normalise with the pool"; norm_apply $d norm_off_$t.log || { say "official $t: normalisation FAILED (log $V/logs/norm_off_$t.log)"; continue; }; }
      say "official $t: put $n ($(X "du -sh $d | cut -f1"))"
      if put $d $n; then say "official $t: on the relay"; did=1; break; else say "official $t: put failed (log relay_put_$n.log); try the next root"; fi
    done
    if [ $did = 0 ]; then
      for t in $GEN; do
        d=$(dst gen $t); n=$(name gen $t)
        relayed $d $n && continue
        if encoded gen $t; then stage=all; elif encoded g200 $t; then stage=first; else continue; fi
        normed $d || { say "generated $t: normalise with the pool"; norm_apply $d norm_g16_$t.log || { say "generated $t: normalisation FAILED"; continue; }; }
        say "generated $t: put $n ($stage, $(rows $d) episodes, $(X "du -sh $d | cut -f1"))"
        if put $d $n; then say "generated $t: on the relay"; did=1; break; else say "generated $t: put failed (log relay_put_$n.log); try the next root"; fi
      done
    fi
    if [ $did = 0 ]; then
      for t in $GEN; do
        d=$(dst gen $t); n=$(name gen $t)
        relayed $d $n || continue
        relayed $d ${n}__rest && continue
        encoded gen $t || continue
        [ "$(X "python3 -c \"import json; print(len(json.load(open('$d/.relayed_$n.json'))['files']))\"")" -lt "$(X "find $d -type f ! -name '.*' | wc -l")" ] || { X "cp $d/.relayed_$n.json $d/.relayed_${n}__rest.json"; continue; }
        normed $d || { say "generated $t: normalise the rest with the pool"; norm_apply $d norm_g16_$t.log || { say "generated $t: normalisation FAILED"; continue; }; }
        say "generated $t: put ${n}__rest (only the files the new H200 does not have)"
        if put $d ${n}__rest $d/.relayed_$n.json; then say "generated $t: rest on the relay"; did=1; break; else say "generated $t: rest put failed (log relay_put_${n}__rest.log); try the next root"; fi
      done
    fi
    # all up?
    left=0
    for t in $OFF; do relayed $(dst off $t) $(name off $t) || left=$((left + 1)); done
    for t in $GEN; do d=$(dst gen $t); n=$(name gen $t); relayed $d $n && relayed $d ${n}__rest || left=$((left + 1)); done
    [ $left = 0 ] && { report; say "DONE: all roots on the relay ($(echo $OFF | wc -w) official, $(echo $GEN | wc -w) generated in full)"; exit 0; }
  fi
  if [ $(( $(date +%s) - TP )) -ge 1800 ]; then TP=$(date +%s); report; fi
  [ ${did:-0} = 1 ] || sleep 600
done
report; say "stopped after $HOURS h"
