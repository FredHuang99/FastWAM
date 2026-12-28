"""v7 figure request (12-28, Opus; project_docs/claude/MemWAM_Fig1_OpusRequest_v7_20261226.md, user 12-28 13:42
"v7我同意你去执行"): pick the official demos to replay for the screenshots, and item 8's count. CPU, read-only.

Official demos: events_stats.demo_files (resources/RMBench/data/demo_clean, then outputs/memory_v2/press/demo_clean,
where press/fetch.py puts the pinned TianxingChen/RMBench demo_clean.zip). Per demo: decision_count.count on
fullft.events.detect (rule A) -- the same per-demo numbers DECISION_COUNT.json sums.
Train / val split (training used 45 demos per task, 5 held out):
  put_back_block, swap_blocks   the dense run's manifest (resources/prepared_dense_h100_v1/manifest.json, split field)
  every other task              outputs/memory_v2/press/dense_<task>_v1/RECORDS.json when present (split field),
                                else the rule that built those caches (press/build_dense.py l.298:
                                random.Random(17).sample(range(50), 5) = val) -- the source is printed per task.
Item 8: stage (S) decisions over 50 demos and over the 45 training demos, per task, and per member of rearr_joint3
(put_back + swap + rearrange; the figure's "50 alone, 247 joint").
Picks (replayed by v7_shots.sh; the frames are chosen afterwards from what the replay shows):
  observe_and_pickup  the first 6 TRAINING demos (two with different reference categories are kept later)
  rearrange_blocks    the first 2 training demos with S and VI at the task's median
  put_back_block      the first 2 training demos with S and VL at the median
  swap_blocks         the first 2 training demos with S == 3
  press_button        the first 2 training demos
  battery_try         the first 2 training demos with E >= 1 (a failed try before the success)
  swap_T              the first training demo with VL >= 1
  find-same counterfactual groups: the first 2 seeds of outputs/fullft/gen_cf1555/GROUPS.json's training list whose
                      five target episodes are all on disk (B1's data; one table layout x 5 targets)
  -> outputs/fullft/V7_PICK.json
"""
from __future__ import annotations

import json
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
R = Path("/workspace/FastWAM-memory2")
F = R / "outputs/fullft"
MAN = Path("/workspace/FastWAM/resources/prepared_dense_h100_v1/manifest.json")
TASKS = ("observe_and_pickup", "rearrange_blocks", "put_back_block", "swap_blocks", "press_button", "battery_try", "swap_T")


def episode_index(eid):
    return int(str(eid).rsplit("_", 1)[-1])


def val_set(task, n):
    if task in ("put_back_block", "swap_blocks") and MAN.exists():
        m = json.loads(MAN.read_text())
        rows = m.get("episodes") or m.get("records") or (m if isinstance(m, list) else [])
        v = sorted(episode_index(r["episode_id"]) for r in rows if r.get("task") == task and r.get("split") == "val")
        if v:
            return set(v), f"manifest {MAN}"
    rec = R / f"outputs/memory_v2/press/dense_{task}_v1/RECORDS.json"
    if rec.exists():
        x = json.loads(rec.read_text())
        rows = x.get("records") if isinstance(x, dict) else x
        v = sorted(episode_index(r["episode_id"]) for r in rows or [] if r.get("split") == "val")
        if v:
            return set(v), f"records {rec}"
    return set(random.Random(17).sample(range(n), 5)), "rule random.Random(17).sample(range(50), 5) (press/build_dense.py)"


