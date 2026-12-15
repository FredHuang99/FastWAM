#!/usr/bin/env bash
# 12-16 (Opus): rename (not delete) RoboMME closed-loop folders whose SUMMARY.json has 0 episodes (the paper-prep E2
# chain of 12-15 18:4x-20:1x: the resident client closed before any episode), and their outputs/fullft copies, so the
# re-run can write fresh ones (robomme_eval_5090.sh skips a label that already has SUMMARY.json).
R=/workspace/FastWAM-memory2; cd $R
for d in outputs/robomme/closed_loop/robomme_*; do
  [ -f $d/SUMMARY.json ] || continue
  n=$(/opt/mwam/bin/python -c 'import json,sys; print(json.load(open(sys.argv[1])).get("episodes", -1))' $d/SUMMARY.json)
  [ "$n" = 0 ] || continue
  t=${d}_void0; [ -e $t ] && t=${d}_void0_$(date +%s)
  mv $d $t && echo "[void] $d -> $t"
  f=outputs/fullft/ROBOMME_$(basename $d).json
  [ -f $f ] && mv $f outputs/fullft/ROBOMME_$(basename $d)_void0.json
done
echo "[void] done"
