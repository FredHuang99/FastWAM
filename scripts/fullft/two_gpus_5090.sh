#!/usr/bin/env bash
# 12-21 (Opus): q5090 condition -- both 5090 cards are listed again (after a reboot); a card off the bus breaks CUDA
# for every process on the machine ("CUDA unknown error"), so GPU work waits for this.
[ $(nvidia-smi -L 2>/dev/null | grep -c '^GPU') -ge 2 ]
