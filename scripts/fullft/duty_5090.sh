# Sourced by the 5090's GPU scripts (not run by itself).
# 12-21 22:5x (Opus; user 22:42 after the reboot: "让它一直只跑单卡，然后轮转运作，跑一会儿休息一下"): GPU work on the
# dual 5090 runs on ONE card at a time, the card ALTERNATES from one step to the next (the choice is kept in
# outputs/fullft/q5090/duty_next, so it carries on across scripts), and both cards rest between steps.
#   duty_turn            -> prints the CUDA ordinal for the next step and moves the turn to the other card
#   duty_rest [s]        -> both cards idle for s seconds (default DUTY_GAP)
#   duty_run name cmd... -> a long step that resumes where it stopped (e.g. build_dense.py: one COMPLETE.json per
#                           episode) runs in turns of DUTY_WORK seconds, each turn on the next card, DUTY_REST seconds of
#                           rest between turns, until it exits by itself; exit code = the step's (124 never escapes)
# Settings (seconds): DUTY_WORK 1800, DUTY_REST 300, DUTY_GAP 60; DUTY=0 -> no rotation (the card q5090 gave, $GPU).
# CUDA_DEVICE_ORDER=PCI_BUS_ID makes CUDA ordinal k = nvidia-smi index k (nvidia-smi lists by PCI bus).
export CUDA_DEVICE_ORDER=PCI_BUS_ID
DUTY_WORK=${DUTY_WORK:-1800}; DUTY_REST=${DUTY_REST:-300}; DUTY_GAP=${DUTY_GAP:-60}
# rotation only on the dual 5090 (exactly 2 cards listed); elsewhere (the A40's 8 cards, or a 5090 with a card off the
# bus) every step stays on the card the queue gave ($GPU) and duty_rest does nothing
[ -n "${DUTY:-}" ] || DUTY=$([ "$(nvidia-smi -L 2>/dev/null | grep -c '^GPU')" = 2 ] && echo 1 || echo 0)
DUTY_STATE=${DUTY_STATE:-/workspace/FastWAM-memory2/outputs/fullft/q5090/duty_next}
duty_say() { echo "[duty] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
duty_turn() {
  if [ "$DUTY" = 0 ]; then echo "${GPU:-0}"; return; fi
  local n c
  n=$(nvidia-smi -L 2>/dev/null | grep -c '^GPU'); [ "$n" -ge 1 ] 2>/dev/null || n=1
  c=$(cat "$DUTY_STATE" 2>/dev/null); [[ "$c" =~ ^[0-9]+$ ]] || c=0
  c=$((c % n))
  mkdir -p "$(dirname "$DUTY_STATE")"; echo $(( (c + 1) % n )) > "$DUTY_STATE"
  echo $c
}
duty_card() { nvidia-smi --query-gpu=index,uuid --format=csv,noheader -i "$1" 2>/dev/null | sed 's/, GPU-\(........\).*/ (GPU-\1)/'; }
duty_rest() { [ "$DUTY" = 0 ] && return 0; local s=${1:-$DUTY_GAP}; [ "$s" -gt 0 ] 2>/dev/null || return 0; duty_say "rest $s s (both cards idle)"; sleep "$s"; }
duty_run() {
  local name=$1; shift
  if [ "$DUTY" = 0 ]; then CUDA_VISIBLE_DEVICES=${GPU:-0} "$@"; return $?; fi    # no turns off the dual 5090
  local turn=0 c rc t0
  while :; do
    turn=$((turn + 1))
    if [ $turn -gt 200 ]; then duty_say "$name: 200 turns without finishing: stop"; return 1; fi
    c=$(duty_turn)
    duty_say "$name: turn $turn on card $(duty_card $c) for at most $DUTY_WORK s"
    t0=$(date +%s)
    CUDA_VISIBLE_DEVICES=$c timeout -s TERM -k 120 "$DUTY_WORK" "$@"; rc=$?
    # stopped by the turn's clock (TERM -> 124, or KILL 120 s later -> 137), not by a failure of its own
    if { [ $rc = 124 ] || [ $rc = 137 ]; } && [ $(( $(date +%s) - t0 )) -ge $(( DUTY_WORK - 5 )) ]; then
      duty_say "$name: turn $turn ended (time); it resumes on the other card"; duty_rest "$DUTY_REST"; continue
    fi
    duty_say "$name: finished in turn $turn, exit code $rc"
    return $rc
  done
}
