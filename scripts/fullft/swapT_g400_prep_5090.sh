#!/usr/bin/env bash
# mwam5090, 12-07 (Opus; plan v24 card 47T, registered above swapT_g400 in gaas_queue.txt). CPU only. The events file
# of the 400 generated swap_T demos (dense_swap_T_g400_v1, built here 12-03) and the new H200 job's own readiness check
# run here first, so a job never picks swapT_g400 and then fails its check (as press_g400_precheck_5090.sh for card 40):
#   1 inputs here: the generated demos (outputs/fullft/gen_swap_T/links/data, 400 gen_<seed>.hdf5), both dense caches
#     (CACHE.json; the official dense_swap_T_v1 is fetched from the cache relay if missing), swapT_arprop_h2's events
#     file events_swap_T.json (relay diag/events_b1 if missing)
#   2 gen_events.py --task swap_T --writer A --tag g400 --expect 400: swapT_arprop_h2's writer and thresholds (rule A =
#     fullft.events.EventRule defaults, delta 0.015 m, min_path 0.03 m, no provisional write; check 49); its check
#     against the same writer on the official demos (>= 1 event per demo; >= 95 % of counts within the official
#     [min - m, max + m]; median within m; m = max(2, 10 %)) -> GEN_EVENTS_swap_T_g400.json, events/events_swap_T_g400.json
#   3 scripts/gaas/ready/swapT_g400 (ledger_ready over both caches with both events files), marker
#     READY_arprop_swapT_g400_precheck5090 -> SWAPT_G400_PRECHECK.json ("pass")
#   4 both passed -> relay diag/swap_T_g400: events_swap_T_g400.json, GEN_EVENTS_swap_T_g400.json, SWAPT_G400_PRECHECK.json
#     (go/swapT_g400 waits for the last one with "pass": true). Any check FAIL -> nothing uploaded, exit 1 (report).
#   q5090.txt: swapT-g400-prep | cpu | - | bash scripts/fullft/swapT_g400_prep_5090.sh
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
P=$R/outputs/memory_v2/press
cd $R
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
PY=/opt/mwam/bin/python
say() { echo "[g400T] $(date '+%F %T') $*"; }
mkdir -p $F/events
# ---- 1 inputs
n=$(ls $F/gen_swap_T/links/data/gen_*.hdf5 2>/dev/null | wc -l)
[ "$n" -eq 400 ] || { say "generated demos: $n links in gen_swap_T/links/data, expected 400: stop"; exit 1; }
[ -s $P/dense_swap_T_g400_v1/CACHE.json ] || { say "dense_swap_T_g400_v1/CACHE.json missing here: stop"; exit 1; }
if [ ! -s $P/dense_swap_T_v1/CACHE.json ]; then
  say "dense_swap_T_v1 not here: fetching it from the cache relay ($(df -h $R | tail -n 1 | awk '{print $4}') free)"
  $HFPY scripts/fullft/cache_relay.py get --name dense_swap_T_v1 --dest $P 2>&1 | tail -n 3
  [ -s $P/dense_swap_T_v1/CACHE.json ] || { say "dense_swap_T_v1 could not be fetched: stop"; exit 1; }
fi
if [ ! -s $F/events/events_swap_T.json ]; then
  mkdir -p $F/relay_in/events_b1
  $HFPY scripts/memory_v2/migrate/relay.py get --prefix diag/events_b1 --out $F/relay_in/events_b1 > /dev/null 2>&1
  cp $F/relay_in/events_b1/events_swap_T.json $F/events/events_swap_T.json 2>/dev/null
  [ -s $F/events/events_swap_T.json ] || { say "events_swap_T.json not on the relay: stop"; exit 1; }
fi
say "inputs: 400 generated demos, both caches, events_swap_T.json (sha256 $(sha256sum $F/events/events_swap_T.json | cut -c1-16))"
# ---- 2 the generated demos' events file
PYTHONPATH=src $PY scripts/fullft/gen_events.py --task swap_T --writer A --tag g400 --expect 400 | tail -n 1
[ -s $F/events/events_swap_T_g400.json ] && $PY -c "import json,sys; sys.exit(0 if json.load(open('$F/GEN_EVENTS_swap_T_g400.json'))['check']['pass'] else 1)" \
  || { say "GEN EVENTS CHECK FAIL (GEN_EVENTS_swap_T_g400.json): nothing uploaded (report)"; exit 1; }
# ---- 3 the new H200 job's readiness check, here first
rm -f $F/READY_arprop_swapT_g400_precheck5090
OUT=$(MARKER=READY_arprop_swapT_g400_precheck5090 CUDA_VISIBLE_DEVICES= bash scripts/gaas/ready/swapT_g400 2>&1)
echo "$OUT"
PASS=false; [ -f $F/READY_arprop_swapT_g400_precheck5090 ] && PASS=true
$PY - "$PASS" "$OUT" $F/SWAPT_G400_PRECHECK.json <<'PYEOF'
import json, sys, subprocess
ok, out, path = sys.argv[1] == "true", sys.argv[2], sys.argv[3]
sha = lambda p: subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
E = "/workspace/FastWAM-memory2/outputs/fullft/events"
json.dump({"pass": ok, "check": "ledger_ready.py --tasks swap_T --roots dense_swap_T_v1 dense_swap_T_g400_v1 "
           "--events events_swap_T.json events_swap_T_g400.json --event-max 32",
           "events_sha256": {f: sha(f"{E}/{f}")[:16] for f in ("events_swap_T.json", "events_swap_T_g400.json")},
           "log_tail": out.splitlines()[-8:]}, open(path, "w"), indent=1)
PYEOF
[ "$PASS" = true ] || { say "PRECHECK FAIL (above): swapT_g400 stays closed, nothing uploaded (report)"; exit 1; }
# ---- 4 relay
for f in $F/events/events_swap_T_g400.json $F/GEN_EVENTS_swap_T_g400.json $F/SWAPT_G400_PRECHECK.json; do
  $HFPY scripts/memory_v2/migrate/relay.py put $f --prefix diag/swap_T_g400 2>&1 | tail -n 1
done
$HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/swap_T_g400 2>/dev/null | grep -q "^SWAPT_G400_PRECHECK.json " \
  && $HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/swap_T_g400 2>/dev/null | grep -q "^events_swap_T_g400.json " \
  && say "PASS -> relay diag/swap_T_g400 (events sha256 $(sha256sum $F/events/events_swap_T_g400.json | cut -c1-16))" \
  || { say "upload FAILED"; exit 1; }
