#!/usr/bin/env bash
# 8-GPU RTX 5090 server HOST, 12-26 13:5x (Opus; D-1225-1: B1 and its control obs_s1600 e10 are evaluated here if the A40
# is still taken on 12-27; user 13:31 "5090的环境安装你给我命令吧"). The RMBench closed loop's environment, next to
# RoboMME's (nothing of RoboMME changes): one long-lived container mwam-rmb from mwam-policy:latest (its /opt/mwam =
# FastWAM's own venv, torch 2.7.1+cu128 for sm_120) holding the RMBench simulator env that
# scripts/memory_v2/migrate/sim5090.sh builds (the dual 5090's recipe of 11-07: python 3.10, conda CUDA 12.8.1,
# torch 2.7.1 cu128, every other package at the A100 / A40 version, CuRobo / PyTorch3D built for sm_120 from the
# A40's own sources). The A40 ships what is missing (scripts/rmbench_x8/a40_x8kit.sh) through the cache relay.
# Steps (rerunning one is safe; long ones run detached inside mwam-rmb and write their own logs):
#   check      read-only, ~1 min: paths, disks, CPUs, memory, images, GPUs, the network routes the build uses
#   container  create mwam-rmb (if absent) and install compilers / Vulkan / build tools in it (apt), ~5-10 min
#   env        detached: miniforge + /opt/rmbench-env (python 3.10, CUDA 12.8.1 dev)          log ~/mwam/results/rmb_env.log
#   simkit     fetch rmb_x8_simkit_v1 (sha256 checked) -> outputs/migration_5090_v1/simkit    log ~/mwam/results/rmb_simkit.log
#   build      detached: pip (torch cu128 + the A40's exact versions), CuRobo / PyTorch3D (sm_120)  log ~/mwam/results/rmb_build.log
#   fetch      detached: download rmb_x8_kit_v1 (sha256 checked), obs_cf1600 e10 (B1) and, in parallel, Fast-WAM's
#              RoboTwin base from the public yuanty/fastwam (sha256 checked)  log ~/mwam/results/rmb_fetch.log (+ _base)
#   unpack     unpack the kit (and rmb_x8_kit2_v1 if fetched) into the container's folders; never overwrites a file that
#              is already there (tar --skip-old-files: RoboMME's resources stay as they are); list what is still missing
#   probe      one healthy GPU idle for 3 min, ~5 min, in its own container that sees only that GPU (image
#              mwam-rmb:sm120 = docker commit of mwam-rmb): sim5090.sh check + the online preflight  log ~/mwam/results/rmb_probe.log
#   resume     after a reboot (12-26 20:4x): start mwam-rmb again, restart our two loops (autopilot, results push) if
#              they are not running, and restart the downloads if obs_cf1600 e10 is not complete. No GPU.
#   smoke      12-27: the first closed-loop episodes here, ~20-40 min on ONE healthy GPU idle for 3 min, detached in its own
#              container mwam-rmb-smoke (sees only that GPU). First puts two things a closed loop needs and the probe does not
#              test into mwam-rmb (then re-commits mwam-rmb:sm120): pynvml in the policy env (the loop records the GPU's uuid
#              with it) and Intel's Open Image Denoise 2.3.3 at /opt/oidn-2.3.3 (SAPIEN's bundled OIDN 2.0.1 has no CUDA
#              kernels for RTX 50 GPUs: undenoised renders, the 11-11 collapse; online.py loads 2.3.3 where it exists).
#              Then obs_s1600 e10, execute 8, seed-42 bank scenes 1-5 (its A40 run v21/obs_s1600_e10 is the reference;
#              descriptive only).   logs ~/mwam/results/rmb_smoke.log, rmb_smoke_run.log, rmb_smoke_mem.log
#   smokecheck read-only: is the smoke container still running, its last lines, denoiser, GPU memory peak, each episode
#   status     the last lines of every log above
# Folders: the container's /opt/rmbench-env, /opt/miniforge, /restore-tmp, /mnt/tmp live in $RMB (next to the checkout,
# on its disk); $RES (readlink -f ~/mwam/FastWAM) is mounted read-write at /workspace/FastWAM (RMBench goes into it).
# No token is ever read here: fetches go through robomme_8x_fetch.sh (the token file mounted read-only into its own
# short-lived container).
# 12-26 14:2x: machine chosen from the user's survey of both 8-GPU 5090 boxes (rmb_survey_*.log, 14:04): the ".36" box,
# which already holds ~/mwam (checkout and resources on /data/hhy/mwam, 2.7 TB free), the mwam-policy / robomme images,
# the autopilot and the results push; the ".35" box has none of them, /data at 94 %, and another user's jobs on 3 GPUs.
set -u
export LC_ALL=C          # the host's locale is Chinese: free / lscpu / df headers are parsed below
D=${D:-$HOME/mwam}
R=$D/FastWAM-memory2
RR=$(readlink -f $R)
RES=$(readlink -f $D/FastWAM)
RMB=$(dirname $RR)/rmb
L=$D/results
C=mwam-rmb
CW=/workspace/FastWAM-memory2
PIMG=${POLICY_IMG:-mwam-policy:latest}
SIM=$CW/scripts/memory_v2/migrate/sim5090.sh
mkdir -p $L
STEP=${1:?check | container | env | simkit | build | fetch | unpack | probe | resume | smoke | smokecheck | status}
LOG=$L/rmb_$STEP.log
case "$STEP" in status|smokecheck) ;; *) exec > >(tee -a $LOG) 2>&1 ;; esac
say() { echo "[rmb-x8] $(date '+%F %T') $*"; }
up() { docker inspect -f '{{.State.Running}}' $C 2>/dev/null | grep -q true; }
need_up() { up || { say "container $C is not running: run step container first"; exit 1; }; }
icd() {   # 12-26 17:4x: mwam-policy has no Vulkan ICD file (the toolkit injects NVIDIA's libraries, not the json):
          # copy the host's /etc/vulkan/icd.d/nvidia_icd.json in (sim5090.sh points VK_ICD_FILENAMES at it)
  docker exec $C test -s /etc/vulkan/icd.d/nvidia_icd.json && return 0
  [ -s /etc/vulkan/icd.d/nvidia_icd.json ] || { say "the host has no /etc/vulkan/icd.d/nvidia_icd.json"; return 1; }
  docker exec $C mkdir -p /etc/vulkan/icd.d && docker cp /etc/vulkan/icd.d/nvidia_icd.json $C:/etc/vulkan/icd.d/nvidia_icd.json \
    && say "copied the host's Vulkan ICD file into $C: $(docker exec $C cat /etc/vulkan/icd.d/nvidia_icd.json | tr -d '\n ' | cut -c1-120)"
}
look() {  # read-only: what the container's /workspace/FastWAM (= $RES) already holds that a closed loop reads
  say "in $RES (mounted at /workspace/FastWAM):"
  for p in resources/base resources/encoders resources/tokenizer/google/umt5-xxl resources/prepared_dense_h100_v1 resources/RMBench \
           scripts/memory_s1 src/fastwam/memory_s1 outputs/s1_dense_joint_h100_v1 outputs/s1_controlled_retraining_h100_v1/frozen; do
    if [ -e $RES/$p ]; then echo "  present $p ($(du -sh $RES/$p 2>/dev/null | cut -f1))"; else echo "  absent  $p"; fi
  done
  ls $RES/resources/base $RES/resources/encoders 2>/dev/null | sed 's/^/    /'
  if [ -d $RES/.git ]; then echo "  git: $(git -C $RES log --oneline -1 2>/dev/null | cut -c1-60) branch $(git -C $RES branch --show-current 2>/dev/null)"; fi
  return 0   # 12-26 18:4x: look is read-only and must never fail its caller (simkit && fetch stopped on a false test)
}

