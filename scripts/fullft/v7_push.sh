#!/usr/bin/env bash
# v7 figure request (12-28, Opus): push one folder of images to its own GitHub branch so Opus can fetch them (the
# 30-minute snapshot only carries small text / json). Uses the snapshot clone's stored credential file
# ($W/.git/credentials, set up by the user for results_push.sh; never printed or copied) through git's credential
# helper; nothing in $W or in the work repo changes. The branch holds only that folder (orphan, force-pushed).
#   bash scripts/fullft/v7_push.sh <folder> <branch>        e.g.  outputs/memory_v2/v7shots/preview figs-v7-preview
set -u
SRC=${1:?folder}
BR=${2:?branch}
R=${R:-/workspace/FastWAM-memory2}
W=${W:-/workspace/mwam_results}
URL=${URL:-https://github.com/FredHuang99/FastWAM.git}
T=$R/outputs/memory_v2/v7shots/push_$BR
say() { echo "[v7-push] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
case "$BR" in figs-v7*) ;; *) say "branch must start with figs-v7"; exit 2 ;; esac
cd $R
[ -d "$SRC" ] || { say "no folder $SRC"; exit 1; }
[ -s $W/.git/credentials ] || { say "no stored credential at $W/.git/credentials (results_push.sh setup)"; exit 1; }
[ -d $T ] && mv $T $T.old_$(date +%s)
mkdir -p $T
cp -r "$SRC"/. $T/
G() { git -c safe.directory='*' -C $T "$@"; }
G init -q
G checkout -q --orphan $BR
G add -A
G -c user.email=opus@fastwam -c user.name=Opus commit -q -m "v7 figure frames: $(basename $SRC) $(TZ=Asia/Shanghai date '+%F %T')"
say "$(G ls-files | wc -l) files, $(du -sh $T --exclude=.git | cut -f1)"
if G -c credential.helper= -c credential.helper="store --file=$W/.git/credentials" push -q -f $URL HEAD:refs/heads/$BR; then
  say "pushed $BR"
else
  say "push FAILED"; exit 1
fi
