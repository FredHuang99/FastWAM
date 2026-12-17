#!/usr/bin/env bash
# 5090 HOST, 12-17 21:4x (Opus): copy the 14 generated tasks' conversion (GD/convert_v4/<Task>, 633 GB, --keep-video)
# to the H100, into mwam-h100n's volume (V/gen16/convert_v4/<Task>), where robomme_encode_h100.sh encodes it (the
# 5090 drops its GPUs under full-load encoding). One task at a time through ONE ssh connection (asked for once, by you,
# before this starts: see below); tar on this side, tar inside mwam-h100n on the other (its volume is root's, so a
# plain copy as your user could not write there). A task gets .transferred only after its file count and byte total
# match on both sides; the encoder starts on a task only then. Resumable (a task with .transferred is skipped; one cut
# in the middle is sent again and overwritten in place). Nothing is deleted on either side.
#   1 (once, you type the password / 2FA):  ssh -fN -o ControlMaster=yes -o ControlPath=~/.ssh/cm-robomme16 -o ControlPersist=12h <you>@<H100 host>
#   2 DEST=<you>@<H100 host> nohup bash ~/robomme_gen16_to_h100.sh > ~/robomme_gen16_to_h100.log 2>&1 &
#   tail -n 20 ~/robomme_gen16_to_h100.log
# Order: smallest tasks first, so the H100 has generated work early. Ends with DONE or FAILED.
set -u
DEST=${DEST:?DEST=<you>@<H100 host>}
GD=${GD:-$HOME/robomme16_gen}
C=mwam-h100n
V=/mnt/hf/robomme16
SSH="ssh -o ControlPath=$HOME/.ssh/cm-robomme16 -o BatchMode=yes"
say() { echo "[robomme16-to-h100] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
R() { $SSH $DEST "docker exec $C bash -c \"$1\""; }    # a command inside mwam-h100n on the H100
[ -d $GD/convert_v4 ] || fail "no $GD/convert_v4"
$SSH -O check $DEST > /dev/null 2>&1 || fail "no open ssh connection to $DEST: first run  ssh -fN -o ControlMaster=yes -o ControlPath=~/.ssh/cm-robomme16 -o ControlPersist=12h $DEST"
R "mkdir -p $V/gen16/convert_v4 && test -d $V/gen16/convert_v4" || fail "cannot reach $C on $DEST or create $V/gen16/convert_v4 there"
say "start: $(du -sh $GD/convert_v4 | cut -f1) to $DEST:$C:$V/gen16/convert_v4; free there $(R "df -h $V | tail -n 1" | awk '{print $4}')"
T0=$(date +%s); SENT=0
for t in $(du -s $GD/convert_v4/*/ | sort -n | awk '{print $2}' | xargs -n 1 basename); do
  [ -s $GD/convert_v4/$t/RECORDS.json ] || { say "$t: no RECORDS.json here (conversion incomplete); skipped"; continue; }
  if R "test -e $V/gen16/convert_v4/$t/.transferred"; then say "$t: sent before"; continue; fi
  n=$(find $GD/convert_v4/$t -type f ! -name '*.tmp.npz' | wc -l); b=$(find $GD/convert_v4/$t -type f ! -name '*.tmp.npz' -printf '%s\n' | awk '{s += $1} END {print s}')
  t1=$(date +%s)
  tar -C $GD/convert_v4 --exclude='*.tmp.npz' -cf - $t | $SSH $DEST "docker exec -i $C tar -xf - -C $V/gen16/convert_v4" \
    || fail "$t: copy stopped (run again: it resends this task)"
  rn=$(R "find $V/gen16/convert_v4/$t -type f ! -name .transferred ! -name '*.tmp.npz' | wc -l")
  rb=$(R "find $V/gen16/convert_v4/$t -type f ! -name .transferred ! -name '*.tmp.npz' -printf '%s\\\\n' | awk '{s += \\\$1} END {print s}'")
  [ "$rn" = "$n" ] && [ "$rb" = "$b" ] || fail "$t: files / bytes differ after the copy (here $n / $b, there $rn / $rb)"
  R "date '+%F %T' > $V/gen16/convert_v4/$t/.transferred"
  s=$(( $(date +%s) - t1 )); SENT=$((SENT + b))
  say "$t: $n files, $(awk -v b=$b 'BEGIN {printf "%.1f GB", b / 1e9}') in $((s / 60)) min ($(awk -v b=$b -v s=$s 'BEGIN {printf "%.0f", b / 1e6 / (s > 0 ? s : 1)}') MB/s); checked"
done
say "DONE: $(awk -v b=$SENT 'BEGIN {printf "%.0f GB", b / 1e9}') sent in $(( ($(date +%s) - T0) / 60 )) min; every task has .transferred on the H100"
