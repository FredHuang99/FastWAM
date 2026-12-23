#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-23 20:3x (Opus; D-1223-1, user 20:15 "5090上的D-1223-1和D-1223-2都批准"): H-33 on the
# 5090. The A40 was taken by another user's jobs (all 8 cards from ~12:40), so the validation runs of ALL FOUR epochs of
# the dagger model (robomme16_dagger e1..e4; seed 7; the lite root; default settings) and the choice run here, on one
# machine. The rule is h33_select.py's, unchanged; the test set (H-24) stays on the A40 (A40-H33-chosen-from-x8 copies
# the choice there).
#   ready   exit 0 when all 64 runs outputs/robomme/closed_loop_8x/x8_robomme16_dagger_e<k>_<Task>_val_s7 have a
#           SUMMARY_ALL.json and at least 50 rows (q8x condition of x8-h33-select)
#   select  digest the 64 runs into ~/mwam/results/h33/ and choose -> ~/mwam/results/H33_DAGGER_CHOSEN_X8.json (the
#           results snapshot carries ~/mwam/results/*.json as snap/x8/)
#   chosen  print the chosen tag (e1..e4); exit 1 while there is none (condition / TAG of the x8 dagger test lines)
set -u
cd $HOME/mwam/FastWAM-memory2 || exit 1
TASKS="BinFill PickXtimes SwingXtimes StopCube VideoUnmask VideoUnmaskSwap ButtonUnmask ButtonUnmaskSwap PickHighlight
VideoRepick VideoPlaceButton VideoPlaceOrder MoveCube InsertPeg PatternLock RouteStick"
CL=outputs/robomme/closed_loop_8x
OUT=$HOME/mwam/results/H33_DAGGER_CHOSEN_X8.json
case ${1:-} in
  ready)
    for k in 1 2 3 4; do
      for t in $TASKS; do
        d=$CL/x8_robomme16_dagger_e${k}_${t}_val_s7
        n=$(grep -c . $d/episodes.jsonl 2> /dev/null); n=${n:-0}
        [ -s $d/SUMMARY_ALL.json ] && [ "$n" -ge 50 ] || exit 1
      done
    done
    exit 0;;
  select)
    O=$HOME/mwam/results/h33; mkdir -p $O
    for k in 1 2 3 4; do
      for t in $TASKS; do
        L=x8_robomme16_dagger_e${k}_${t}_val_s7
        python3 scripts/robomme/closed_loop_digest.py $CL/$L $O/ROBOMME_D_$L.json || { echo "digest $L failed"; exit 1; }
      done
    done
    python3 scripts/robomme/h33_select.py --digests $O --run x8_robomme16_dagger --machine "x8 (8-GPU RTX 5090; D-1223-1)" \
      --out $OUT;;
  chosen)
    python3 -c "import json, sys; t = json.load(open(sys.argv[1])).get('tag'); print(t) if t else sys.exit(1)" $OUT 2> /dev/null;;
  *) echo "usage: x8_h33.sh ready | select | chosen"; exit 2;;
esac