check() {
  say "code $(git -C $R log --oneline -1 | cut -c1-70)"
  say "checkout $R -> $RR; resources $D/FastWAM -> $RES; env folders -> $RMB"
  df -h $RR $RES / | sed 's/^/  /'
  say "CPUs $(nproc); memory $(free -g | awk '/Mem:/ {print $2" GB, "$7" GB available"}')"
  say "images"; docker images --format '  {{.Repository}}:{{.Tag}} {{.Size}} {{.CreatedSince}}' | head -n 12
  say "containers"; docker ps -a --format '  {{.Names}} {{.Image}} {{.Status}}' | head -n 15
  say "GPUs"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | sed 's/^/  /'
  say "already here: resources/RMBench $( [ -d $RES/resources/RMBench ] && du -sh $RES/resources/RMBench | cut -f1 || echo absent);" \
      "simkit $( [ -f $RR/outputs/migration_5090_v1/simkit/KIT.json ] && echo present || echo absent);" \
      "env $( [ -x $RMB/env/bin/python ] && echo present || echo absent)"
  say "network (HTTP code, seconds; from this host)"
  for u in https://github.com/conda-forge/miniforge/releases/download/25.3.1-0/Miniforge3-Linux-x86_64.sh \
           https://conda.anaconda.org/conda-forge/noarch/repodata.json.zst \
           https://conda.anaconda.org/nvidia/label/cuda-12.8.1/linux-64/repodata.json \
           https://pypi.org/simple/sapien/ https://download.pytorch.org/whl/cu128/torch/ https://huggingface.co/api/models/gpt2; do
    printf '  %-95s %s\n' "$u" "$(curl -s -o /dev/null -I -L --max-time 30 -w '%{http_code} %{time_total}s' "$u" 2>&1)"
  done
  say "the policy image: OS, compilers, CUDA, Vulkan ICD, its python"
  docker run --rm --gpus all -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video $PIMG bash -c '
    . /etc/os-release; echo "  $PRETTY_NAME"; for b in gcc gcc-12 g++-12 nvcc curl git apt-get; do echo "  $b: $(command -v $b || echo -)"; done
    ls /etc/vulkan/icd.d /usr/share/vulkan/icd.d 2>/dev/null | sed "s/^/  icd: /"
    /opt/mwam/bin/python -c "import sys, torch; print(\"  /opt/mwam:\", sys.version.split()[0], torch.__version__, torch.version.cuda, torch.cuda.device_count(), \"GPUs\")"' 2>&1 | tail -n 20
}

