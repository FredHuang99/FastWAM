#!/usr/bin/env bash
# 12-28 (Opus): read-only survey for the writing chat's figure / pause-cell request v7
# (project_docs/claude/MemWAM_Fig1_OpusRequest_v7_20261226.md; user 12-28 13:42 "v7我同意你去执行").
# Prints only; writes nothing. Parts (each one task, its log reaches the snapshot):
#   rmb    RMBench source: the head camera (camera.py, _camera_config.yml, demo_clean.yml), _take_picture,
#          observe_and_pickup's wall / shelf / target draw, the expert's play_once of the tasks in the request
#   data   where the official demos are (demo_clean), seeds, one hdf5's layout, scene_info, the 45 / 5 split in the
#          prepared manifest, the generated find-same data (targets.jsonl) and the events files decision_count reads
#   runs   E22a swap pause-1024 cells per scene (clock vs ledger, success / failure class), the object-logged
#          observe_and_pickup runs (OBJECTS_META.json) and find-same labels with a low success rate
set -u
R=/workspace/FastWAM-memory2
RES=/workspace/FastWAM
RMB=$RES/resources/RMBench
CL=$R/outputs/memory_v2/closed_loop
PY=/opt/mwam/bin/python
say() { echo "[v7-survey] $(date '+%F %T') $*"; }
hpy() { for p in /opt/rmbench-fused-env/bin/python /opt/rmbench-env/bin/python /opt/rmbench-a100-env/bin/python $PY; do
          [ -x $p ] && $p -c "import h5py" 2>/dev/null && { echo $p; return 0; }; done; echo none; }
cd $R

case "${1:-}" in
  rmb)
    say "RMBench at $RMB: $(git -C $RMB log -1 --format='%h %ci %s' 2>/dev/null | cut -c1-80)"
    echo "== envs/camera/camera.py (head camera)"
    grep -n -i 'head_camera\|fovy\|add_camera\|def load_camera\|def __init__\|static_camera\|mount\|set_local_pose\|set_pose\|width\|height' \
      $RMB/envs/camera/camera.py 2>/dev/null | head -n 45 | cut -c1-170
    echo "== task_config/_camera_config.yml"; head -n 40 $RMB/task_config/_camera_config.yml 2>/dev/null
    echo "== task_config/demo_clean.yml (camera / save lines)"
    grep -n -i 'camera\|save_freq\|render_freq\|collect\|episode_num\|head\|wrist\|use_seed\|data_type' $RMB/task_config/demo_clean.yml 2>/dev/null | head -n 30
    echo "== envs/_base_task.py _take_picture / get_obs (first lines)"
    sed -n '/def _take_picture/,/FRAME_IDX += 1/p' $RMB/envs/_base_task.py 2>/dev/null | head -n 25 | cut -c1-170
    grep -n 'def get_obs\|def _update_render\|def load_camera\|self.cameras\b\|self.cameras =' $RMB/envs/_base_task.py | head -n 12
    echo "== envs/observe_and_pickup.py (wall / shelf / target / get_obs_cnt / fail_flag / play_once)"
    grep -n -i 'wall\|shelf\|target_object_idx\|get_obs_cnt\|fail_flag\|def play_once\|def load_actors\|randint\|def check_success\|delay\|step' \
      $RMB/envs/observe_and_pickup.py 2>/dev/null | head -n 50 | cut -c1-170
    for t in rearrange_blocks put_back_block swap_blocks press_button battery_try swap_T; do
      echo "== envs/$t.py play_once (calls)"
      sed -n '/def play_once/,/def check_success/p' $RMB/envs/$t.py 2>/dev/null | grep -n -E 'move\(|press|delay|grasp|place|for |if |while ' | head -n 25 | cut -c1-150
    done
    say "rmb done" ;;
  data)
    say "official demos (demo_clean) on this machine:"
    for d in $RMB/data/demo_clean $RMB/data; do [ -d $d ] && echo "  $d: $(ls $d | head -n 12 | tr '\n' ' ')"; done
    find $RMB/data -maxdepth 5 -name seed.txt 2>/dev/null | head -n 15 | while read f; do
      echo "  $f: $(tr '\n' ' ' < $f | cut -c1-120)"; done
    for t in observe_and_pickup rearrange_blocks put_back_block swap_blocks press_button battery_try swap_T; do
      dd=$(find $RMB/data -maxdepth 5 -type d -path "*$t*" -name data 2>/dev/null | head -n 1)
      echo "  $t: data dir ${dd:-none}, hdf5 $(ls $dd/*.hdf5 2>/dev/null | wc -l), scene_info $(ls $(dirname ${dd:-/nonexistent})/scene_info.json 2>/dev/null | wc -l)"
    done
    H=$(hpy); say "h5py python: $H"
    f=$(find $RMB/data -maxdepth 6 -path '*observe_and_pickup*' -name 'episode*.hdf5' 2>/dev/null | sort -V | head -n 1)
    if [ -n "$f" ] && [ "$H" != none ]; then
      echo "== layout of $f"
      $H - "$f" <<'PY'
import h5py, sys
with h5py.File(sys.argv[1], "r") as h:
    def show(name, obj):
        if isinstance(obj, h5py.Dataset):
            print(f"  {name}: {obj.shape} {obj.dtype}")
    h.visititems(show)
