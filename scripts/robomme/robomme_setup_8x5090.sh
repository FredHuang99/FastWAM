#!/usr/bin/env bash
# 8-GPU RTX 5090 server (jss-Rack-Server) HOST, as the user (docker group), 12-19 (Opus; FableAnswer v34 2.6 and 7.8;
# the user's 12-19 decision 6: RoboMME evaluations on this machine after four acceptance checks). Shared machine (user
# 12-19 01:50): a GPU is used only after it has been idle for 3 minutes (< 1000 MiB used and 0 % busy in every 10 s
# sample). Stage A, once; each step skipped when its marker exists; nothing is deleted:
#   1 our code      $D/FastWAM-memory2 (branch memory2), pulled
#   2 RoboMME       $D/robomme_benchmark at 582ab30; docker build robomme:582ab30 (--network host, nofile 65536;
#                   the same Dockerfile as the A40 / 5090 / H100 images; 10-30 min)
#   3 render smoke  RoboMME's run_example.py, PickXtimes test episode 0, on one idle GPU (acceptance item 1 starts here)
#   4 fastwam:installed  what this existing image holds (python, torch, CUDA arch list, packages) -- read only, no GPU
#   5 model files   the LIBERO base (yuanty/fastwam; size and sha256 against the 5090 copy of 11-23) and the Wan2.2
#                   VAE / T5 / tokenizer (Wan-AI/Wan2.2-TI2V-5B) into $D/FastWAM/resources, through the RoboMME image's
#                   huggingface_hub (public files; no token needed)
# D defaults to $HOME/mwam (the system disk: 618 GB free on 12-19; docker's own root is /scratch/docker).
#   git clone -q -b memory2 https://github.com/FredHuang99/FastWAM ~/mwam/FastWAM-memory2 && nohup bash ~/mwam/FastWAM-memory2/scripts/robomme/robomme_setup_8x5090.sh > ~/robomme_setup_8x.log 2>&1 &
#   tail -n 25 ~/robomme_setup_8x.log
set -u
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
COMMIT=582ab30fa95ce5503261e03dbc7d4f37937dc39e
IMG=robomme:582ab30
NOFILE=65536:65536
ST=$D/SETUP_8X.txt
mkdir -p $D/runs $D/FastWAM/resources/base $D/FastWAM/resources/encoders $D/marks
say() { local m="[setup-8x] $(date '+%F %T') $*"; echo "$m"; echo "$m" >> $ST; }
fail() { say "FAILED: $*"; exit 1; }
done_() { touch $D/marks/$1; }
has() { [ -f $D/marks/$1 ]; }

idle_gpu() {  # prints one GPU idle for 3 minutes, else nothing
  local ok="" cand i
  for i in $(seq 1 18); do
    cand=$(nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F', ' '$2 + 0 < 1000 && $3 + 0 == 0 {print $1}' | sort)
    if [ $i = 1 ]; then ok="$cand"; else ok=$(comm -12 <(echo "$ok") <(echo "$cand")); fi
    [ -z "$ok" ] && return 1
    sleep 10
  done
  echo "$ok" | head -n 1
}

say "start on $(hostname); D $D ($(df -h $D | tail -n 1 | awk '{print $4}') free); docker root $(docker info --format '{{.DockerRootDir}}' 2>/dev/null)"
command -v docker > /dev/null || fail "no docker"
command -v nvidia-smi > /dev/null || fail "no nvidia-smi"

say "===== 1 our code"
if [ -d $R/.git ]; then git -C $R pull -q --ff-only origin memory2 || say "pull failed (kept the checkout as it is)"
else git clone -q -b memory2 https://github.com/FredHuang99/FastWAM $R || fail "git clone (is GitHub logged in on this machine?)"; fi
say "code $(git -C $R log --oneline -1 | cut -c1-70)"