container() {
  if up; then say "$C already running"
  elif docker inspect $C > /dev/null 2>&1; then say "$C exists but stopped: start"; docker start $C > /dev/null || exit 1
  else
    mkdir -p $RMB/env $RMB/miniforge $RMB/restore-tmp $RMB/tmp
    say "create $C from $PIMG (all GPUs visible; each step picks its own GPU, the container holds none)"
    docker run -d --name $C --gpus all --network host --ipc host --ulimit nofile=65536:65536 \
      -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -e HOME=/root \
      -v $RR:$CW -v $RES:/workspace/FastWAM -v $RMB/env:/opt/rmbench-env -v $RMB/miniforge:/opt/miniforge \
      -v $RMB/restore-tmp:/restore-tmp -v $RMB/tmp:/mnt/tmp -v $L:/results \
      $PIMG sleep infinity > /dev/null || { say "docker run FAILED"; exit 1; }
  fi
  say "apt: compilers, build tools, Vulkan / GL libraries (as install_environments.sh system)"
  docker exec -e DEBIAN_FRONTEND=noninteractive $C bash -c 'apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    gcc-12 g++-12 build-essential git curl ca-certificates zstd cmake ninja-build \
    libvulkan1 vulkan-tools libgl1 libglib2.0-0 libegl1 libx11-6 libxext6 libsm6 ffmpeg > /tmp/apt.log 2>&1; rc=$?; tail -n 3 /tmp/apt.log; exit $rc' \
    || { say "apt FAILED (log above)"; exit 1; }
  docker exec $C bash -c 'echo "  gcc-12: $(gcc-12 --version | head -1)"'
  icd
  say "$C ready"
}

env_() {
  need_up
  say "detached in $C: sim5090.sh conda, then env (log $L/rmb_env.log; sim5090's own log $RES/outputs/fused_environment_5090_sm120/SIM_5090.log)"
  docker exec -d $C bash -c "{ bash $SIM conda && bash $SIM env; echo \"[rmb-x8] \$(date '+%F %T') env step exit code \$?\"; } >> /results/rmb_env.log 2>&1"
  say "started; follow: tail -f $L/rmb_env.log"
}

simkit() {
  need_up
  say "fetch rmb_x8_simkit_v1 from the cache relay (every file sha256 checked)"
  bash $R/scripts/robomme/robomme_8x_fetch.sh cache rmb_x8_simkit_v1 outputs/x8_kit || { say "fetch FAILED (not on the relay yet? the A40 uploads it)"; exit 1; }
  docker exec $C bash -c "mkdir -p $CW/outputs/migration_5090_v1 && rm -rf $CW/outputs/migration_5090_v1/simkit \
    && cp -a $CW/outputs/x8_kit/rmb_x8_simkit_v1 $CW/outputs/migration_5090_v1/simkit" \
    || { say "copy FAILED"; exit 1; }
  say "simkit in place: $RR/outputs/migration_5090_v1/simkit ($(find $RR/outputs/migration_5090_v1/simkit -type f | wc -l) files)"
  icd
  look
}

