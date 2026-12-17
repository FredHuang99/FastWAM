#!/usr/bin/env bash
# ANY HOST, 12-17 (Opus): copy a host-side log into a container's outputs/fullft every 10 min, so the machine's results
# snapshot (scripts/fullft/results_push.sh, every 30 min, branch results-<machine>) carries it and the scheduled checks
# can read it without the user pasting. Ends after the log's last line matches STOP_RE (default DONE|FAILED; one last
# copy), or after HOURS.
#   bash robomme_mirror.sh <container> <host log> <NAME> [HOURS=72]
#     -> <container>:/workspace/FastWAM-memory2/outputs/fullft/<NAME>.txt (the log's last 60 lines + a summary)
#   GD=<robomme_gen16 folder>: the summary adds, per generated task, kept / converted / encoded episodes and the disk,
#     and GD/full_*/GEN_<Task>.json are copied there as ROBOMME16_GEN_<Task>.json (the generation's own record).
#   V=<folder inside the container> (the H100's official data, /mnt/hf/robomme16): per task, converted / encoded.
# Writes only those files; reads only; nothing is deleted.
set -u
C=$1; LOGF=$2; NAME=$3; HOURS=${4:-72}
D=/workspace/FastWAM-memory2/outputs/fullft
END=$(( $(date +%s) + HOURS * 3600 ))
TMP=$(mktemp)
while :; do
  {
    echo "== $NAME, copied $(date '+%F %T') from $(hostname):$LOGF"
    tail -n 60 "$LOGF" 2>/dev/null
    if [ -n "${GD:-}" ] && [ -d "$GD" ]; then
      echo "== per task: generated kept | converted episodes | encoded episodes"
      for g in $GD/full_*/GEN_*.json; do
        [ -e "$g" ] || continue
        t=$(basename $g .json); t=${t#GEN_}
        k=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['kept'])" $g 2>/dev/null)
        c=$(find $GD/convert_v4/$t -name 'episode_*.npz' ! -name '*.tmp.npz' 2>/dev/null | wc -l)
        e=$(find $GD/dense/dense_robomme_g16_${t}_v1 -name COMPLETE.json 2>/dev/null | wc -l)
        echo "$t $k | $c | $e"
      done
      echo "== disk"; df -h $GD | tail -n 1
      du -sh $GD/convert_v4 $GD/dense 2>/dev/null
    fi
    if [ -n "${V:-}" ]; then
      echo "== per task inside $C: converted episodes | encoded episodes"
      docker exec $C bash -c "for d in $V/convert_v4/*/; do t=\$(basename \$d); echo \"\$t \$(find \$d -name 'episode_*.npz' ! -name '*.tmp.npz' | wc -l) | \$(find $V/dense/dense_robomme_off_\${t}_v1 -name COMPLETE.json 2>/dev/null | wc -l)\"; done; df -h $V | tail -n 1" 2>/dev/null
    fi
  } > $TMP
  docker exec -i $C bash -c "cat > $D/$NAME.txt" < $TMP 2>/dev/null
  if [ -n "${GD:-}" ]; then
    for g in $GD/full_*/GEN_*.json; do
      [ -e "$g" ] && docker exec -i $C bash -c "cat > $D/ROBOMME16_$(basename $g)" < $g 2>/dev/null
    done
  fi
  tail -n 1 "$LOGF" 2>/dev/null | grep -Eq "${STOP_RE:-DONE|FAILED}" && break
  [ $(date +%s) -gt $END ] && break
  sleep 600
done
rm -f $TMP
