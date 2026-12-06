#!/usr/bin/env bash
# mwam5090, 12-07 02:1x (Opus): an R2 evaluation that ended with fewer episodes than the registered 50 (12-07: the
# robomme-r2-ar-PickXtimes run of 00:55-01:02 wrote SUMMARY.json with 25 episodes; a card fell off the bus in that
# window, POWER_CHECK.txt 01:34: "cards listed [1]: CUDA fails") is set aside -- its folder renamed
# <LABEL>.partial<N>_<time> and its outputs/fullft/ROBOMME_<LABEL>.json renamed .partial<N>.json, nothing deleted --
# and run again from the start with the same arguments (robomme_eval_5090.sh). A complete one (>= WANT episodes) is
# left as it is. Env: the same as robomme_eval_5090.sh (RUN TAG TASK LABEL [NOISE_SALT] GPU), WANT (50).
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
LABEL=${LABEL:?LABEL}
WANT=${WANT:-50}
IN=$R/outputs/robomme/closed_loop/$LABEL
say() { echo "[robomme-redo] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
n=$(/opt/mwam/bin/python -c "import json,sys; print(json.load(open(sys.argv[1])).get('episodes', 0))" $IN/SUMMARY.json 2>/dev/null || echo 0)
if [ -s $IN/SUMMARY.json ] && [ "$n" -ge "$WANT" ]; then say "$LABEL complete ($n episodes): nothing to do"; exit 0; fi
if [ -d $IN ]; then
  T=$(TZ=Asia/Shanghai date +%m%d_%H%M)
  mv $IN $IN.partial${n}_$T && say "$LABEL had $n of $WANT episodes: folder kept as $(basename $IN).partial${n}_$T"
  [ -f $F/ROBOMME_${LABEL}.json ] && mv $F/ROBOMME_${LABEL}.json $F/ROBOMME_${LABEL}.partial${n}.json
fi
bash $R/scripts/robomme/robomme_eval_5090.sh