build() {
  need_up
  [ -f $RR/outputs/migration_5090_v1/simkit/KIT.json ] || { say "no simkit yet: run step simkit first"; exit 1; }
  grep -q 'env step exit code 0' $L/rmb_env.log 2>/dev/null || { say "step env has not finished (tail -n 5 $L/rmb_env.log): run build after it prints 'env step exit code 0'"; exit 1; }
  icd
  say "detached in $C: sim5090.sh pip, then build (CuRobo + PyTorch3D for sm_120, MAX_JOBS ${MAX_JOBS:-12} x 2)"
  docker exec -d -e MAX_JOBS=${MAX_JOBS:-12} $C bash -c "{ bash $SIM pip && bash $SIM build; echo \"[rmb-x8] \$(date '+%F %T') build step exit code \$?\"; } >> /results/rmb_build.log 2>&1"
  say "started; follow: tail -f $L/rmb_build.log"
}

fetch() {   # detached: both downloads (the long part: ~14 GB kit + 12 GB export at a few MB/s)
  if [ "${INNER:-}" != 1 ]; then
    say "detached: download rmb_x8_kit_v1, then obs_cf1600 e10 (log $L/rmb_fetch.log)"
    INNER=1 setsid nohup bash $R/scripts/rmbench_x8/rmb_x8.sh fetch > /dev/null 2>&1 < /dev/null &
    say "started (pid $!); follow: tail -f $L/rmb_fetch.log"; return 0
  fi
  local n bpid
  # 12-26 18:4x: the RMBench policy builds its model from Fast-WAM's RoboTwin base before loading an export
  # (fullft/model.py FullModel.from_release); this machine has only the LIBERO base (RoboMME). Public repo yuanty/fastwam
  # (scripts/memory_s1/download_resources.py), sha256 as recorded in scripts/memory_s1/portable/recovery.py. In parallel.
  base_dl > $L/rmb_fetch_base.log 2>&1 &
  bpid=$!
  say "RoboTwin base download started in parallel (pid $bpid, log $L/rmb_fetch_base.log)"
  for n in rmb_x8_kit_v1 ${EXTRA_KITS:-}; do
    # 12-26 20:4x: once verified, a kit is not fetched again (after unpack its export has moved out of the folder)
    [ -f $L/rmb_fetched_$n ] && { say "$n already downloaded and verified ($(cat $L/rmb_fetched_$n))"; continue; }
    say "download $n from the cache relay (every file sha256 checked)"
    bash $R/scripts/robomme/robomme_8x_fetch.sh cache $n outputs/x8_kit || { say "$n download FAILED"; exit 1; }
    date '+%F %T' > $L/rmb_fetched_$n
    say "$n downloaded: $(du -sh $RR/outputs/x8_kit/$n | cut -f1)"
  done
  say "download obs_cf1600 e10 (B1) from the export relay (sha256 checked)"
  bash $R/scripts/robomme/robomme_8x_fetch.sh export obs_cf1600 e10 || { say "obs_cf1600 e10 download FAILED"; exit 1; }
  say "waiting for the RoboTwin base download (pid $bpid)"
  if wait $bpid; then say "RoboTwin base: ok ($(tail -n 2 $L/rmb_fetch_base.log | tr '\n' ' '))"
  else say "RoboTwin base download FAILED: $(tail -n 3 $L/rmb_fetch_base.log | tr '\n' ' ')"; exit 1; fi
  say "fetch step done"
}

