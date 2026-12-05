#!/usr/bin/env bash
# mwam5090, 12-05 18:5x (Opus; user 12-05 18:44 agreed: "after tomorrow's restart use whichever card is there, still one
# card at a time, run a while and rest"). q5090 condition for every GPU line (where = gpu, either card). Passes when
#   1 no GPU task of this runner is running on either card (one card at a time) and neither card is resting (the rest
#     after each task, q5090.sh, holds for the whole machine), and
#   2 nvidia-smi lists at least one card, and CUDA works on EVERY card it lists: a tiny tensor on each, through its CUDA
#     ordinal (cuda_ordinal.sh). After a card falls off the bus the driver is in a bad state for the other card as well
#     ("CUDA unknown error", 12-03 20:11), so then nothing starts and no task is burned as .failed; after a restart with
#     one card missing at boot, the other one passes and is used.
# The CUDA probe is cached for 10 minutes (outputs/fullft/q5090/cuda_ok) so the 2-minute rounds do not load torch for
# every waiting line. One line per probe to outputs/fullft/POWER_CHECK.txt.
R=${R:-/workspace/FastWAM-memory2}
QD=$R/outputs/fullft/q5090
LOGF=$R/outputs/fullft/POWER_CHECK.txt
PY=${PY:-/opt/mwam/bin/python}
for f in $QD/*.running; do
  [ -f "$f" ] || continue
  pid=$(cut -d' ' -f1 "$f"); where=$(cut -d' ' -f2 "$f")
  case "$where" in gpu*) kill -0 "$pid" 2>/dev/null && exit 1;; esac
done
# the rest after a task (q5090.sh: 30 min, 60 after > 2 h) holds for the whole machine, not only for that card
for f in $QD/gpu*.rest_until; do
  [ -f "$f" ] && [ "$(date +%s)" -lt "$(cat "$f" 2>/dev/null || echo 0)" ] && exit 1
done
C=$QD/cuda_ok
if [ -f $C ] && [ $(( $(date +%s) - $(stat -c %Y $C) )) -lt 600 ]; then
  [ "$(cat $C)" = ok ]; exit $?
fi
idx=$(nvidia-smi --query-gpu=index --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -E '^[0-9]+$' | sort -n | tr '\n' ' ')
res=ok
[ -n "${idx// /}" ] || res="no card listed"
for i in $idx; do
  o=$(bash $R/scripts/fullft/cuda_ordinal.sh $i)
  CUDA_VISIBLE_DEVICES=$o timeout 120 $PY -c "import torch; torch.zeros(1, device='cuda').add_(1); torch.cuda.synchronize()" \
    > /dev/null 2>&1 || res="CUDA fails on nvidia-smi index $i"
done
mkdir -p $QD; echo "$res" > $C
echo "$(date '+%F %T') q5090_gpu_ok: cards listed [${idx% }]: $res" >> $LOGF
[ "$res" = ok ]
