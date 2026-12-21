#!/usr/bin/env bash
# 12-21 (Opus; Fable v35 / user 16:57, items A2, A3 and B1): read-only inventory on the 5090 of what is left of the
# find-same generated scenes (raw episodes and caches) and the probe records the writer asks for. Changes nothing.
# Writes outputs/fullft/FINDSAME_INVENTORY_5090.txt (the results snapshot carries top-level .txt files).
#   q5090.txt: findsame-inventory | cpu | - | bash scripts/fullft/findsame_inventory.sh
set -u
R=${R:-/workspace/FastWAM-memory2}
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
O=$F/FINDSAME_INVENTORY_5090.txt
T=observe_and_pickup
{
  echo "findsame inventory $(TZ=Asia/Shanghai date '+%F %T') $(hostname) $(git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-50)"
  echo "== raw generated episodes (hdf5 per generator folder)"
  for g in $F/gen_cf $F/gen_cf800 $F/gen8* $F/gen800* $F/gen_s* $F/gen155* $F/gen600* $R/outputs/memory_v2/gen*; do
    [ -d "$g" ] || continue
    n=$(find -L "$g" -name 'episode_*.hdf5' 2>/dev/null | wc -l)
    echo "$(du -sh "$g" 2>/dev/null | cut -f1)  $n hdf5  $g"
    for d in "$g"/cf/t* "$g"/*/demo_clean/$T/aloha_agilex; do
      [ -d "$d" ] || continue
      s=$(find -L "$d" -name seed.txt 2>/dev/null | head -n 1)
      [ -n "$s" ] && echo "    $(find -L "$d" -name 'episode_*.hdf5' | wc -l) hdf5, seeds $(tr -s ' \n' '\n' < "$s" | grep -c .) ($(tr -s ' \n' '\n' < "$s" | grep . | sort -n | head -n 1)..$(tr -s ' \n' '\n' < "$s" | grep . | sort -n | tail -n 1))  $d"
    done
  done
  echo "== find-same caches on this machine"
  for c in $P/dense_${T}_*; do
    [ -d "$c" ] || continue
    echo "$(du -sh "$c" 2>/dev/null | cut -f1)  $([ -f $c/.verified ] && echo verified || echo not-verified)  $(ls $c 2>/dev/null | head -n 6 | tr '\n' ' ')  $c"
  done
  echo "== probe records (find-same)"
  ls -l --time-style='+%F %T' $F/FINDSAME_*_5090_*.txt $F/CARD13B_5090_*.txt $F/*PROBE*5090*.txt 2>/dev/null
  for f in $F/FINDSAME_SPLIT_5090_*.txt $F/FINDSAME_POSE_5090_*.txt; do
    [ -f "$f" ] || continue
    echo "---- full text: $f"; cat "$f" | tail -c 20000
  done
  for f in $(ls -t $F/CARD13B_5090_*.txt 2>/dev/null); do
    echo "---- lines with a percentage or a reading: $f"; grep -a "%\|is used\|IS used\|NOT used\|frame 0\|run\|export" "$f" | tail -n 40 | cut -c1-300
  done
} > $O 2>&1
echo "written $O ($(wc -l < $O) lines)"
