#!/usr/bin/env bash
# mwam5090, 12-01 (Opus; plan v23 card 40): after press-gen, the new H200 job's own readiness check of press_g400
# (scripts/gaas/ready/press_g400: ledger_ready.py over dense_press_button_v1 + dense_press_button_g360_v1 with
# events_press_button_fast.json + events_press_button_fast_g360.json) run here first; the result goes to the relay as
# diag/press_button_fast_g360/PRESS_G400_PRECHECK.json, which go/press_g400 waits for ("pass": true), so a job never
# picks press_g400 and then fails its check. CPU only. Also writes outputs/fullft/PRESS_G400_PRECHECK.json.
#   q5090.txt: press-g400-precheck | cpu | test -f outputs/fullft/q5090/press-gen.done | bash scripts/fullft/press_g400_precheck_5090.sh
set -u
R=/workspace/FastWAM-memory2
F=$R/outputs/fullft
cd $R
HFPY=/opt/hf-tools/bin/python; [ -x $HFPY ] || HFPY=/opt/mwam/bin/python
say() { echo "[g400pre] $(date '+%F %T') $*"; }
if [ ! -s $F/PRESS_FAST_RULE.json ] || [ ! -s $F/events/events_press_button_fast.json ]; then
  mkdir -p $F/press_fast_in
  $HFPY scripts/memory_v2/migrate/relay.py get --prefix diag/press_fast --out $F/press_fast_in > /dev/null 2>&1
  [ -s $F/PRESS_FAST_RULE.json ] || cp $F/press_fast_in/PRESS_FAST_RULE.json $F/PRESS_FAST_RULE.json
  [ -s $F/events/events_press_button_fast.json ] || cp $F/press_fast_in/events_press_button_fast.json $F/events/events_press_button_fast.json
fi
for f in $F/events/events_press_button_fast.json $F/events/events_press_button_fast_g360.json \
         $R/outputs/memory_v2/press/dense_press_button_v1/CACHE.json $R/outputs/memory_v2/press/dense_press_button_g360_v1/CACHE.json; do
  [ -s $f ] || { say "missing $f: stop"; exit 1; }
done
rm -f $F/READY_arprop_press_g400_precheck5090
OUT=$(MARKER=READY_arprop_press_g400_precheck5090 CUDA_VISIBLE_DEVICES= bash scripts/gaas/ready/press_g400 2>&1)
echo "$OUT"
PASS=false; [ -f $F/READY_arprop_press_g400_precheck5090 ] && PASS=true
/opt/mwam/bin/python - "$PASS" "$OUT" $F/PRESS_G400_PRECHECK.json <<'PY'
import json, sys, subprocess
ok, out, path = sys.argv[1] == "true", sys.argv[2], sys.argv[3]
sha = lambda p: subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
E = "/workspace/FastWAM-memory2/outputs/fullft/events"
json.dump({"pass": ok, "check": "ledger_ready.py --tasks press_button --roots dense_press_button_v1 dense_press_button_g360_v1 "
           "--events events_press_button_fast.json events_press_button_fast_g360.json --event-max 32",
           "events_sha256": {f: sha(f"{E}/{f}")[:16] for f in ("events_press_button_fast.json", "events_press_button_fast_g360.json")},
           "log_tail": out.splitlines()[-8:]}, open(path, "w"), indent=1)
PY
if [ "$PASS" = true ]; then
  $HFPY scripts/memory_v2/migrate/relay.py put $F/PRESS_G400_PRECHECK.json --prefix diag/press_button_fast_g360 2>&1 | tail -n 1
  $HFPY scripts/memory_v2/migrate/relay.py ls --prefix diag/press_button_fast_g360 2>/dev/null | grep -q "^PRESS_G400_PRECHECK.json " \
    && say "PRECHECK PASS -> relay diag/press_button_fast_g360/PRESS_G400_PRECHECK.json" || { say "upload FAILED"; exit 1; }
else
  say "PRECHECK FAIL (above): press_g400 stays closed (report)"; exit 1
fi
