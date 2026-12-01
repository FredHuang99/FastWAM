#!/usr/bin/env bash
# git pre-commit hook (plan v23 automation item 3): when a queue file or the A40 task file is staged, run
# scripts/fullft/check_queues.py; a new violation blocks the commit. Install: ln -sf ../../scripts/fullft/pre-commit.sh .git/hooks/pre-commit
if git diff --cached --name-only | grep -qE 'scripts/(gaas/gaas_queue.txt|gaas/slots.txt|fullft/h200_queue.txt|fullft/h100_queue.txt|fullft/q5090.txt|memory_v2/jobs/queue5_tasks.yaml)'; then
  python3 "$(git rev-parse --show-toplevel)/scripts/fullft/check_queues.py" || { echo "pre-commit: queue check failed (above)"; exit 1; }
fi
exit 0
