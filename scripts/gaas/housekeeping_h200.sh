#!/usr/bin/env bash
# NTU GaaS (new H200), 12-21 11:1x (Opus). Housekeeping that the jobs do themselves, so the user is not asked to delete
# by hand. User 12-21 11:07: "以后重启容器、删除无用文件等事务，都可以自行处理，不要再麻烦我来手动处理". What it deletes
# is the user's 11-22 AUTO_CLEAN rule, applied to every finished run whether or not that run was submitted with
# AUTO_CLEAN=1 (Y0 and the re-submitted joint9g were not, 12-21):
#   a finished run (outputs/fullft/<run>/SUMMARY.json), every export_e<tag>.pt of which has its .relayed_<tag> marker
#   (export_watch.sh / relay_backlog.sh write it only after the relay lists the .pt and the .sha256), loses
#   resume.pt, export_final.pt and its relayed export_e<tag>.pt files,
#   except a file named in scripts/gaas/keep_h200.txt ("<run> <file>" per line: e.g. what a queued run inits from).
# A run still training, a run with any export not on the relay, and anything outside outputs/fullft/<run>/ are not
# touched. Called at the start of gaas_run.pbs and robomme_fetch_h200.pbs jobs (after their git pull) and by the fetch
# loop when the home is short. Log: outputs/fullft/HOUSEKEEPING_H200.log (goes out with the results push).
#   bash scripts/gaas/housekeeping_h200.sh [--dry]
set -u
R=${R:-$HOME/mwam/FastWAM-memory2}
OUT=$R/outputs/fullft
KEEP=$R/scripts/gaas/keep_h200.txt
LOG=$OUT/HOUSEKEEPING_H200.log
DRY=0; [ "${1:-}" = "--dry" ] && DRY=1
say() { echo "[housekeep] $(TZ=Asia/Shanghai date '+%F %T') $*" | tee -a $LOG; }
free_gb() { df -BG --output=avail $HOME | tail -n 1 | tr -dc 0-9; }
kept() { grep -v '^#' "$KEEP" 2>/dev/null | grep -qx "$1 $2"; }
mkdir -p $OUT
before=$(free_gb); n=0
for d in $OUT/*/; do
  d=${d%/}; run=$(basename $d)
  [ -f $d/SUMMARY.json ] || continue
  ls $d/.relayed_e* > /dev/null 2>&1 || continue                   # never relayed anything: not ours to judge
  ok=1
  for e in $d/export_e*.pt; do
    [ -e "$e" ] || continue
    tag=$(basename $e .pt); tag=${tag#export_}
    [ -f $d/.relayed_$tag ] || { ok=0; say "$run: $(basename $e) not on the relay yet: run left alone"; }
  done
  [ $ok = 1 ] || continue
  for f in $d/resume.pt $d/export_final.pt $d/export_e*.pt; do
    [ -e "$f" ] || continue
    b=$(basename $f)
    if kept $run $b; then continue; fi
    gb=$(( $(stat -c %s "$f") / 1000000000 ))
    if [ $DRY = 1 ]; then say "would delete $run/$b ($gb GB)"; continue; fi
    rm -f "$f" && { say "deleted $run/$b ($gb GB)"; n=$((n + 1)); }
  done
done
[ $n -gt 0 ] && say "home $before GB free before, $(free_gb) GB after"
exit 0