def main():
    import decision_count as dc
    import events_stats as es
    from fastwam.fullft.events import EventRule, detect
    out = {"run": "v7 pick + item 8 (described)", "tasks": {}, "picks": [], "item8": {}}
    per = {}
    for task in TASKS:
        files = es.demo_files(task)
        if not files:
            print(f"{task}: NO official demos found", flush=True)
            out["tasks"][task] = {"demos": 0}
            continue
        seeds_file = files[0].parent.parent / "seed.txt"
        seeds = [int(x) for x in seeds_file.read_text().split()] if seeds_file.exists() else []
        val, src = val_set(task, len(files))
        rows = []
        for f in files:
            k = episode_index(f.stem)
            g, pos = es.read_demo(f)
            d, raw = dc.count(task, detect(g, pos, EventRule()))
            rows.append({"episode": k, "seed": seeds[k] if k < len(seeds) else None, "split": "val" if k in val else "train",
                         "frames": int(len(g)), "d": d, "raw": raw, "file": str(f)})
        per[task] = rows
        med = {t: statistics.median(r["d"].get(t, 0) for r in rows) for t in dc.TYPES}
        out["tasks"][task] = {"demos": len(rows), "root": str(files[0].parent), "seed_file": str(seeds_file),
                              "val": sorted(val), "split_source": src,
                              "median": {t: v for t, v in med.items() if v}}
        print(f"{task}: {len(rows)} demos from {files[0].parent}; val {sorted(val)} ({src}); median "
              f"{ {t: v for t, v in med.items() if v} }", flush=True)
    # item 8
    for task in ("put_back_block", "swap_blocks", "rearrange_blocks"):
        rows = per.get(task) or []
        out["item8"][task] = {"S_all": sum(r["d"].get("S", 0) for r in rows), "demos_all": len(rows),
                              "S_train45": sum(r["d"].get("S", 0) for r in rows if r["split"] == "train"),
                              "demos_train": sum(1 for r in rows if r["split"] == "train")}
    combo = ("put_back_block", "swap_blocks", "rearrange_blocks")
    for m in combo:
        for key in ("S_all", "S_train45"):
            out["item8"][m][f"partners_{key}"] = sum(out["item8"][p][key] for p in combo if p != m)
    out["item8"]["rearr_joint3_total"] = {k: sum(out["item8"][t][k] for t in combo) for k in ("S_all", "S_train45")}
    print("item 8:", json.dumps(out["item8"]), flush=True)

    def take(task, n, ok=lambda r: True):
        got = [r for r in per.get(task) or [] if r["split"] == "train" and ok(r)][:n]
        for r in got:
            out["picks"].append({"task": task, "episode": r["episode"], "seed": r["seed"], "d": r["d"], "raw": r["raw"],
                                 "frames": r["frames"], "official": r["file"]})
        if len(got) < n:
            print(f"pick {task}: only {len(got)} of {n}", flush=True)
    md = {t: out["tasks"].get(t, {}).get("median", {}) for t in TASKS}
    take("observe_and_pickup", 6)
    take("rearrange_blocks", 2, lambda r: all(r["d"].get(t, 0) == v for t, v in md["rearrange_blocks"].items()))
    take("put_back_block", 2, lambda r: all(r["d"].get(t, 0) == v for t, v in md["put_back_block"].items()))
    take("swap_blocks", 2, lambda r: r["d"].get("S", 0) == 3)
    take("press_button", 2)
    take("battery_try", 2, lambda r: r["d"].get("E", 0) >= 1)
    take("swap_T", 1, lambda r: r["d"].get("VL", 0) >= 1)
    # B1's counterfactual groups
    gj = F / "gen_cf1555/GROUPS.json"
    groups = []
    if gj.exists():
        g = json.loads(gj.read_text())
        listed = g.get("train") if isinstance(g, dict) else g
        if isinstance(listed, str):                       # fs_cf1555_build: "train" = space-separated seeds
            listed = listed.split()
        for item in listed or []:
            groups.append(int(item["seed"] if isinstance(item, dict) else item))
    out["cf_groups_listed"] = len(groups)
    cf = []
    base = F / "gen_cf1555"
    for seed in groups:
        eps = {}
        for k in range(5):
            for sf in list(base.glob(f"*/t{k}/demo_clean/observe_and_pickup/aloha_agilex/seed.txt")) + \
                    list((F / "gen_cf800/cf").glob(f"t{k}/demo_clean/observe_and_pickup/aloha_agilex/seed.txt")) + \
                    list((F / "gen_cf/cf").glob(f"t{k}/demo_clean/observe_and_pickup/aloha_agilex/seed.txt")):
                s = [int(x) for x in sf.read_text().split()]
                if seed in s and (sf.parent / "data" / f"episode_{s.index(seed):07d}.hdf5").exists():
                    eps[k] = str(sf.parent / "data" / f"episode_{s.index(seed):07d}.hdf5")
                    break
        if len(eps) == 5:
            cf.append({"seed": seed, "episodes": eps})
        if len(cf) == 2:
            break
    out["cf_picks"] = cf
    print(f"cf groups listed {len(groups)}; picked {[c['seed'] for c in cf]}", flush=True)
    print("picks:", [(p["task"], p["episode"], p["seed"], p["d"]) for p in out["picks"]], flush=True)
    (F / "V7_PICK.json").write_text(json.dumps(out, indent=1) + "\n")
    print("written outputs/fullft/V7_PICK.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