base_dl() {   # inside mwam-rmb (root; /workspace/FastWAM = $RES, read-write); public files, no token
  docker exec -e HF_HOME=/tmp/hf -e HF_HUB_DISABLE_XET=1 -e HF_HUB_DOWNLOAD_TIMEOUT=60 $C bash -c "mkdir -p /workspace/FastWAM/resources/base && cd /workspace/FastWAM/resources/base && /opt/mwam/bin/python - <<'PY'
import hashlib, os, sys
from huggingface_hub import hf_hub_download
want = {'robotwin_uncond_3cam_384.pt': '776475b22566a791854ecf31cf3b50f25e7d8d94c343132ec16eb94994aa9e63',
        'robotwin_uncond_3cam_384_dataset_stats.json': '7a02c46cfc8c5e746c0afbe41fca73f723eda34cbc083f8ca54f76d8f7468095'}
for name, sha in want.items():
    if not os.path.exists(name):
        for attempt in range(1, 4):
            try:
                hf_hub_download(repo_id='yuanty/fastwam', filename=name, local_dir='.')
                break
            except Exception as e:
                print('[base]', name, 'attempt', attempt, type(e).__name__, e, flush=True)
                if attempt == 3:
                    sys.exit(1)
    h = hashlib.sha256()
    with open(name, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    ok = h.hexdigest() == sha
    print('[base]', name, os.path.getsize(name), 'bytes, sha256', h.hexdigest()[:12], 'OK' if ok else 'MISMATCH (expected ' + sha[:12] + ')', flush=True)
    if not ok:
        sys.exit(1)
PY"
}

unpack() {   # into the container's folders; tar --skip-old-files: nothing already on this machine is overwritten
  need_up
  local n K t
  if [ ! -f $RR/outputs/x8_kit/rmb_x8_kit2_v1/RELAY_MANIFEST.json ]; then   # small (code + small files): fetched here
    say "download rmb_x8_kit2_v1 (small) from the cache relay"
    bash $R/scripts/robomme/robomme_8x_fetch.sh cache rmb_x8_kit2_v1 outputs/x8_kit || say "rmb_x8_kit2_v1 not available (yet): unpacking without it"
  fi
  for n in rmb_x8_kit_v1 rmb_x8_kit2_v1; do
    K=$RR/outputs/x8_kit/$n
    [ -f $K/RELAY_MANIFEST.json ] || { [ $n = rmb_x8_kit_v1 ] && { say "$n not downloaded yet: run step fetch"; exit 1; }; continue; }
    [ -f $K/.unpacked ] && { say "$n already unpacked"; continue; }
    for t in fw m2 code; do
      ls $K/$t.tar.part* > /dev/null 2>&1 || continue
      local dest; case $t in fw) dest=/workspace/FastWAM;; m2) dest=$CW;; code) dest=/restore-tmp;; esac
      local hostdest; case $t in fw) hostdest=$RES;; m2) hostdest=$RR;; code) hostdest=$RMB/restore-tmp;; esac
      local have; have=$(grep -v '/$' $K/$t.list | while read -r f; do [ -e "$hostdest/$f" ] && echo x; done | wc -l)
      say "$n $t -> $dest: $(grep -vc '/$' $K/$t.list) files, $have already here (kept as they are)"
      docker exec $C bash -c "cat $CW/outputs/x8_kit/$n/$t.tar.part* | tar -x --skip-old-files -C $dest" || { say "unpack $n $t FAILED"; exit 1; }
    done
    if [ -d $K/exports/obs_s1600_e10 ]; then
      docker exec $C bash -c "set -e; mkdir -p $CW/outputs/fullft/exports/obs_s1600_e10; cd $CW/outputs/fullft/exports/obs_s1600_e10
        [ -f export_e10.pt ] || mv -f $CW/outputs/x8_kit/$n/exports/obs_s1600_e10/export_e10.pt* .
        sha256sum export_e10.pt | cut -c1-64 > /tmp/s; grep -o '^[0-9a-f]\{64\}' export_e10.pt.sha256 | diff -q - /tmp/s" \
        || { say "obs_s1600 e10: sha256 does NOT match the A40's"; exit 1; }
      say "obs_s1600 e10 in outputs/fullft/exports, sha256 matches the A40's"
    fi
    { date > $K/.unpacked; } 2>/dev/null || docker exec $C bash -c "date > $CW/outputs/x8_kit/$n/.unpacked"   # root-owned folder
  done
  icd
  say "the dense run's IDENTITY paths, as the container sees them"
  docker exec $C bash -c "/opt/mwam/bin/python - <<'PY'
import json
from pathlib import Path
fw = Path('/workspace/FastWAM')
ident = json.loads((fw / 'outputs/s1_dense_joint_h100_v1/IDENTITY.json').read_text())
for k, v in sorted((ident.get('config', {}).get('paths') or {}).items()):
    p = Path(str(v)); p = p if p.is_absolute() else fw / p
    print(f'  {\"ok     \" if p.exists() else \"MISSING\"} {k}: {p}')
PY"
  look
  say "obs_cf1600 e10 here: $(ls -la $RR/outputs/fullft/exports/obs_cf1600_e10/export_e10.pt 2>&1 | awk '{print $5, $NF}')"
}

