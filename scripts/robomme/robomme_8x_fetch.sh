#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-19 05:3x (Opus): fetch from the relay into the checkout, inside the mwam-policy image
# (it has huggingface_hub), with the user's own token file (~/.cache/huggingface/token, saved by the user 12-19 03:27)
# mounted read-only as HF_TOKEN_PATH -- never read or printed here; direct huggingface.co only (no HF_ENDPOINT).
#   export RUN TAG      -> outputs/fullft/exports/<RUN>_<TAG>/export_<TAG>.pt (scripts/fullft/export_fetch.sh: waits
#                          until it is on the relay, sha256 checked)
#   cache NAME DEST     -> DEST/NAME (scripts/fullft/cache_relay.py get: every file sha256 checked)
# 12-24: one export download attempt is capped at GET_TIMEOUT s (default 4500; export_fetch.sh retries up to 3 times);
# containers carry the label mwam.role=fetch; x8_fetch_watchdog.sh stops a download still running after 2 h.
# The wall time is written to ~/mwam/results/FETCH_TIMES.tsv (FableAnswer 2.6 item 4: the first checkpoint's download).
set -u
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
TOK=$HOME/.cache/huggingface/token
PIMG=${POLICY_IMG:-mwam-policy:latest}
say() { echo "[8x-fetch] $(date '+%F %T') $*"; }
[ -s $TOK ] || { say "no token file $TOK"; exit 1; }
mkdir -p $D/results
RUNC=(docker run --rm --label mwam.role=fetch --network host -v $R:/workspace/FastWAM-memory2 -e HF_TOKEN_PATH=/run/hf_token -v $TOK:/run/hf_token:ro
      -e HOME=/tmp -e HF_HOME=/tmp/hf -e HF_HUB_DOWNLOAD_TIMEOUT=60 -e HF_HUB_DISABLE_XET=1 -w /workspace/FastWAM-memory2 $PIMG)
t0=$(date +%s)
case "${1:?export | cache}" in
  export) RUN=${2:?RUN}; TAG=${3:?TAG}; what=${RUN}_$TAG
          "${RUNC[@]}" bash -c "RUN=$RUN TAG=$TAG POLL=300 GET_TIMEOUT=${GET_TIMEOUT:-4500} bash scripts/fullft/export_fetch.sh"; rc=$?
          f=$R/outputs/fullft/exports/${what}/export_${TAG}.pt;;
  cache)  NAME=${2:?NAME}; DEST=${3:?DEST}; what=$NAME
          "${RUNC[@]}" bash -c "PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/cache_relay.py get --name $NAME --dest $DEST 2>&1 | tail -n 40; exit \${PIPESTATUS[0]}"; rc=$?
          f=$R/$DEST/$NAME;;
  *) say "unknown mode $1"; exit 1;;
esac
t=$(( $(date +%s) - t0 ))
size=$(du -sb "$f" 2>/dev/null | cut -f1)
printf '%s\t%s\t%s\trc %s\t%s s\t%s bytes\n' "$(date '+%F %T')" "$1" "$what" "$rc" "$t" "${size:-0}" >> $D/results/FETCH_TIMES.tsv
say "$1 $what: rc $rc, $t s, ${size:-0} bytes"
exit $rc
