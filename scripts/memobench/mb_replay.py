#!/usr/bin/env python3
"""MEMOBench demo replay check (12-16, Opus; paper skeleton H-10 stage 1, feasibility gate item (2)). Runs in the
MEMOBench environment (its vendored LIBERO, robosuite 1.4.0, the uv lock of src/third_party/LIBERO); CPU only, no camera.

Registered reading of H-10 (paper skeleton v1.3, verbatim; written before any MEMOBench file was opened):
  "三条都过才往下走：(1) 给出帧数、每轮步数、每臂卡时的实数；(2) 示范回放成功率 ≥ 95%；(3) 2 轮的模型物体类 ≥ 50%，时间类 > 0"
Item (2) is read here: over ALL demos of the 30 tasks (or every demo of the --limit subset, marked as a subset), the
share whose recorded actions, replayed open loop from the demo's own first state in the benchmark's own environment,
make the task's success check true at some step. PASS = share >= 0.95. Also written (described): per task / category
rates, the first success step against the demo length, and the playback drift |sim state - recorded state| (max over
the episode, sampled every 25 steps).
Procedure per demo (LIBERO's own regeneration, scripts/create_dataset.py): env = libero ControlEnv(bddl of the task,
no camera, horizon 100000); env.reset(); reset_from_xml_string(postprocess_model_xml(demo attr model_file)) when the
demo carries one; sim.reset(); sim.set_state_from_flattened(states[0]); sim.forward(); then env.step(a) for every
recorded action; success = any step's done (the bddl success check, stateful predicates such as WasOpen included).
The task's bddl: the repo's <category>/<task>/task_config.bddl (MB_INVENTORY.json's task_dir); the demo file's own
bddl_file_content, when present, is compared with it (equal / differs, recorded; the repo's is used).
Writes outputs/fullft/MB_REPLAY.json.
  <env python> scripts/memobench/mb_replay.py --data DIR --bddl <repo>/src/bddl --workers 32 [--limit 5]
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import re
import time
from pathlib import Path

OUT = Path("/workspace/FastWAM-memory2/outputs/fullft")
_ENV = {}


def _env(bddl_file: str):
    from libero.libero.envs.env_wrapper import ControlEnv
    if bddl_file not in _ENV:
        for e in _ENV.values():
            try:
                e.close()
            except Exception:
                pass
        _ENV.clear()
        _ENV[bddl_file] = ControlEnv(bddl_file_name=bddl_file, use_camera_obs=False, has_offscreen_renderer=False,
                                     horizon=100000, ignore_done=True)
    return _ENV[bddl_file]


def replay(item):
    import h5py
    import numpy as np
    path, demo, bddl_file = item
    t0 = time.time()
    row = {"file": path, "demo": demo}
    try:
        with h5py.File(path, "r") as f:
            g = (f["data"] if "data" in f else f)[demo]
            actions = g["actions"][()]
            states = g["states"][()] if "states" in g else None
            xml = g.attrs.get("model_file", None)
        env = _env(bddl_file)
        env.reset()
        if xml is not None:
            from libero.libero.utils import utils as lu
            xml = xml.decode() if isinstance(xml, bytes) else str(xml)
            env.env.reset_from_xml_string(lu.postprocess_model_xml(xml, {}))
            env.env.sim.reset()
        if states is not None:
            env.env.sim.set_state_from_flattened(states[0])
            env.env.sim.forward()
        first, drift = None, 0.0
        for j, a in enumerate(actions):
            _, _, done, _ = env.step(a)
            if done and first is None:
                first = j + 1
            if states is not None and j + 1 < len(states) and (j % 25 == 0 or j + 1 == len(states) - 1):
                drift = max(drift, float(np.linalg.norm(states[j + 1] - env.env.sim.get_state().flatten())))
        row.update(n=int(len(actions)), success=first is not None, first_success=first, drift=round(drift, 4),
                   has_states=states is not None, has_xml=xml is not None)
    except Exception as e:  # recorded, not raised: one broken demo must not hide the others
        row.update(error=f"{type(e).__name__}: {e}"[:300], success=False)
    row["seconds"] = round(time.time() - t0, 1)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--bddl", required=True)
    ap.add_argument("--inventory", default=str(OUT / "MB_INVENTORY.json"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument("--limit", type=int, default=0, help="first N demos per task (0 = all)")
    ap.add_argument("--out", default=str(OUT / "MB_REPLAY.json"))
    args = ap.parse_args()
    import h5py
    data, bddl = Path(args.data), Path(args.bddl)
    inv = json.loads(Path(args.inventory).read_text())
    items, bddl_check = [], {}
    for t in inv["tasks"]:
        if not t["task_dir"]:
            continue
        p = data / t["file"]
        bf = str(bddl / t["task_dir"] / "task_config.bddl")
        with h5py.File(p, "r") as f:
            g = f["data"] if "data" in f else f
            content = g.attrs.get("bddl_file_content", None)
            if content is not None:
                content = content.decode() if isinstance(content, bytes) else str(content)
                bddl_check[t["file"]] = "equal" if content.strip() == Path(bf).read_text().strip() else "differs"
            demos = sorted([k for k in g.keys() if k.startswith("demo")], key=lambda s: int(re.sub(r"\D", "", s) or 0))
        if args.limit:
            demos = demos[:args.limit]
        items += [(str(p), d, bf) for d in demos]
    print(f"[replay] {len(items)} demos, {args.workers} workers", flush=True)
    t0 = time.time()
    rows = []
    with mp.get_context("fork").Pool(args.workers, maxtasksperchild=50) as pool:
        for k, r in enumerate(pool.imap_unordered(replay, items, chunksize=4)):
            rows.append(r)
            if (k + 1) % 100 == 0 or k + 1 == len(items):
                ok = sum(x["success"] for x in rows)
                print(f"[replay] {k + 1}/{len(items)}: {ok} succeeded, {sum('error' in x for x in rows)} errors, "
                      f"{time.time() - t0:.0f} s", flush=True)
    by_task, by_cat = {}, {}
    for r in rows:
        t = Path(r["file"]).relative_to(data)
        for key, d in ((str(t), by_task), (t.parent.name, by_cat)):
            s = d.setdefault(key, [0, 0])
            s[0] += int(r["success"])
            s[1] += 1
    ok, n = sum(r["success"] for r in rows), len(rows)
    rate = ok / n if n else 0.0
    out = {"reading": "(2) 示范回放成功率 ≥ 95%", "subset": bool(args.limit), "limit": args.limit, "demos": n,
           "succeeded": ok, "rate": round(rate, 4), "pass": (rate >= 0.95) and not args.limit,
           "by_category": by_cat, "by_task": by_task, "bddl_vs_demo_file": bddl_check,
           "errors": [r for r in rows if "error" in r][:20],
           "drift_median": sorted(r.get("drift", 0) for r in rows)[n // 2] if n else None,
           "seconds": round(time.time() - t0, 1), "rows": rows}
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    print(f"MB REPLAY{' (SUBSET)' if args.limit else ''}: {ok}/{n} = {rate:.3f} -> "
          f"{'PASS' if out['pass'] else ('subset only' if args.limit else 'FAIL')}; by category {by_cat}")


if __name__ == "__main__":
    main()
