#!/usr/bin/env bash
# H-10 MEMOBench stage 1 (12-16, Opus; paper skeleton v1.3 H-10, user 12-15 approved, 20:28 "全量 30 个任务"; TaskPlan 9-10).
# H100 container mwam-h100n, CPU + network only (no GPU is touched). Resumable (markers $MB/.done_<step>).
# Registered reading of H-10 (verbatim; scripts/memobench/mb_gate.py says how each item is read):
#   "三条都过才往下走：(1) 给出帧数、每轮步数、每臂卡时的实数；(2) 示范回放成功率 ≥ 95%；(3) 2 轮的模型物体类 ≥ 50%，时间类 > 0"
# Steps:
#   1 code   MEMOBench (github Collab-Gen/MEMOBench, pinned commit) -> $MB/MEMOBench
#   2 env    uv (in $MB/tools) syncs the vendored LIBERO's own lock (python 3.10, robosuite 1.4.0, mujoco 3.4.0) into
#            $MB/env; the vendored LIBERO is put on that env's path (.pth); LIBERO's config in $MB/libero_cfg
#   3 assets LIBERO's own assets (github Lifelong-Robot-Learning/LIBERO, its libero/libero/assets; the vendored copy has
#            none) + MEMOBench's assets.zip on top (its README: "copy the extracted object/scene assets into the LIBERO
#            assets directory")
#   4 data   MEMOBench.zip (HF dataset SunSeaLucky/MEMOBench, public) -> $MB/data/MEMOBench/{object,procedural,spatial,temporal}
#   5 smoke  one environment per category (no camera); one rendered reset at 256 x 256 (EGL) -> MB_SMOKE.json
#   6 inventory (gate item 1 facts) -> outputs/fullft/MB_INVENTORY.json
#   7 replay  2 demos per task first (MB_REPLAY_SUBSET.json), then all demos (gate item 2) -> MB_REPLAY.json
#   8 gate    mb_gate.py (items 1 / 2 now; 3 waits for the 2-epoch model)
#   then: waits (up to 48 h) for scripts/memobench/mb_stage2.sh + scripts/memobench/GO_stage2 to arrive by auto-pull and
#   runs it (conversion and encoding, written after this stage's layout is seen).
#   docker exec -d mwam-h100n bash /workspace/FastWAM-memory2/scripts/memobench/mb_stage1.sh
# Log: outputs/fullft/MB_STAGE1_<time>.txt
set -u
R=${R:-/workspace/FastWAM-memory2}
OUT=${OUT:-$R/outputs/fullft}
MB=${MB:-/workspace/memobench}
COMMIT=8d26033c82627e8039bd4f73a0eb1a202630e85b
mkdir -p $OUT $MB
LOG=$OUT/MB_STAGE1_$(date +%Y%m%d_%H%M).txt
exec > >(tee -a "$LOG") 2>&1
say() { echo "[mb1] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
done_() { touch $MB/.done_$1; say "step $1 done"; }
trap 'rc=$?; say "finished, exit code $rc; log $LOG"' EXIT
say "start on $(hostname); repo $(git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-60); MB=$MB; $(nproc) cores; $(df -h $MB | tail -n 1 | awk '{print $4}') free"
export LIBERO_CONFIG_PATH=$MB/libero_cfg MUJOCO_GL=egl PYOPENGL_PLATFORM=egl
EP=$MB/env/bin/python
V=$MB/MEMOBench/src/third_party/LIBERO
A=$V/libero/libero/assets

# 1 code
if [ ! -f $MB/.done_code ]; then
  [ -d $MB/MEMOBench/.git ] || git clone -q https://github.com/Collab-Gen/MEMOBench.git $MB/MEMOBench || fail "clone MEMOBench"
  git -C $MB/MEMOBench fetch -q origin $COMMIT 2>/dev/null; git -C $MB/MEMOBench checkout -q $COMMIT || fail "checkout $COMMIT"
  done_ code
fi
say "MEMOBench at $(git -C $MB/MEMOBench log --oneline -1 | cut -c1-60)"

# 2 env
if [ ! -f $MB/.done_env ]; then
  P3=/opt/mwam/bin/python; [ -x $P3 ] || P3=$(command -v python3)
  [ -x $MB/tools/bin/uv ] || { $P3 -m venv $MB/tools && $MB/tools/bin/python -m pip install -q uv huggingface_hub hf_transfer; } || fail "tools venv"
  (cd $V && UV_PROJECT_ENVIRONMENT=$MB/env $MB/tools/bin/uv sync --frozen --no-install-project --python 3.10 2>&1 | tail -n 3) || fail "uv sync"
  [ -x $EP ] || fail "no $EP"
  echo $V > $($EP -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")/memobench_libero.pth
  mkdir -p $LIBERO_CONFIG_PATH
  B=$V/libero/libero
  printf "benchmark_root: $B\nbddl_files: $B/bddl_files\ninit_states: $B/init_files\ndatasets: $B/../datasets\nassets: $B/assets\n" > $LIBERO_CONFIG_PATH/config.yaml
  done_ env
fi
$EP -c "import sys, mujoco, robosuite, numpy, h5py, libero; print('[mb1] env: python', sys.version.split()[0], 'mujoco', mujoco.__version__, 'robosuite', robosuite.__version__, 'numpy', numpy.__version__)" 2>&1 | grep "^\[mb1\]" || fail "env import"

# 3 assets
if [ ! -f $MB/.done_assets ]; then
  [ -d $MB/LIBERO/.git ] || git clone -q --depth 1 https://github.com/Lifelong-Robot-Learning/LIBERO.git $MB/LIBERO || fail "clone LIBERO"
  say "LIBERO (assets) at $(git -C $MB/LIBERO log --oneline -1 | cut -c1-60)"
  mkdir -p $A && cp -rn $MB/LIBERO/libero/libero/assets/. $A/ || fail "copy LIBERO assets"
  HF_HUB_DISABLE_XET=1 $MB/tools/bin/python -c "
from huggingface_hub import hf_hub_download
print('[mb1] assets.zip ->', hf_hub_download('SunSeaLucky/MEMOBench', 'assets.zip', repo_type='dataset', local_dir='$MB/hf'))" || fail "download assets.zip"
  rm -rf $MB/assets_x && mkdir -p $MB/assets_x
  $MB/tools/bin/python -c "import zipfile; z = zipfile.ZipFile('$MB/hf/assets.zip'); n = z.namelist(); print('[mb1] assets.zip:', len(n), 'entries; first', n[:12]); z.extractall('$MB/assets_x')"
  # the folder that holds the asset groups (one level below "assets/" when the zip has that top folder)
  S=$MB/assets_x; [ -d $S/assets ] && S=$S/assets
  [ $(ls $S | wc -l) = 1 ] && [ -d $S/$(ls $S) ] && [ ! -d $S/stable_scanned_objects ] && [ ! -d $S/scenes ] && S=$S/$(ls $S)
  say "assets.zip groups (from $S): $(ls $S | tr '\n' ' ')"
  cp -r $S/. $A/ || fail "overlay MEMOBench assets"
  done_ assets
fi
# 3b (12-16 21:5x, C2): assets.zip keeps its authors' absolute path (inspire/hdd/project/.../LIBERO-plus-0/assets/...),
# so step 3 copied the "hdd" tree into the LIBERO assets instead of the asset groups. The asset root is the shortest
# folder named "assets" inside the extracted zip; its groups go on top of LIBERO's; the misplaced "hdd" copy is moved
# out to $MB/misplaced_hdd_<time> (not deleted).
if [ ! -f $MB/.done_assets2 ]; then
  [ -d $A/hdd ] && { mv $A/hdd $MB/misplaced_hdd_$(date +%s) && say "moved the misplaced hdd copy out of the LIBERO assets"; }
  if [ -z "$(find $MB/assets_x -maxdepth 12 -type d -name assets 2>/dev/null | head -n 1)" ]; then
    rm -rf $MB/assets_x && mkdir -p $MB/assets_x
    $MB/tools/bin/python -c "import zipfile; zipfile.ZipFile('$MB/hf/assets.zip').extractall('$MB/assets_x')" || fail "extract assets.zip"
  fi
  S=$(find $MB/assets_x -maxdepth 12 -type d -name assets | awk '{print length($0), $0}' | sort -n | head -n 1 | cut -d' ' -f2-)
  [ -n "$S" ] || fail "no assets folder inside assets.zip"
  say "assets.zip asset root $S: $(ls $S | tr '\n' ' ')"
  cp -r $S/. $A/ || fail "overlay MEMOBench assets"
  done_ assets2
fi
say "LIBERO assets: $(ls $A | tr '\n' ' ') ($(du -sh $A | cut -f1))"

# 4 data
if [ ! -f $MB/.done_data ]; then
  # 12-16 21:5x (C2): the first try failed in the Xet transfer ("CAS Client Error ... error sending request" to the
  # HF CDN, 13:57) -> plain HTTP download (HF_HUB_DISABLE_XET=1, resumes a partial file), up to 5 tries, 2 min apart
  # 12-16 23:xx: plain HTTP refuses this file ("too large to be downloaded using the regular download method", 22:40)
  # -> back to Xet (hf_xet installed into the tools venv if missing), still 5 tries, 2 min apart
  $MB/tools/bin/python -c "import hf_xet" 2> /dev/null || $MB/tools/bin/python -m pip install -q hf_xet || fail "pip hf_xet"
  for k in 1 2 3 4 5; do
    $MB/tools/bin/python -c "
from huggingface_hub import hf_hub_download
print('[mb1] MEMOBench.zip ->', hf_hub_download('SunSeaLucky/MEMOBench', 'MEMOBench.zip', repo_type='dataset', local_dir='$MB/hf'))" 2>&1 | grep -v "FutureWarning\|warnings.warn" | tail -n 3
    [ -s $MB/hf/MEMOBench.zip ] && break
    say "download try $k failed"; [ $k = 5 ] && fail "download MEMOBench.zip"; sleep 120
  done
  say "MEMOBench.zip $(du -sh $MB/hf/MEMOBench.zip | cut -f1); extracting"
  mkdir -p $MB/data && (cd $MB/data && $MB/tools/bin/python -c "import zipfile; z = zipfile.ZipFile('$MB/hf/MEMOBench.zip'); n = z.namelist(); print('[mb1] MEMOBench.zip:', len(n), 'entries; first', n[:8]); z.extractall('.')") || fail "extract"
  done_ data
fi
D=$MB/data/MEMOBench; [ -d $D ] || D=$(dirname $(find $MB/data -name "*.hdf5" | head -n 1))/..
D=$(cd $D && pwd)
say "data root $D: $(find $D -name '*.hdf5' | wc -l) hdf5 files, $(du -sh $D | cut -f1)"

# 5 smoke
cd $R
$EP - "$MB/MEMOBench/src/bddl" "$OUT/MB_SMOKE.json" <<'EOF' 2>&1 | grep -v "WARNING\|Gym\|gymnasium\|upgrade\|migration"
import json, sys, time, traceback
from pathlib import Path
bddl, out = Path(sys.argv[1]), sys.argv[2]
res = {}
from libero.libero.envs.env_wrapper import ControlEnv
for cat in sorted(p.name for p in bddl.iterdir() if p.is_dir()):
    task = sorted(p for p in (bddl / cat).iterdir() if p.is_dir())[0]
    t0 = time.time()
    try:
        e = ControlEnv(bddl_file_name=str(task / "task_config.bddl"), use_camera_obs=False, has_offscreen_renderer=False)
        e.reset(); e.close()
        res[cat] = {"task": task.name, "ok": True, "seconds": round(time.time() - t0, 1)}
    except Exception as ex:
        res[cat] = {"task": task.name, "ok": False, "error": traceback.format_exc()[-600:]}
try:
    from libero.libero.envs import OffScreenRenderEnv
    task = sorted(p for p in (bddl / "temporal").iterdir() if p.is_dir())[0]
    e = OffScreenRenderEnv(bddl_file_name=str(task / "task_config.bddl"), camera_heights=256, camera_widths=256)
    e.seed(7); o = e.reset()
    res["render"] = {"ok": True, "agentview": list(o["agentview_image"].shape), "wrist": list(o["robot0_eye_in_hand_image"].shape),
                     "mean": float(o["agentview_image"].mean())}
    e.close()
except Exception:
    res["render"] = {"ok": False, "error": traceback.format_exc()[-600:]}
json.dump(res, open(out, "w"), indent=1)
print("[mb1] smoke:", json.dumps({k: v.get("ok") for k, v in res.items()}))
EOF

# 6 inventory
[ -f $MB/.done_inventory ] || { $EP scripts/memobench/mb_inventory.py --data $D --bddl $MB/MEMOBench/src/bddl --out $OUT/MB_INVENTORY.json 2>&1 | tail -n 3 && [ -s $OUT/MB_INVENTORY.json ] && done_ inventory; } || fail "inventory"

# 7 replay (subset, then all)
W=$(( $(nproc) / 2 )); [ $W -gt 48 ] && W=48
[ -f $MB/.done_replay_subset ] || { $EP scripts/memobench/mb_replay.py --data $D --bddl $MB/MEMOBench/src/bddl --workers $W --limit 2 --inventory $OUT/MB_INVENTORY.json --out $OUT/MB_REPLAY_SUBSET.json 2>&1 | grep "^\[replay\]\|^MB REPLAY" | tail -n 3; done_ replay_subset; }
[ -f $MB/.done_replay ] || { $EP scripts/memobench/mb_replay.py --data $D --bddl $MB/MEMOBench/src/bddl --workers $W --inventory $OUT/MB_INVENTORY.json --out $OUT/MB_REPLAY.json 2>&1 | grep "^\[replay\]\|^MB REPLAY" | tail -n 6 && [ -s $OUT/MB_REPLAY.json ] && done_ replay; } || say "replay did not finish (see above)"

# 8 gate (items 1, 2)
$MB/tools/bin/python scripts/memobench/mb_gate.py --dir $OUT 2>&1 | tail -n 1

# then: stage 2 when it arrives
say "waiting for scripts/memobench/mb_stage2.sh + GO_stage2 (auto-pull; up to 48 h)"
for i in $(seq 1 576); do
  if [ -f $R/scripts/memobench/mb_stage2.sh ] && [ -f $R/scripts/memobench/GO_stage2 ]; then
    say "stage 2 found: running it"; MB=$MB D=$D bash $R/scripts/memobench/mb_stage2.sh; exit $?
  fi
  sleep 300
done
say "no stage 2 within 48 h"