idle_gpu() {   # "index uuid" of a healthy GPU idle (< 1000 MiB, 0 %) at every look for 3 minutes, else nothing.
               # 12-26 23:5x (GPU 6 of the .36 box: "Unable to determine the device handle ... Unknown Error"): a GPU
               # nvidia-smi cannot read (no GPU- uuid or non-numeric memory / utilisation) is never chosen.
  local ok="" cand i
  for i in $(seq 1 18); do
    cand=$(nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader,nounits 2>/dev/null \
      | awk -F', ' '$2 ~ /^GPU-/ && $3 ~ /^[0-9]+$/ && $4 ~ /^[0-9]+$/ && $3 < 1000 && $4 == 0 {print $1" "$2}' | sort)
    if [ $i = 1 ]; then ok="$cand"; else ok=$(comm -12 <(echo "$ok") <(echo "$cand")); fi
    [ -z "$ok" ] && return 1
    sleep 10
  done
  echo "$ok" | head -n 1
}

probe() {   # 12-26 23:5x: in a short-lived container that sees ONE healthy GPU (docker --gpus device=<uuid>): CUDA and
            # Vulkan (SAPIEN enumerates every GPU it can see) never touch another card, a broken one included
  need_up
  icd
  local IMG=mwam-rmb:sm120
  docker exec $C rm -rf /root/.cache/pip           # pip's download cache from the build step: not needed, not kept
  docker commit -m "rmb_x8.sh probe $(date '+%F %T')" $C $IMG > /dev/null || { say "docker commit FAILED"; exit 1; }
  say "image $IMG = mwam-policy + this container's apt packages, Vulkan ICD file and /opt/rmbench-fused-env link (env, data, code stay in the mounted folders)"
  local G U
  read -r G U < <(idle_gpu) || true
  [ -n "${U:-}" ] || { say "no healthy GPU idle for 3 minutes: try again later"; exit 1; }
  run_array $U
  say "GPU $G ($U), alone in a probe container: sim5090.sh check (imports, versions vs the A40, CUDA matmul, SAPIEN render)"
  "${RUN[@]}" bash $SIM check; say "check exit code $?"
  say "GPU $G: online preflight (MWAM_DENSE_VERIFY=0, MWAM_TEXT_SOURCE=cache)"
  "${RUN[@]}" env MWAM_DENSE_VERIFY=0 MWAM_TEXT_SOURCE=cache PYTHONPATH=$CW/src \
    bash -c "cd $CW && timeout 1500 /opt/mwam/bin/python -m fastwam.memory_v2.online preflight --root /workspace/FastWAM 2>&1 | tail -n 150"
  say "preflight exit code $?"
}

resume() {   # 12-26 20:4x: the .36 box is being rebooted (GPU trouble); everything below survives a reboot on disk
  container                                       # docker start if stopped; apt is a no-op; the ICD file is checked
  if pgrep -f "bash $D/bin/autopilot.sh" > /dev/null; then say "autopilot running"
  else
    mkdir -p $D/bin && cp $R/scripts/robomme/robomme_8x_autopilot.sh $D/bin/autopilot.sh
    setsid nohup bash $D/bin/autopilot.sh >> $D/autopilot.log 2>&1 < /dev/null &
    say "autopilot restarted (pid $!; its queue is empty: nothing starts on a GPU)"
  fi
  bash $R/scripts/fullft/results_push.sh start 30 2>&1 | tail -n 2
  local E=$RR/outputs/fullft/exports/obs_cf1600_e10/export_e10.pt
  if [ -f $E ] && [ -f $E.sha256 ] && [ "$(sha256sum $E | cut -c1-64)" = "$(grep -o '^[0-9a-f]\{64\}' $E.sha256)" ]; then
    say "obs_cf1600 e10 complete (sha256 matches)"
  else
    say "obs_cf1600 e10 not complete: downloads restarted (finished files are only re-checked)"
    fetch
  fi
  return 0
}

run_array() {   # $1 = one GPU's uuid, then extra docker run options: sets RUN (a container that sees only that GPU)
  RUN=(docker run --rm "${@:2}" --gpus "device=$1" --network host --ipc host --ulimit nofile=65536:65536
    -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -e HOME=/root
    -v $RR:$CW -v $RES:/workspace/FastWAM -v $RMB/env:/opt/rmbench-env -v $RMB/miniforge:/opt/miniforge
    -v $RMB/restore-tmp:/restore-tmp -v $RMB/tmp:/mnt/tmp -v $L:/results mwam-rmb:sm120)
}

