#!/usr/bin/env bash
# 12-21 19:5x (Opus): read-only. fs1555-gen-a / -b failed at once on every target (exit 1, 17:23-18:04): print the
# generator logs' tails, the renderer / driver state and a one-seed preflight-free gen on GPU 1 into
# outputs/fullft/FS1555_DIAG_5090.txt (the snapshot carries top-level .txt files). Changes nothing else.
set -u
R=/workspace/FastWAM-memory2; F=$R/outputs/fullft; G=$F/gen_cf1555; O=$F/FS1555_DIAG_5090.txt
cd $R
{
  echo "fs1555 diag $(TZ=Asia/Shanghai date '+%F %T') $(git -c safe.directory='*' log --oneline -1 | cut -c1-50)"
  for f in $G/A/t0.log $G/A/t4.log $G/B/t0.log; do echo "---- tail $f"; tail -n 60 $f 2>&1 | cut -c1-300; done
  echo "---- ls"; ls -la $G/A/t0 $G/A/t0/demo_clean/observe_and_pickup/aloha_agilex 2>&1 | head -20
  echo "---- nvidia-smi"; nvidia-smi --query-gpu=index,name,driver_version,memory.used --format=csv 2>&1
  echo "---- vulkan"; (vulkaninfo --summary 2>&1 | head -n 40) || echo "no vulkaninfo"
  ls -la /usr/share/vulkan/icd.d/ /etc/vulkan/icd.d/ 2>&1 | head
  echo "---- card 30's last generator log tail (it worked 11-28)"; tail -n 15 $F/gen_cf800/cf/t0.log 2>&1 | cut -c1-300
} > $O 2>&1
echo "written $O ($(wc -l < $O) lines)"
