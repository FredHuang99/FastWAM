#!/usr/bin/env bash
# 12-01 (Opus; plan v23 automation item 6): q5090 condition for GPU lines; one line per call to
# outputs/fullft/POWER_CHECK.txt. 12-03 19:34 (user 19:32: "功率就不限了，感觉没用"): the 450 W cap is no longer required;
# the line passes when nvidia-smi can read GPU $1 (default 1) at all -- a card that fell off the bus fails here, so
# nothing starts on it -- and the limit it reads is logged as it is.
G=${1:-1}
F=/workspace/FastWAM-memory2/outputs/fullft
# 12-05 (user 18:44: whichever card is there): "any" passes when nvidia-smi can read at least one card
if [ "$G" = any ]; then
  P=$(nvidia-smi --query-gpu=index,power.limit --format=csv,noheader,nounits 2>/dev/null | tr -d ' ' | grep -E '^[0-9]+,' | tr '\n' ' ')
  if [ -n "${P// /}" ]; then echo "$(date '+%F %T') readable cards (index,power.limit W): $P" >> $F/POWER_CHECK.txt; exit 0; fi
  echo "$(date '+%F %T') no card readable: HEALTH BAD gpu (fallen off the bus?)" >> $F/POWER_CHECK.txt; exit 1
fi
P=$(nvidia-smi -i $G --query-gpu=power.limit --format=csv,noheader,nounits 2>/dev/null | head -n 1 | tr -d ' ')
if [ -n "$P" ] && awk -v p="$P" 'BEGIN{exit !(p + 0 > 0)}'; then
  echo "$(date '+%F %T') GPU$G readable, power.limit ${P} W (no cap required since 12-03 19:32)" >> $F/POWER_CHECK.txt; exit 0
fi
echo "$(date '+%F %T') GPU$G not readable ('${P}'): HEALTH BAD gpu (fallen off the bus?)" >> $F/POWER_CHECK.txt
exit 1