say "===== 2 RoboMME image $IMG"
if docker image inspect $IMG > /dev/null 2>&1; then say "$IMG exists"
else
  [ -d $D/robomme_benchmark/.git ] || git clone -q https://github.com/RoboMME/robomme_benchmark $D/robomme_benchmark || fail "git clone RoboMME"
  git -C $D/robomme_benchmark fetch -q origin $COMMIT 2>/dev/null || git -C $D/robomme_benchmark fetch -q origin
  git -C $D/robomme_benchmark checkout -q $COMMIT || fail "checkout $COMMIT"
  say "checked out $(git -C $D/robomme_benchmark log --oneline -1 | cut -c1-60); docker build (10-30 min)"
  (cd $D/robomme_benchmark && docker build --network host --ulimit nofile=$NOFILE -t $IMG . > $D/BUILD.log 2>&1) \
    || { tail -n 25 $D/BUILD.log; fail "docker build (log $D/BUILD.log)"; }
  say "built: $(docker image inspect $IMG --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}')"
fi

say "===== 3 render smoke"
if has smoke; then say "smoke passed before"
else
  G=$(idle_gpu) || G=""
  if [ -z "$G" ]; then say "no GPU idle for 3 minutes now: smoke skipped (rerun this script later)"
  else
    say "GPU $G idle for 3 minutes: PickXtimes test episode 0"
    docker run --rm --ulimit nofile=$NOFILE --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video \
      -v $D/runs:/app/runs $IMG bash -c 'uv run --no-sync python -c "import torch, sapien, mani_skill; print(\"versions torch\", torch.__version__, \"sapien\", sapien.__version__, \"mani_skill\", mani_skill.__version__, \"cuda\", torch.cuda.is_available())" && uv run --no-sync scripts/run_example.py --dataset test --task-id PickXtimes --episode-idx 0 --action-space-type joint_angle' \
      > $D/SMOKE.log 2>&1 && done_ smoke || { tail -n 30 $D/SMOKE.log; say "smoke FAILED (log $D/SMOKE.log)"; }
    grep -E "^versions|Task goal|Outcome|Saved video|Running task|Error|error" $D/SMOKE.log | head -n 12 | while IFS= read -r l; do say "  $l"; done
  fi
fi

say "===== 4 the existing image fastwam:installed (read only)"
if docker image inspect fastwam:installed > /dev/null 2>&1; then
  docker run --rm --entrypoint bash fastwam:installed -lc 'for p in /opt/mwam/bin/python /opt/conda/bin/python /usr/bin/python3 /usr/local/bin/python3 $(command -v python) ; do [ -x "$p" ] || continue; echo "python $p $("$p" -c "import sys; print(sys.version.split()[0])" 2>&1)"; "$p" -c "import torch; print(\"  torch\", torch.__version__, \"cuda\", torch.version.cuda, \"arch\", torch.cuda.get_arch_list())" 2>&1 | tail -n 1; "$p" -m pip list 2>/dev/null | grep -iE "^(torch|torchvision|diffusers|transformers|accelerate|einops|safetensors|huggingface|deepspeed|flash|numpy|hydra|omegaconf|fastwam) " | sed "s/^/  /"; done; ls / /workspace 2>/dev/null | tr "\\n" " " | head -c 600' \
    > $D/FASTWAM_INSTALLED.txt 2>&1
  head -n 40 $D/FASTWAM_INSTALLED.txt | while IFS= read -r l; do say "  $l"; done
else say "no image fastwam:installed"; fi

