#!/usr/bin/env bash
# mwam-a40, CPU lane, 12-26 13:5x (Opus; D-1225-1: B1 and its control obs_s1600 e10 move to the 8-GPU 5090 if the A40
# is still taken on 12-27; user 13:31 "5090的环境安装你给我命令吧"). What the 5090 needs from the A40 to run those RMBench
# closed loops: it has only RoboMME's images, and the one-time migration repos it would have used were deleted by the
# relay prune (relay_prune.py). Never a GPU (CUDA_VISIBLE_DEVICES is emptied). Uploads go to the cache relay
# hhyfred/memwam-caches (a repo every prune keeps; the folder's sha256 manifest goes up last and the receiver checks
# every file against it: scripts/fullft/cache_relay.py).
#   inv  : sizes of every candidate; the observe_and_pickup scene banks and text folder; the dense run's IDENTITY paths;
#          the dense code's identity() / sig() (what a closed loop authenticates); the online preflight (no GPU);
#          then uploads outputs/migration_5090_v1/simkit as rmb_x8_simkit_v1 (sim5090.sh's input: the A100/A40
#          package versions and the CuRobo / PyTorch3D build sources), unless it is already there
#   pack : rmb_x8_kit_v1 = fw.tar (resources/RMBench without data/demo_clean, data/download_cache, .git, __pycache__;
#          the dense joint run's top-level files), m2.tar (press/dense_observe_and_pickup_v1 = the text the closed loop
#          reads with MWAM_TEXT_SOURCE=cache; every observe_and_pickup scene bank), code.tar (/restore-tmp/dense_joint_v1),
#          each split into 4,000 MB parts, + exports/obs_s1600_e10 (the B1 control; hard links, no copy).
#          Stops before any upload if the kit exceeds KIT_MAX_GB (default 80).
# Log: /workspace/FastWAM-memory2/outputs/fullft/X8KIT_<mode>.log (append; in the A40 snapshot). Exit 0 = done.
set -u
MODE=${1:?inv or pack}
R=/workspace/FastWAM-memory2; FW=/workspace/FastWAM; DC=/restore-tmp/dense_joint_v1
K=$R/outputs/x8_kit
LOG=$R/outputs/fullft/X8KIT_$MODE.log
mkdir -p $K $R/outputs/fullft
exec > >(tee -a $LOG) 2>&1
say() { echo "[x8kit] $(date '+%F %T') $*"; }
export CUDA_VISIBLE_DEVICES=
P=/opt/hf-tools/bin/python; [ -x $P ] || P=/opt/mwam/bin/python
CR="$P $R/scripts/fullft/cache_relay.py"
cd $R
say "mode $MODE; code $(git log --oneline -1 | cut -c1-70); disk $(df -h $R/outputs | tail -1 | awk '{print $4" free"}')"

on_relay() { $CR ls 2>/dev/null | grep -qx "$1"; }