OIDN=/opt/oidn-2.3.3      # online.py OIDN_FIX = /opt/oidn-2.3.3/lib (the simulator process preloads it where it exists)
OIDN_URL=https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz
OIDN_SHA=3c385230d9e6f63527ba72f2229594dbac5051674219d72e0044b5d0b841796f   # 64,809,031 B (Opus downloaded it 12-27 14:16)
OIDN_SIZE=64809031
SC=mwam-rmb-smoke
SMOKE_N=${SMOKE_N:-5}

fixes() {   # 12-27 14:3x: what the probe's preflight showed missing for a closed loop (pynvml) and what it does not test (OIDN)
  local changed=0
  if docker exec $C /opt/mwam/bin/python -c "import pynvml" 2>/dev/null; then say "policy env: pynvml present"
  else
    say "policy env: pynvml missing (the closed loop records the GPU's uuid with it): pip install nvidia-ml-py"
    docker exec $C /opt/mwam/bin/python -m pip install -q nvidia-ml-py 2>&1 | tail -n 3
    docker exec $C /opt/mwam/bin/python -c "import pynvml" || { say "pynvml still missing"; return 1; }
    say "policy env: pynvml installed ($(docker exec $C /opt/mwam/bin/python -m pip show nvidia-ml-py 2>/dev/null | grep -i '^version'))"
    changed=1
  fi
  if docker exec $C test -e $OIDN/lib/libOpenImageDenoise.so.2; then say "Open Image Denoise 2.3.3 present at $OIDN"
  else
    say "Open Image Denoise 2.3.3 -> $OIDN (Intel's release, size and sha256 checked; nothing else in the container changes)"
    docker exec -i $C /opt/mwam/bin/python - "$OIDN_URL" "$OIDN_SHA" "$OIDN_SIZE" <<'PY' || { say "OIDN download FAILED"; return 1; }
import hashlib, sys, urllib.request
url, sha, size = sys.argv[1], sys.argv[2], int(sys.argv[3])
urllib.request.urlretrieve(url, "/tmp/oidn.tgz")
data = open("/tmp/oidn.tgz", "rb").read()
got = hashlib.sha256(data).hexdigest()
print(f"  downloaded {len(data):,} B sha256 {got}")
sys.exit(0 if (got == sha and len(data) == size) else 3)
PY
    docker exec $C mkdir -p $OIDN && docker exec $C tar -xzf /tmp/oidn.tgz -C $OIDN --strip-components=1 \
      || { say "OIDN unpack FAILED"; return 1; }
    docker exec $C rm -f /tmp/oidn.tgz
    docker exec $C test -e $OIDN/lib/libOpenImageDenoise_device_cuda.so.2.3.3 || { say "OIDN unpacked without its CUDA device library"; return 1; }
    say "Open Image Denoise 2.3.3 unpacked: $(docker exec $C du -sh $OIDN | cut -f1)"
    changed=1
  fi
  if [ $changed = 1 ] || ! docker image inspect mwam-rmb:sm120 > /dev/null 2>&1; then
    docker exec $C rm -rf /root/.cache/pip
    docker commit -m "rmb_x8.sh fixes $(date '+%F %T')" $C mwam-rmb:sm120 > /dev/null || { say "docker commit FAILED"; return 1; }
    say "image mwam-rmb:sm120 re-committed"
  fi
  return 0
}

