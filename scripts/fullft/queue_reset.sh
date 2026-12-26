#!/usr/bin/env bash
# mwam-a40 (any queue5 container), 12-27 (Opus): set finished tasks back to pending after a code fix, as
# host_pool.sh reset does from the host, but as a queue task (no command for the user). Refuses unless the fix it
# names is present in this checkout. Usage: queue_reset.sh LIST_FILE GUARD   (GUARD: a python expression that must be
# True; evaluated in the checkout with PYTHONPATH=src).
set -u
LIST=${1:?list file}; GUARD=${2:?guard}
cd /workspace/FastWAM-memory2
echo "[reset] $(date '+%F %T') code $(git log --oneline -1 | cut -c1-70); list $LIST ($(wc -l < $LIST) ids)"
PYTHONPATH=src:src/fastwam/fullft/tests /opt/mwam/bin/python -c "import sys; ok = bool($GUARD); print('[reset] guard', ok); sys.exit(0 if ok else 1)" \
  || { echo "[reset] guard not met: nothing reset"; exit 1; }
n=0
while read -r id; do
  [ -z "$id" ] && continue
  PYTHONPATH=src /opt/mwam/bin/python scripts/memory_v2/queue5.py reset --id "$id" && n=$((n + 1))
done < $LIST
echo "[reset] $(date '+%F %T') $n ids reset"