PY
      si=$(dirname $(dirname $f))/scene_info.json
      echo "== $si (first 1200 chars)"; head -c 1200 $si 2>/dev/null; echo
    fi
    echo "== prepared manifests: val episodes per task"
    for p in $RES/resources/prepared_dense_h100_v1 $R/outputs/fullft/prepared*; do
      [ -d $p ] || continue
      echo "  $p: $(ls $p | head -n 8 | tr '\n' ' ')"
      $PY - "$p" <<'PY'
import json, sys
from collections import defaultdict
from pathlib import Path
p = Path(sys.argv[1]); found = False
for f in sorted(list(p.glob("*.json")) + list(p.glob("*.jsonl")))[:6]:
    try:
        txt = f.read_text()
        rows = [json.loads(l) for l in txt.splitlines() if l.strip()] if f.suffix == ".jsonl" else json.loads(txt)
        if isinstance(rows, dict):
            rows = rows.get("records") or rows.get("episodes") or []
    except Exception:
        continue
    rows = [r for r in rows if isinstance(r, dict) and "split" in r]
    if not rows:
        continue
    found = True
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r.get("task")][r["split"]].append(r.get("episode_id"))
    print(f"   {f.name}: {len(rows)} records")
    for t, s in sorted(by.items()):
        print(f"    {t}: " + ", ".join(f"{k} {len(v)}" for k, v in s.items()) + f"; val {sorted(s.get('val', []))[:8]}")
if not found:
    print("   (no record with a 'split' field in the first json / jsonl files)")
PY
    done
    echo "== generated find-same data (targets.jsonl)"
    find $R/outputs $RES/outputs -maxdepth 7 -name targets.jsonl 2>/dev/null | head -n 12 | while read f; do
      echo "  $f: $(wc -l < $f) lines; first: $(head -n 1 $f | cut -c1-160)"; done
    echo "== events files (decision_count / events_stats)"
    ls -d $R/outputs/fullft/events* $R/outputs/memory_v2/events* 2>/dev/null | head -n 8
    ls $R/outputs/fullft/DECISION_COUNT.json 2>/dev/null
    say "data done" ;;
  runs)
    echo "== E22a swap pause 1024, scenes 1-50 (clock ar2_clock_e30 vs ledger ar2_prop_e30; vis = pause shown)"
    PYTHONPATH=src $PY - <<'PY'
import importlib.util, json
from pathlib import Path
def mod(name, f):
    s = importlib.util.spec_from_file_location(name, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
e1 = mod("e1v", "scripts/fullft/e1_verdict.py"); e5 = mod("e5v", "scripts/fullft/e5_verdict.py")
O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
seeds = e1.seeds_of("swap_blocks", 50)
cells = {}
for lab in ("ar2_clock_e30_p1024_vis", "ar2_prop_e30_p1024_vis", "ar2_clock_e30_p256_vis", "ar2_prop_e30_p256_vis"):
    cells[lab] = e5.finished(O / "e22", lab, "swap_blocks", seeds)
    ep = cells[lab]
    print(f"  {lab}: finished {len(ep)}, success {sum(ok for ok, _ in ep.values())}")
a, b = cells["ar2_clock_e30_p1024_vis"], cells["ar2_prop_e30_p1024_vis"]
pick = [s for s in seeds if s in a and s in b and not a[s][0] and b[s][0]]
print(f"  scenes where clock 1024 vis failed and ledger 1024 vis succeeded: {len(pick)}")
for i, s in enumerate(seeds, 1):
    if s in pick:
        d = O / "e22" / "ar2_clock_e30_p1024_vis" / "on" / "swap_blocks" / f"seed_{s}"
        st = (d / "stress.jsonl").read_text().splitlines()[:2] if (d / "stress.jsonl").exists() else []
        r = json.loads((d / "result.json").read_text())
        print(f"   scene {i} seed {s}: clock class {a[s][1]}; clock termination {r.get('termination')} targets {r.get('executed_targets')}; "
              f"files {sorted(p.name for p in d.iterdir())[:8]}; stress {[x[:120] for x in st]}")
PY
    echo "== object-logged observe_and_pickup runs (OBJECTS_META.json)"
    find $CL -maxdepth 6 -path '*observe_and_pickup*' -name OBJECTS_META.json 2>/dev/null | awk -F/ '{print $(NF-6)"/"$(NF-5)}' | sort | uniq -c | head -n 20
    echo "== find-same labels by success rate (closed_loop/*/<label>/on/observe_and_pickup, >= 20 finished, rate <= 0.30)"
    $PY - <<'PY'
import json
from pathlib import Path
O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
rows = []
for d in O.glob("*/*/on/observe_and_pickup"):
    rs = list(d.glob("seed_*/result.json"))
    if len(rs) < 20:
        continue
    k = sum(bool(json.loads(r.read_text()).get("success")) for r in rs)
    if k / len(rs) <= 0.30:
        rows.append((d.parts[-4], d.parts[-3], len(rs), k))
for f, l, n, k in sorted(rows)[:40]:
    print(f"   {f}/{l}: {k}/{n}")
PY
    say "runs done" ;;
  *) echo "usage: v7_survey.sh rmb|data|runs"; exit 2 ;;
esac
exit 0
