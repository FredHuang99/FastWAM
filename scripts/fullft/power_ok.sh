#!/usr/bin/env bash
# 12-01 (Opus; plan v23 automation item 6): q5090 condition for GPU lines. Passes only if the power limit of nvidia-smi
# GPU $1 (default 1) is 450 W (the user's cap; it is lost at every reboot and only the user can set it). Every call
# writes one line to outputs/fullft/POWER_CHECK.txt (the snapshot shows it); a failed read or another value -> exit 1,
# the line waits, and the round reads "HEALTH BAD power" in POWER_CHECK.txt and tells the user.
G=${1:-1}
F=/workspace/FastWAM-memory2/outputs/fullft
P=$(nvidia-smi -i $G --query-gpu=power.limit --format=csv,noheader,nounits 2>/dev/null | head -n 1 | tr -d ' ')
if [ -n "$P" ] && awk -v p="$P" 'BEGIN{exit !(p + 0 >= 440 && p + 0 <= 460)}'; then
  echo "$(date '+%F %T') GPU$G power.limit ${P} W ok" >> $F/POWER_CHECK.txt; exit 0
fi
echo "$(date '+%F %T') GPU$G power.limit '${P}' W: HEALTH BAD power (450 W expected; the user resets it after a reboot)" >> $F/POWER_CHECK.txt
exit 1