inv() {
  say "sizes (du -sb, bytes)"
  for p in $R/outputs/migration_5090_v1/simkit $FW/resources/RMBench $FW/resources/RMBench/data \
           $FW/resources/RMBench/data/demo_clean $FW/resources/RMBench/data/download_cache $FW/resources/RMBench/.git \
           $DC $FW/outputs/s1_dense_joint_h100_v1 $R/outputs/memory_v2/press/dense_observe_and_pickup_v1 \
           $R/outputs/fullft/exports/obs_s1600_e10 $R/outputs/fullft/exports/obs_cf1600_e10; do
    printf '  %14s  %s\n' "$(timeout 900 du -sb "$p" 2>/dev/null | cut -f1)" "$p"
  done
  say "resources/RMBench, top level (bytes)"
  timeout 900 du -sb $FW/resources/RMBench/* $FW/resources/RMBench/.[!.]* 2>/dev/null | sort -n | tail -n 30
  say "resources/RMBench/data, top level (bytes)"
  timeout 900 du -sb $FW/resources/RMBench/data/* 2>/dev/null | sort -n | tail -n 20
  say "the dense joint run, top level"
  ls -la $FW/outputs/s1_dense_joint_h100_v1 2>&1 | head -n 40
  say "dense code"; ls -la $DC 2>&1 | head -n 40
  say "observe_and_pickup scene banks"
  for b in $R/outputs/memory_v2/closed_loop/scenes_*observe_and_pickup*; do
    [ -e "$b" ] && echo "  $b: $(ls $b | wc -l) files, $(du -sb $b | cut -f1) B"
  done
  say "text folder (MWAM_TEXT_SOURCE=cache)"; find $R/outputs/memory_v2/press/dense_observe_and_pickup_v1 -maxdepth 3 | head -n 20
  say "exports here"; ls -la $R/outputs/fullft/exports/obs_s1600_e10 $R/outputs/fullft/exports/obs_cf1600_e10 2>&1
  say "exports on the relay (hhyfred/memwam-fullft)"
  for e in obs_s1600_e10 obs_cf1600_e10; do
    echo "  $e: $($P scripts/memory_v2/migrate/relay.py ls --prefix exports/$e --repo hhyfred/memwam-fullft 2>&1 | tr '\n' ' ')"
  done
  say "the dense run's IDENTITY config paths (resolved against $FW)"
  /opt/mwam/bin/python - <<'PY'
import json
from pathlib import Path
fw = Path("/workspace/FastWAM")
ident = json.loads((fw / "outputs/s1_dense_joint_h100_v1/IDENTITY.json").read_text())
for k, v in sorted((ident.get("config", {}).get("paths") or {}).items()):
    p = Path(str(v)); p = p if p.is_absolute() else fw / p
    if p.is_dir():
        size = sum(f.stat().st_size for f in p.rglob("*") if f.is_file())
    else:
        size = p.stat().st_size if p.exists() else -1
    print(f"  {k}: {v} -> {p} ({size} B)")
print("  IDENTITY keys:", sorted(ident.keys()))
PY
  say "dense code: identity() and sig() (what a closed loop authenticates)"
  grep -n 'def identity' -A 45 $DC/common.py 2>&1 | head -n 60
  grep -n 'def sig' -A 12 $DC/common.py 2>&1 | head -n 16
  say "simulator env here"; readlink -f /opt/rmbench-fused-env; /opt/rmbench-fused-env/bin/python -c 'import sys; print(sys.version)'
  say "online preflight (no GPU visible; parts that need one print an error)"
  PYTHONPATH=$R/src timeout 1500 /opt/mwam/bin/python -m fastwam.memory_v2.online preflight --root $FW 2>&1 | tail -n 150
  local S=$R/outputs/migration_5090_v1/simkit
  [ -f $S/KIT.json ] || { say "NO simkit at $S (KIT.json missing): stop"; return 1; }
  if on_relay rmb_x8_simkit_v1; then say "rmb_x8_simkit_v1 already on the relay"; return 0; fi
  say "upload $S -> rmb_x8_simkit_v1 ($(du -sb $S | cut -f1) B)"
  $CR put $S --name rmb_x8_simkit_v1 --tries 3 || { say "simkit upload FAILED"; return 1; }
  on_relay rmb_x8_simkit_v1 && say "rmb_x8_simkit_v1 on the relay (manifest present)"
}

pack() {
  local N=rmb_x8_kit_v1
  local D=$K/$N
  if on_relay $N; then say "$N already on the relay"; return 0; fi
  rm -rf $D; mkdir -p $D/exports/obs_s1600_e10
  local E=$R/outputs/fullft/exports/obs_s1600_e10
  [ -f $E/export_e10.pt ] || { say "no $E/export_e10.pt: stop"; return 1; }
  ln -f $E/export_e10.pt* $D/exports/obs_s1600_e10/ || cp -p $E/export_e10.pt* $D/exports/obs_s1600_e10/ || return 1
  say "fw.tar: resources/RMBench (no data/demo_clean, data/download_cache, .git) + the dense run's top-level files"
  local tops
  tops=$(cd $FW && find outputs/s1_dense_joint_h100_v1 -maxdepth 1 -type f | sort)
  (cd $FW && tar -cf - --exclude=resources/RMBench/data/demo_clean --exclude=resources/RMBench/data/download_cache \
     --exclude='.git' --exclude='__pycache__' resources/RMBench $tops) | split -b 4000m -d -a 3 - $D/fw.tar.part \
     || { say "fw.tar FAILED"; return 1; }
  say "m2.tar: text folder + observe_and_pickup scene banks"
  local banks
  banks=$(cd $R && ls -d outputs/memory_v2/closed_loop/scenes_*observe_and_pickup* 2>/dev/null)
  (cd $R && tar -cf - outputs/memory_v2/press/dense_observe_and_pickup_v1 $banks) | split -b 4000m -d -a 3 - $D/m2.tar.part \
     || { say "m2.tar FAILED"; return 1; }
  say "code.tar: /restore-tmp/dense_joint_v1"
  (cd /restore-tmp && tar -cf - --exclude='__pycache__' dense_joint_v1) | split -b 4000m -d -a 3 - $D/code.tar.part \
     || { say "code.tar FAILED"; return 1; }
  for t in fw m2 code; do cat $D/$t.tar.part* | tar -tf - > $D/$t.list; done
  /opt/mwam/bin/python - "$D" <<'PY'
import json, sys, time
from pathlib import Path
d = Path(sys.argv[1])
index = {"name": d.name, "created": time.strftime("%Y-%m-%d %H:%M:%S"), "made_on": "A40 mwam-a40",
         "unpack": {"fw": "/workspace/FastWAM", "m2": "/workspace/FastWAM-memory2", "code": "/restore-tmp"},
         "tars": {t: {"parts": sorted(p.name for p in d.glob(f"{t}.tar.part*")),
                      "members": sum(1 for _ in open(d / f"{t}.list"))} for t in ("fw", "m2", "code")},
         "exports": sorted(str(p.relative_to(d)) for p in (d / "exports").rglob("*") if p.is_file())}
(d / "KIT_INDEX.json").write_text(json.dumps(index, indent=1))
print(json.dumps(index, indent=1))
PY
  local total; total=$(du -sbL $D | cut -f1)
  say "kit $D: $total B in $(find $D -type f | wc -l) files"
  if [ "$total" -gt $(( ${KIT_MAX_GB:-80} * 1000000000 )) ]; then
    say "the kit exceeds ${KIT_MAX_GB:-80} GB: NOT uploaded (Opus decides what to leave out)"; return 1
  fi
  say "upload -> $N (cache relay; manifest last)"
  $CR put $D --name $N --tries 3 || { say "kit upload FAILED"; return 1; }
  on_relay $N && say "$N on the relay (manifest present)"
}

kit2() {   # 12-26 17:5x: small files of the FastWAM root that the A40's online preflight reads and the 5090 may lack
  local N=rmb_x8_kit2_v1
  local D=$K/$N
  if on_relay $N; then say "$N already on the relay"; return 0; fi
  rm -rf $D; mkdir -p $D
  local p
  for p in scripts/memory_s1 src resources/base/robotwin_uncond_3cam_384_dataset_stats.json resources/prepared_dense_h100_v1 \
           resources/tokenizer/google/umt5-xxl outputs/s1_controlled_retraining_h100_v1/frozen; do
    if [ -e $FW/$p ]; then echo "  $(du -sb $FW/$p | cut -f1) B  $p"; else echo "  absent  $p"; fi
  done
  (cd $FW && for p in scripts/memory_s1 src resources/base/robotwin_uncond_3cam_384_dataset_stats.json resources/prepared_dense_h100_v1 \
           resources/tokenizer/google/umt5-xxl outputs/s1_controlled_retraining_h100_v1/frozen; do
     [ -e "$p" ] && find "$p" -type f -size -50M -not -path '*/__pycache__/*' -not -name '*.pyc'; done) > $D/fw.files
  say "fw: $(wc -l < $D/fw.files) files (each under 50 MB, no __pycache__)"
  (cd $FW && tar -cf - -T $D/fw.files) | split -b 4000m -d -a 3 - $D/fw.tar.part || { say "tar FAILED"; return 1; }
  cat $D/fw.tar.part* | tar -tf - > $D/fw.list
  printf '{"name": "%s", "made_on": "A40 mwam-a40", "unpack": {"fw": "/workspace/FastWAM"}}\n' $N > $D/KIT_INDEX.json
  say "kit $D: $(du -sb $D | cut -f1) B; upload -> $N"
  $CR put $D --name $N --tries 3 2>&1 | grep -a -v -e '%|' -e '█' || true
  on_relay $N && say "$N on the relay (manifest present)" || { say "$N upload FAILED"; return 1; }
}

summary() {   # 12-26 14:5x: the snapshot keeps only a log's last 400 lines, which the upload progress bars filled
  local m
  for m in inv pack; do
    tr '\r' '\n' < $R/outputs/fullft/X8KIT_$m.log | grep -a -v -e '%|' -e '█' -e $'\e\\[A' | grep -a -v '^[[:space:]]*$' \
      > $R/outputs/fullft/X8KIT_SUMMARY_$m.txt
    say "X8KIT_SUMMARY_$m.txt: $(wc -l < $R/outputs/fullft/X8KIT_SUMMARY_$m.txt) lines"
  done
}

case "$MODE" in
  inv) inv ;;
  pack) pack ;;
  summary) summary ;;
  kit2) kit2 ;;
  *) say "unknown mode $MODE"; exit 2 ;;
esac
rc=$?
say "mode $MODE finished, exit code $rc"
exit $rc
