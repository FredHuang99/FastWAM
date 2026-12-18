#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-19 (Opus; FableAnswer v34 7.8 stage B): the policy side's image and its checks.
#   1 docker build mwam-policy:<sha8 of the Dockerfile> from scripts/robomme/docker/policy.Dockerfile (FROM the local
#     robomme:582ab30; FastWAM's pins in /opt/mwam; torch 2.7.1+cu128 from download.pytorch.org, the rest from PyPI);
#     also tagged mwam-policy:latest. Build log $D/BUILD_policy.log.
#   2 the fullft unit tests inside it (CPU; the checkout mounted read-only): the same 157 as on the H200s
#   3 on ONE GPU idle for 3 minutes (shared machine; the user's rule 12-19 01:50): policy_env_check.py -- torch on this
#     GPU, the VAE / T5 / tokenizer through the policy server's loader, one goal through T5 and one frame through the
#     VAE, the LIBERO base opens. Log $D/ENVCHECK.log.
# Needs stage A (robomme_setup_8x5090.sh: the image, the LIBERO base, the encoders; waits up to 2 h for its downloads,
# the build itself does not need them). Rerunnable: a built image and a
# passed step are kept (markers in $D/marks, as stage A).
#   cd ~/mwam/FastWAM-memory2 && git pull -q --ff-only origin memory2 && { nohup bash scripts/robomme/robomme_setup_8x5090_b.sh >> ~/robomme_setup_8x_b.log 2>&1 & }
#   tail -n 20 ~/robomme_setup_8x_b.log      (the last line says DONE or FAILED)
set -u
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
M=$D/marks          # the same markers as stage A (robomme_setup_8x5090.sh)
mkdir -p $M
say() { echo "[setup-8x-b] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
has() { [ -f $M/$1 ]; }
done_() { touch $M/$1; }
idle_gpu() {
  local ok="" cand i
  for i in $(seq 1 18); do
    cand=$(nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F', ' '$2 + 0 < 1000 && $3 + 0 == 0 {print $1}' | sort)
    if [ $i = 1 ]; then ok="$cand"; else ok=$(comm -12 <(echo "$ok") <(echo "$cand")); fi
    [ -z "$ok" ] && return 1
    sleep 10
  done
  echo "$ok" | tail -n 1
}
DF=$R/scripts/robomme/docker/policy.Dockerfile
TAG=$(sha256sum $DF | cut -c1-8)
IMG=mwam-policy:$TAG
say "start; code $(git -C $R log --oneline -1 | cut -c1-60); image $IMG"
docker image inspect robomme:582ab30 > /dev/null 2>&1 || fail "no robomme:582ab30 (stage A first)"
for i in $(seq 1 120); do has base && has encoders && break; [ $i = 1 ] && say "waiting for stage A's downloads (LIBERO base, encoders)"; sleep 60; done
has base && has encoders || fail "stage A has not fetched the LIBERO base and the encoders after 2 h (robomme_setup_8x5090.sh)"

say "===== 1 docker build $IMG (pip downloads about 4 GB; 10-30 min)"
if docker image inspect $IMG > /dev/null 2>&1; then say "$IMG exists"
else
  DOCKER_BUILDKIT=1 docker build --progress plain --ulimit nofile=65536:65536 --network host -f $DF -t $IMG $R/scripts/robomme/docker > $D/BUILD_policy.log 2>&1 \
    || { tail -n 25 $D/BUILD_policy.log; fail "docker build (log $D/BUILD_policy.log)"; }
  say "built: $(docker image inspect $IMG --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}'); $(grep -a 'mwam venv' $D/BUILD_policy.log | tail -n 1 | sed 's/^#[0-9]* [0-9.]* //')"
fi
docker tag $IMG mwam-policy:latest
# the encoder layout every other machine uses (eval_roots/robomme16_lite/IDENTITY.json: resources/encoders/<file>,
# resources/tokenizer/google/umt5-xxl): relative links to stage A's download folder, so they resolve in the container too
RS=$(readlink -f $D/FastWAM)/resources
mkdir -p $RS/tokenizer/google
for f in Wan2.2_VAE.pth models_t5_umt5-xxl-enc-bf16.pth; do
  [ -e $RS/encoders/$f ] || ln -s Wan2.2-TI2V-5B/$f $RS/encoders/$f
done
[ -e $RS/tokenizer/google/umt5-xxl ] || ln -s ../../encoders/Wan2.2-TI2V-5B/google/umt5-xxl $RS/tokenizer/google/umt5-xxl
say "encoder layout: $(cd $RS && ls -l encoders/Wan2.2_VAE.pth encoders/models_t5_umt5-xxl-enc-bf16.pth tokenizer/google/umt5-xxl 2>&1 | awk '{print $(NF-2), $(NF-1), $NF}' | tr '\n' ';')"
RUNP=(docker run --rm --network host --ipc host -v $R:/workspace/FastWAM-memory2:ro -v $(readlink -f $D/FastWAM):/workspace/FastWAM:ro \
      -e PYTHONPATH=/workspace/FastWAM-memory2/src -e PYTHONDONTWRITEBYTECODE=1 -e HOME=/tmp)

say "===== 2 unit tests (CPU)"
if has policy_tests_$TAG; then say "passed before"
else
  "${RUNP[@]}" -e CUDA_VISIBLE_DEVICES= $IMG bash -c "cd /workspace/FastWAM-memory2 && /opt/mwam/bin/python -m pytest -q -p no:cacheprovider src/fastwam/fullft/tests 2>&1 | tail -n 3" \
    > $D/TESTS_policy.log 2>&1
  say "  $(tail -n 1 $D/TESTS_policy.log)"
  grep -q " passed" $D/TESTS_policy.log && ! grep -q " failed\| error" $D/TESTS_policy.log && done_ policy_tests_$TAG \
    || fail "unit tests (log $D/TESTS_policy.log)"
fi

say "===== 3 policy pieces on one GPU"
if has envcheck_$TAG; then say "passed before"
else
  G=""
  for t in 1 2 3 4 5 6; do G=$(idle_gpu) && break; say "no GPU idle for 3 minutes yet; waiting"; done
  [ -n "$G" ] || fail "no idle GPU after 6 tries"
  say "GPU $G idle for 3 minutes"
  "${RUNP[@]}" --gpus "device=$G" $IMG /opt/mwam/bin/python /workspace/FastWAM-memory2/scripts/robomme/policy_env_check.py \
    > $D/ENVCHECK.log 2>&1; rc=$?
  grep -a "^\[env-check\] [a-z]*:" $D/ENVCHECK.log | while IFS= read -r l; do say "  $l"; done
  [ $rc = 0 ] && done_ envcheck_$TAG || fail "policy pieces (log $D/ENVCHECK.log)"
fi
say "DONE (stage B: image $IMG; next: the lite evaluation root and the first checkpoint, then acceptance 3b)"
