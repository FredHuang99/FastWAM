#!/usr/bin/env bash
# H100 HOST, 12-17 00:4x (Opus). Why: RoboMME's renderer (SAPIEN, Vulkan) does not start on the H100
# (vk::createInstanceUnique: ErrorIncompatibleDriver, robomme_setup_h100.sh smoke 00:27). The user's check 00:37: the
# host driver 580.82.07 has no NVIDIA Vulkan driver at all -- no nvidia_icd.json in /etc/vulkan/icd.d or
# /usr/share/vulkan/icd.d, no libGLX_nvidia / libEGL_nvidia / libnvidia-glvkspirv in ldconfig (a compute-only driver
# install), so the container toolkit (1.18.0) has nothing to hand to the container; vulkaninfo inside: "Found no
# drivers". Fix without touching the host: NVIDIA's own driver package of exactly the host's version is unpacked into
# a folder in the user's home (no root, no install), and only RoboMME's containers get its graphics libraries
# (read-only mount at /opt/nvlibs + VK_ICD_FILENAMES pointing at them). RoboMME's image itself stays the one built from
# commit 582ab30, as on the A40 and the 5090.
#   1 the driver version from nvidia-smi; download NVIDIA-Linux-x86_64-<ver>.run from download.nvidia.com (the
#     XFree86 path, else the datacenter path) into $H; unpack it there (--extract-only, no install)
#   2 copy its 64-bit libraries of that version (lib*.so.<ver>, libnvidia-api.so.1) into $H/nvlibs_<ver>, add the
#     .so.0 names of libGLX_nvidia / libEGL_nvidia, and write nvidia_icd.json pointing at /opt/nvlibs/libGLX_nvidia.so.0
#   3 test on GPU $G (default: the least used of 0-3): vulkaninfo --summary, then RoboMME's run_example.py on
#     PickXtimes test episode 0 (the same smoke as robomme_setup_h100.sh); writes $H/.done_vk on success
# Nothing is deleted; the host's driver, libraries and settings are not changed.
#   docker exec mwam-h100n bash -c 'cd /workspace/FastWAM-memory2 && git -c safe.directory="*" pull -q --ff-only origin memory2' && docker exec mwam-h100n cat /workspace/FastWAM-memory2/scripts/robomme/robomme_vk_h100.sh > ~/robomme_vk_h100.sh && nohup bash ~/robomme_vk_h100.sh > ~/robomme_vk_h100.log 2>&1 &
#   tail -n 25 ~/robomme_vk_h100.log
set -u
H=${H:-$HOME/robomme16}
IMG=robomme:582ab30
NOFILE=${NOFILE:-65536:65536}
say() { echo "[robomme-vk] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
mkdir -p $H/runs || fail "cannot create $H"
docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG (robomme_setup_h100.sh build first)"
VER=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader 2>/dev/null | head -n 1 | tr -d ' ')
[ -n "$VER" ] || fail "nvidia-smi gives no driver version"
L=$H/nvlibs_$VER
X=$H/nvdrv_$VER
say "host driver $VER; libraries go to $L"

if [ ! -s $L/nvidia_icd.json ]; then
  RUN=$H/NVIDIA-Linux-x86_64-$VER.run
  if [ ! -s $RUN ]; then
    for u in https://download.nvidia.com/XFree86/Linux-x86_64/$VER/NVIDIA-Linux-x86_64-$VER.run \
             https://us.download.nvidia.com/tesla/$VER/NVIDIA-Linux-x86_64-$VER.run; do
      say "download $u"
      curl -fsSL --retry 3 -o $RUN.part "$u" && mv $RUN.part $RUN && break
      say "not there"
    done
  fi
  [ -s $RUN ] || fail "could not download the $VER driver package"
  say "package $(du -h $RUN | cut -f1); unpacking (no install)"
  [ -d $X ] || sh $RUN --extract-only --target $X > $H/NVEXTRACT.log 2>&1 || { tail -n 5 $H/NVEXTRACT.log; fail "unpack $RUN"; }
  mkdir -p $L
  n=0
  for s in $X/lib*.so.$VER $X/libnvidia-api.so.1; do [ -f "$s" ] && cp -p "$s" $L/ && n=$((n + 1)); done
  [ -f $L/libGLX_nvidia.so.$VER ] || fail "no libGLX_nvidia.so.$VER in the package ($X)"
  ln -sf libGLX_nvidia.so.$VER $L/libGLX_nvidia.so.0
  [ -f $L/libEGL_nvidia.so.$VER ] && ln -sf libEGL_nvidia.so.$VER $L/libEGL_nvidia.so.0
  j=$(ls $X/nvidia_icd.json* 2> /dev/null | head -n 1)
  if [ -n "$j" ]; then
    sed -e 's#"library_path": *"[^"]*"#"library_path": "/opt/nvlibs/libGLX_nvidia.so.0"#' "$j" > $L/nvidia_icd.json
  else
    echo '{"file_format_version": "1.0.1", "ICD": {"library_path": "/opt/nvlibs/libGLX_nvidia.so.0", "api_version": "1.4.0"}}' > $L/nvidia_icd.json
  fi
  say "$n libraries copied ($(du -sh $L | cut -f1)); ICD file: $(tr -d '\n ' < $L/nvidia_icd.json | cut -c1-160)"
fi

if [ -z "${G:-}" ]; then
  G=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits | awk -F', ' '$1 <= 3' | sort -t, -k2 -n | head -n 1 | cut -d, -f1)
fi
VK="-e NVIDIA_DRIVER_CAPABILITIES=all -v $L:/opt/nvlibs:ro -e VK_ICD_FILENAMES=/opt/nvlibs/nvidia_icd.json -e VK_DRIVER_FILES=/opt/nvlibs/nvidia_icd.json -e LD_LIBRARY_PATH=/opt/nvlibs:/usr/local/nvidia/lib:/usr/local/nvidia/lib64"
echo "$VK" > $H/VK_FLAGS.txt
say "test on GPU $G ($(nvidia-smi --query-gpu=name,memory.used --format=csv,noheader -i $G))"
docker run --rm --ulimit nofile=$NOFILE --gpus "device=$G" $VK -v $H/runs:/app/runs $IMG bash -c \
  'vulkaninfo --summary 2>&1 | grep -E "deviceName|driverVersion|apiVersion|ERROR" | head -n 8; uv run --no-sync scripts/run_example.py --dataset test --task-id PickXtimes --episode-idx 0 --action-space-type joint_angle' \
  > $H/VK_SMOKE.log 2>&1
code=$?
grep -E "deviceName|driverVersion|apiVersion|ERROR|Task goal|Outcome|Error" $H/VK_SMOKE.log | head -n 20
[ $code = 0 ] || { tail -n 15 $H/VK_SMOKE.log; fail "RoboMME smoke with the unpacked driver libraries (log $H/VK_SMOKE.log)"; }
date '+%F %T' > $H/.done_vk
say "DONE: RoboMME renders on GPU $G with the $VER libraries (flags for later runs: $H/VK_FLAGS.txt)"
