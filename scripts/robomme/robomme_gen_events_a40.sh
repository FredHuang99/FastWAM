#!/usr/bin/env bash
# A40 CPU lane, 12-13 (Opus; plan v25 card 54): the body record's events for one generated RoboMME root, as card 43 made
# them for dense_robomme_v1 (robomme_v3c_a40.sh): robomme_events_v3c.py (timely writer V3C, unchanged) over
# outputs/robomme/dense_robomme_gen400_<pick|bin>_v1 (robomme_gen_encode_a40.sh's output on this machine), into a
# scratch folder, then renamed events_<Task>_gen400_v3c.json (outputs/fullft/events/) and put on the diag relay as
# diag/<Task>_gen400_v3c (where gaas_run.pbs's prepare_data looks for a *_v3c events file). Check 30 is a reading, not a
# gate (card 43: every demo ends with one unlifted close at the end-button press): its report is kept beside,
# outputs/fullft/ROBOMME_EVENTS_GEN400_<pick|bin>.json. The new H200's readiness (robomme_r2_ready.py) re-derives every
# list from its own copy of the root before training. Nothing deleted.
#   bash scripts/robomme/robomme_gen_events_a40.sh PickXtimes | BinFill
set -u
TASK=${1:?PickXtimes | BinFill}
case $TASK in PickXtimes) SHORT=pick;; BinFill) SHORT=bin;; *) echo "unknown task $TASK"; exit 2;; esac
R=/workspace/FastWAM-memory2; F=$R/outputs/fullft
cd $R
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
D=$R/outputs/robomme/dense_robomme_gen400_${SHORT}_v1
TMP=$F/relay_out/${TASK}_gen400_v3c; mkdir -p $TMP $F/events
STEM=events_${TASK}_gen400_v3c
say() { echo "[robomme-gen-events] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
[ -s $D/RECORDS.json ] || { say "no $D/RECORDS.json (the encoding task first)"; exit 1; }
PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_events_v3c.py --root $D --tasks $TASK --out $TMP \
  --report $F/ROBOMME_EVENTS_GEN400_${SHORT}.json
say "robomme_events_v3c.py exit $? (check 30: a reading, as card 43)"
[ -s $TMP/events_${TASK}_v3c.json ] || { say "no events file written"; exit 1; }
mv $TMP/events_${TASK}_v3c.json $TMP/$STEM.json
cp $TMP/$STEM.json $F/events/$STEM.json
say "$STEM.json: $(/opt/mwam/bin/python -c "import json,sys;e=json.load(open(sys.argv[1]))['episodes'];n=[len(v) for v in e.values()];print(len(e),'episodes, events per episode',min(n),'-',max(n))" $TMP/$STEM.json)"
$HFPY scripts/memory_v2/migrate/relay.py put $TMP/$STEM.json $F/ROBOMME_EVENTS_GEN400_${SHORT}.json --prefix diag/${TASK}_gen400_v3c
rc=$?
say "relay put diag/${TASK}_gen400_v3c exit $rc"
exit $rc