say "===== 5 model files"
# 12-19 03:2x (user): HF_ENDPOINT from the caller's environment (e.g. HF_ENDPOINT=https://hf-mirror.com) is passed into the
# download containers. A Hugging Face token the user saved himself (~/.cache/huggingface/token, mode 600) is mounted
# read-only at $HF_HOME/token only when the endpoint is huggingface.co itself -- a mirror would receive it. This script
# never reads or prints the token.
HFENV=""
[ -n "${HF_ENDPOINT:-}" ] && HFENV="-e HF_ENDPOINT=$HF_ENDPOINT"
say "HF endpoint ${HF_ENDPOINT:-https://huggingface.co (default)}"
TOK=$HOME/.cache/huggingface/token
case "${HF_ENDPOINT:-https://huggingface.co}" in
  https://huggingface.co|https://huggingface.co/)
    if [ -s $TOK ]; then HFENV="$HFENV -v $TOK:/tmp/hf/token:ro"; say "HF token: the user's file is mounted (not read here)"
    else say "HF token: none (unauthenticated)"; fi;;
  *) say "HF token: not used with a mirror (it would be sent to ${HF_ENDPOINT})";;
esac
B=$D/FastWAM/resources/base
if has base; then say "LIBERO base checked before"
else
  # 12-19 03:1x: as root (the image's venv Python lives under /root, so --user cannot start it), files handed back to
  # $(id -u):$(id -g) by hf_fetch.py; progress bars in $D/DL_base.log
  docker run --rm --network host -e HOME=/tmp -e HF_HOME=/tmp/hf -e HF_HUB_DOWNLOAD_TIMEOUT=60 -e HF_HUB_DISABLE_XET=${HF_HUB_DISABLE_XET:-1} $HFENV -v $D/FastWAM/resources:/res \
    -v $R:/mwam:ro $IMG uv run --no-sync python /mwam/scripts/robomme/hf_fetch.py yuanty/fastwam --local-dir /res/base \
    --files libero_optional_idm_2cam224.pt libero_optional_idm_2cam224_dataset_stats.json --owner $(id -u):$(id -g) \
    > $D/DL_base.log 2>&1 || { tail -n 5 $D/DL_base.log; fail "LIBERO base download"; }
  sz=$(stat -c %s $B/libero_optional_idm_2cam224.pt); sh=$(sha256sum $B/libero_optional_idm_2cam224.pt | cut -c1-8)
  [ "$sz" = 12041735545 ] && [ "$sh" = 26b4efff ] || fail "LIBERO base: $sz bytes, sha256 $sh... (the 5090 copy of 11-23: 12041735545, 26b4efff...)"
  done_ base; say "LIBERO base ok ($sz bytes, sha256 $sh...)"
fi
if has encoders; then say "encoders fetched before"
else
  hfdl() { docker run --rm --network host -e HOME=/tmp -e HF_HOME=/tmp/hf -e HF_HUB_DOWNLOAD_TIMEOUT=60 -e HF_HUB_DISABLE_XET=${HF_HUB_DISABLE_XET:-1} $HFENV \
             -v $D/FastWAM/resources:/res -v $R:/mwam:ro $IMG uv run --no-sync python /mwam/scripts/robomme/hf_fetch.py \
             Wan-AI/Wan2.2-TI2V-5B --local-dir /res/encoders/Wan2.2-TI2V-5B --owner $(id -u):$(id -g) "$@"; }
  hfdl --files Wan2.2_VAE.pth models_t5_umt5-xxl-enc-bf16.pth >> $D/DL_enc.log 2>&1 || { tail -n 5 $D/DL_enc.log; fail "encoder download"; }
  hfdl --include 'google/umt5-xxl/*' >> $D/DL_enc.log 2>&1 || { tail -n 5 $D/DL_enc.log; fail "tokenizer download"; }
  done_ encoders
  say "encoders: $(cd $D/FastWAM/resources/encoders/Wan2.2-TI2V-5B && ls -la Wan2.2_VAE.pth models_t5_umt5-xxl-enc-bf16.pth 2>&1 | awk '{print $9, $5}' | tr '\n' ' '); tokenizer files $(ls $D/FastWAM/resources/encoders/Wan2.2-TI2V-5B/google/umt5-xxl 2>/dev/null | wc -l)"
fi
say "DONE (stage A; next: the policy side, chosen from step 4's report)"
