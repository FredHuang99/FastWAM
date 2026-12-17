#!/usr/bin/env bash
# 5090 HOST, 12-18 00:5x (Opus): copy the 14 generated tasks' conversion (GD/convert_v4/<Task>, 633 GB) to the H100,
# into mwam-h100n's volume (V/gen16/convert_v4/<Task>) -- in place of robomme_gen16_to_h100.sh (stop that one first).
# Why: the 5090 reaches the H100 at ~3.2 MB/s in all (12-17 23:42), so the whole copy takes ~55 h. This one
#   1 sends each task's first FIRST (200) episodes -- RECORDS.json order, the order robomme_encode.py --limit takes;
#     the generator cycles easy, easy, medium, hard, so any 200 in a row keep the 50 / 25 / 25 mix -- for every task
#     (smallest first) before any task's rest, and marks them .transferred_200, so the H100 can encode 200 per task
#     (the pre-registered fallback) about a day earlier;
#   2 then the rest, task by task, and marks .transferred (every file here is there with the same size), as before;
#   3 is resumable by FILE: it asks the H100 which files it already has (name + size) and sends only the others, in
#     chunks of CHUNK_MB (2 GB, ~10 min), so a cut costs at most one chunk; a file cut halfway has the wrong size and
#     is sent again. What the old script already copied is kept.
# A failed chunk is retried TRIES times, 60 s apart, while the ssh connection is open; if that connection is gone,
# it stops and says so (you reopen it, then start this again; it carries on). Nothing is deleted on either side.
#   pkill -f robomme_gen16_to_h100.sh; pkill -f 'tar -C /root/robomme16_gen/convert_v4'      (the old copy, if running)
#   DEST="-p 5013 heyang@ncl-cr3.ddns.comp.nus.edu.sg" nohup bash ~/robomme_gen16_send.sh > ~/robomme_gen16_send.log 2>&1 &
#   tail -n 20 ~/robomme_gen16_send.log
# Ends with DONE or FAILED.
set -u
DEST=${DEST:?DEST=<ssh options and user@host of the H100>}
GD=${GD:-$HOME/robomme16_gen}
C=${C:-mwam-h100n}
V=${V:-/mnt/hf/robomme16}
FIRST=${FIRST:-200}
CHUNK_MB=${CHUNK_MB:-2000}
TRIES=${TRIES:-5}
SSH=${SSH:-"ssh -o ControlPath=$HOME/.ssh/cm-robomme16 -o BatchMode=yes -o ServerAliveInterval=60"}
ROOT=$V/gen16/convert_v4
W=$(mktemp -d)
say() { echo "[robomme16-send] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
RX() { $SSH $DEST "docker exec $C $1" < /dev/null; }    # a plain command inside mwam-h100n (no nested quotes)
gb() { awk -v b=$1 'BEGIN {printf "%.1f GB", b / 1e9}'; }
open_conn() { $SSH -O check $DEST > /dev/null 2>&1; }
[ -d $GD/convert_v4 ] || fail "no $GD/convert_v4"
open_conn || fail "no open ssh connection to $DEST: first run  ssh -fN -o ControlMaster=yes -o ControlPath=~/.ssh/cm-robomme16 -o ControlPersist=12h $DEST"
RX "mkdir -p $ROOT" && RX "test -d $ROOT" || fail "cannot reach $C on $DEST or create $ROOT there"

want() {   # task phase -> "path size" (paths under GD/convert_v4) in sending order: the task's own files, then episodes
  local t=$1 d=$GD/convert_v4/$1 f x
  find $d -maxdepth 1 -type f ! -name '*.tmp.npz' -printf "$t/%P %s\n" | sort
  grep -o '"file": *"[^"]*"' $d/RECORDS.json | sed 's/.*"\([^"]*\)"$/\1/' | { [ $2 = first ] && head -n $FIRST || cat; } |
    while read -r f; do for x in $f ${f%.npz}.json; do
      [ -f $d/$x ] && printf '%s/%s %s\n' $t $x $(stat -c %s $d/$x) || echo "MISSING $t/$x"; done; done
  [ $2 = first ] || find $d -mindepth 2 -type f ! -name '*.tmp.npz' -printf "$t/%P %s\n" | sort
}
have() { RX "find $ROOT/$1 -type f -printf '%P %s\n'" 2>/dev/null | sed "s|^|$1/|"; }
missing() { awk 'FILENAME == ARGV[1] {h[$1] = $2; next} !(($1 in h) && h[$1] == $2) && !s[$1]++' $W/have $W/want; }
mark() { RX "touch $ROOT/$1/$2"; }

TASKS=$(du -s $GD/convert_v4/*/ | sort -n | awk '{print $2}' | xargs -n 1 basename)
say "start: $(du -sh $GD/convert_v4 | cut -f1) here; to $DEST:$C:$ROOT ($(RX "df -h $V" | tail -n 1 | awk '{print $4}') free there); first $FIRST episodes of every task, then the rest; chunks of $CHUNK_MB MB"
T0=$(date +%s); TP=$T0; SENT=0
for phase in first rest; do
  # how much this phase still has to send (asks the H100 once per task)
  : > $W/plan
  for t in $TASKS; do
    [ -s $GD/convert_v4/$t/RECORDS.json ] || { say "$t: no RECORDS.json here (conversion incomplete); skipped"; continue; }
    RX "test -e $ROOT/$t/.transferred" && continue
    [ $phase = first ] && RX "test -e $ROOT/$t/.transferred_$FIRST" && continue
    want $t $phase > $W/want; grep -q '^MISSING' $W/want && fail "$t: $(grep -m 1 '^MISSING' $W/want) (RECORDS.json lists it)"
    have $t > $W/have
    echo "$t $(missing | awk '{s += $2} END {print s + 0}')" >> $W/plan
  done
  todo=$(awk '{s += $2} END {print s + 0}' $W/plan)
  say "phase $phase: $(wc -l < $W/plan) task(s), $(gb $todo) to send [estimate at 3.2 MB/s: $(awk -v b=$todo 'BEGIN {printf "%.1f", b / 3.2e6 / 3600}') h]"
  while read -r t left <&3; do
    t1=$(date +%s); b1=0
    for round in $(seq 1 $TRIES); do
      want $t $phase > $W/want; have $t > $W/have; missing > $W/miss
      [ -s $W/miss ] || break
      # chunks of about CHUNK_MB, in sending order (a fresh folder per round)
      CH=$(mktemp -d -p $W)
      awk -v c=$((CHUNK_MB * 1000000)) -v w=$CH '{if (s + $2 > c && s > 0) {n++; s = 0} s += $2; print $1 > (w "/chunk_" sprintf("%05d", n))}' $W/miss
      ok=1
      for ch in $CH/chunk_*; do
        cb=$(awk 'FILENAME == ARGV[1] {h[$1] = $2; next} ($1 in h) {s += h[$1]} END {print s + 0}' $W/miss $ch)
        if tar -C $GD/convert_v4 -cf - -T $ch | $SSH $DEST "docker exec -i $C tar -xf - -C $ROOT"; then
          b1=$((b1 + cb)); SENT=$((SENT + cb))
        else
          ok=0; say "$t: a chunk stopped (round $round of $TRIES)"; break
        fi
        if [ $(( $(date +%s) - TP )) -ge 1800 ]; then
          TP=$(date +%s); el=$(( TP - T0 ))
          say "progress: phase $phase, $t: $(gb $b1) of $(gb $left) for this task; $(gb $SENT) sent since start, $(awk -v b=$SENT -v s=$el 'BEGIN {printf "%.2f", b / 1e6 / (s > 0 ? s : 1)}') MB/s"
        fi
      done
      [ $ok = 1 ] && continue
      open_conn || fail "$t: the ssh connection is gone: reopen it (ssh -fN -o ControlMaster=yes -o ControlPath=~/.ssh/cm-robomme16 -o ControlPersist=12h $DEST), then start this again; it carries on where it stopped"
      sleep 60
    done
    want $t $phase > $W/want; have $t > $W/have; missing > $W/miss
    [ -s $W/miss ] && fail "$t: $(wc -l < $W/miss) file(s) still differ after $TRIES rounds (first: $(head -n 1 $W/miss)); start this again"
    s=$(( $(date +%s) - t1 )); n=$(wc -l < $W/want)
    if [ $phase = first ]; then mark $t .transferred_$FIRST; else mark $t .transferred; fi
    say "$t: $phase -- $n files there and checked (name + size); $(gb $b1) sent in $((s / 60)) min ($(awk -v b=$b1 -v s=$s 'BEGIN {printf "%.2f", b / 1e6 / (s > 0 ? s : 1)}') MB/s) -> $([ $phase = first ] && echo .transferred_$FIRST || echo .transferred)"
  done 3< $W/plan
done
say "DONE: $(gb $SENT) sent in $(( ($(date +%s) - T0) / 60 )) min; every task has .transferred on the H100"