smoke() {
  need_up
  icd
  fixes || exit 1
  local E=outputs/fullft/exports/obs_s1600_e10/export_e10.pt B=outputs/memory_v2/closed_loop/scenes_seed42_n100_observe_and_pickup
  local OUT=outputs/memory_v2/closed_loop/x8smoke
  [ -f $RR/$E ] || { say "missing $RR/$E (step unpack puts it there)"; exit 1; }
  [ -e $RR/$B ] || { say "missing $RR/$B (the kit's scene bank)"; exit 1; }
  if docker ps -a --format '{{.Names}}' | grep -qx $SC; then
    say "container $SC already exists ($(docker inspect -f '{{.State.Status}}' $SC)): nothing started; smokecheck shows it"; exit 1
  fi
  local G U
  read -r G U < <(idle_gpu) || true
  [ -n "${U:-}" ] || { say "no healthy GPU idle for 3 minutes: try again later"; exit 1; }
  run_array $U --name $SC
  say "GPU $G ($U), container $SC: obs_s1600 e10, execute 8, observe_and_pickup seed-42 bank scenes 1-$SMOKE_N -> $RR/$OUT"
  echo "== $(date '+%F %T') smoke on GPU $G ($U)" >> $L/rmb_smoke_run.log
  setsid nohup "${RUN[@]}" env MWAM_DENSE_VERIFY=0 MWAM_TEXT_SOURCE=cache PYTHONPATH=$CW/src bash -c \
    "cd $CW && timeout 7200 /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint $CW/$E --label obs_s1600_e10 \
     --modes on --scenes $CW/$B --tasks observe_and_pickup --output $CW/$OUT --execute 8 --limit $SMOKE_N --stop-on-error; \
     echo \"[smoke] \$(date '+%F %T') exit code \$?\"" >> $L/rmb_smoke_run.log 2>&1 < /dev/null &
  setsid nohup bash -c "sleep 30; while docker inspect -f '{{.State.Running}}' $SC 2>/dev/null | grep -q true; do
    echo \"\$(date '+%F %T') \$(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader -i $U)\"; sleep 30; done" \
    >> $L/rmb_smoke_mem.log 2>&1 < /dev/null &
  say "started, detached (the first episode also JIT-builds CuRobo's kernels for sm_120). Read it with: bash $R/scripts/rmbench_x8/rmb_x8.sh smokecheck"
}

smokecheck() {   # read-only
  local O=outputs/memory_v2/closed_loop/x8smoke/obs_s1600_e10/on/observe_and_pickup
  say "container $SC: $(docker inspect -f '{{.State.Status}} since {{.State.StartedAt}}' $SC 2>/dev/null || echo 'not present (finished, or never started)')"
  echo "== last lines of $L/rmb_smoke_run.log"
  grep -v -E 'UserWarning|warn\(' $L/rmb_smoke_run.log 2>/dev/null | tail -n 25
  echo "== denoiser: $(grep -m1 -h 'Open Image Denoise from' $L/rmb_smoke_run.log 2>/dev/null || echo 'no line yet')"
  echo "== 'OIDN Error' lines: run log $(grep -c 'OIDN Error' $L/rmb_smoke_run.log 2>/dev/null); episode folders $(cat $RR/$O/seed_*/*.log 2>/dev/null | grep -c 'OIDN Error')"
  echo "== GPU memory: peak $(awk '{v=$3+0; if (v>m) m=v} END {print m+0}' $L/rmb_smoke_mem.log 2>/dev/null) MiB of 32607 ($(cat $L/rmb_smoke_mem.log 2>/dev/null | wc -l) samples, every 30 s)"
  echo "== episodes (result.json)"
  if up; then
    docker exec -i $C /opt/mwam/bin/python - "$CW/$O" <<'PY'
import glob, json, sys
rows = [json.load(open(f)) for f in glob.glob(sys.argv[1] + "/seed_*/result.json")]
for r in sorted(rows, key=lambda r: (r.get("ordinal") is None, r.get("ordinal") or 0, r.get("seed"))):
    print(f"  ordinal {r.get('ordinal')} seed {r.get('seed')}: success {int(bool(r.get('success')))} targets {r.get('executed_targets')} "
          f"termination {r.get('termination')} decisions {r.get('decisions')} policy_s {float(r.get('policy_seconds_mean') or 0):.2f} "
          f"sim_s {r.get('simulator_seconds')} wall_s {float(r.get('wall_seconds') or 0):.0f}")
print(f"finished {len(rows)}, successes {sum(bool(r.get('success')) for r in rows)}")
PY
  else
    ls -d $RR/$O/seed_* 2>/dev/null | sed 's/^/  /'; echo "  ($C not running: result.json not parsed)"
  fi
  return 0
}

status() {
  for s in check container env simkit build fetch unpack probe smoke; do
    [ -f $L/rmb_$s.log ] && { echo "== $L/rmb_$s.log"; tail -n 6 $L/rmb_$s.log; }
  done
  up && echo "== $C running" || echo "== $C NOT running"
}

case "$STEP" in
  check) check ;; container) container ;; env) env_ ;; simkit) simkit ;; build) build ;; fetch) fetch ;; unpack) unpack ;;
  probe) probe ;; resume) resume ;; smoke) smoke ;; smokecheck) smokecheck ;;
  status) status ;;
  *) say "unknown step $STEP"; exit 2 ;;
esac
