"""RoboMME demo generation for card 54 (12-12, Opus; plan v25 5.3 = claude/MemWAM_Plan_v25_20261212.md, user approved
14:38): more expert demonstrations of PickXtimes and BinFill with NEW seeds, made by RoboMME's own environments and
scripted oracle (the task_list "solve" callables with the fail-aware Panda motion planner, screw -> RRT* retries), and
recorded by RoboMME's own RobommeRecordWrapper -- the procedure of RoboMME's tests/_shared/dataset_generation.py at
582ab30 (_run_one_episode / _run_episode_with_retry), copied here because the image robomme:582ab30 does not ship
tests/. Nothing in the environment is changed; no annotation. Runs ONLY inside robomme:582ab30
(launcher scripts/robomme/robomme_gen_a40.sh on the A40 host).
Seeds (set here, before any generated episode): PickXtimes 9,000,000 + 100 i, BinFill 9,500,000 + 100 i (+ attempt
0..29 when the expert fails, as RoboMME's helper does) -- disjoint from RoboMME's train (1,000-13,902), test
(510,000-544,900) and val (1,010,000-1,044,900) seeds. Episode numbers 1000 + i (never <= 5, so no failure-recovery
episodes, which RoboMME's helper makes for episodes 0-5). Difficulty: the train split's proportions (easy 50 %, medium
25 %, hard 25 %), cycling easy, easy, medium, hard.
Output under --out:
  <Task>/work/hdf5_files/<Task>_ep<e>_seed<s>.h5   one per kept episode (failed attempts' files are removed); a kept
                                                    episode must hold >= 1 recorded step
  <Task>/work/videos/*.mp4                          RoboMME's own videos (recording needs save_video=True), unused
  <Task>/gen_w<k>.jsonl                             one row per attempt: episode, seed, difficulty, ok, seconds, error
  data/record_dataset_<Task>.h5                     the kept episodes merged (groups episode_<e>), the layout
                                                    robomme_convert.py reads
  GEN_<Task>.json                                   counts, seeds, difficulty mix, expert success rate, minutes
  uv run --no-sync python /tools/robomme_gen.py --out /out --n 400 --workers 4 [--tasks PickXtimes BinFill]
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import sys
import time
import traceback
from pathlib import Path

START = {"PickXtimes": 9_000_000, "BinFill": 9_500_000}
# 12-17 (Opus; Fable's RoboMME decision v2 item 10 / H-32: all 16 tasks, 400 kept each): the other 14 tasks start at
# 7,000,000 + 100,000 k (k = position below), 100 seeds per episode slot (+ attempts 0..29) -> 7.0M-8.44M: above
# RoboMME's train (1,000-25,900), val (1,010,000-1,164,901) and test (510,000-664,900) seeds, below card 54's 9.0M /
# 9.5M ranges and the OOD-test seeds (34,104,114 and up; env_metadata at 582ab30). H-27 re-checks zero overlap.
for _k, _t in enumerate(["SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask", "ButtonUnmaskSwap",
                         "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube", "InsertPeg",
                         "PatternLock", "RouteStick"]):
    START[_t] = 7_000_000 + 100_000 * _k
EP_BASE = 1000
CYCLE = ("easy", "easy", "medium", "hard")
MAX_SEED_ATTEMPTS = 30
SCREW_MAX, RRT_MAX = 3, 3


def _tensor_to_bool(value) -> bool:
    import numpy as np
    import torch
    if value is None:
        return False
    if isinstance(value, torch.Tensor):
        return bool(value.detach().cpu().bool().item())
    if isinstance(value, np.ndarray):
        return bool(np.any(value))
    return bool(value)


def _patch_planner_screw_to_rrt(planner, ScrewPlanFailure) -> None:
    original_screw = planner.move_to_pose_with_screw
    original_rrt = planner.move_to_pose_with_RRTStar

    def _move_screw_then_rrt(*args, **kwargs):
        for _ in range(SCREW_MAX):
            try:
                result = original_screw(*args, **kwargs)
            except ScrewPlanFailure:
                continue
            if isinstance(result, int) and result == -1:
                continue
            return result
        for _ in range(RRT_MAX):
            try:
                result = original_rrt(*args, **kwargs)
            except Exception:                                               # noqa: BLE001 (RoboMME's helper does the same)
                continue
            if isinstance(result, int) and result == -1:
                continue
            return result
        return -1

    planner.move_to_pose_with_screw = _move_screw_then_rrt


def run_one_episode(env_id: str, episode: int, seed: int, difficulty: str, output_dir: Path) -> bool:
    """RoboMME 582ab30 tests/_shared/dataset_generation.py _run_one_episode, unchanged in substance."""
    import gymnasium as gym
    import torch
    from robomme.env_record_wrapper import RobommeRecordWrapper, FailsafeTimeout
    import robomme.robomme_env  # noqa: F401 (importing the package registers the environments)
    from robomme.robomme_env.utils.SceneGenerationError import SceneGenerationError
    from robomme.robomme_env.utils.planner_fail_safe import (
        FailAwarePandaArmMotionPlanningSolver, FailAwarePandaStickMotionPlanningSolver, ScrewPlanFailure)
    env_kwargs = dict(obs_mode="rgb+depth+segmentation", control_mode="pd_joint_pos", render_mode="rgb_array",
                      reward_mode="dense", seed=seed, difficulty=difficulty)
    if episode <= 5:
        env_kwargs["robomme_failure_recovery"] = True
        env_kwargs["robomme_failure_recovery_mode"] = "z" if episode <= 2 else "xy"
    env = gym.make(env_id, **env_kwargs)
    # save_video=True as RoboMME's own tests: at 582ab30 the recorder buffers a step for the HDF5 only inside its video
    # branch (RecordWrapper.step: `if self._video_should_record(...)`), so save_video=False records no step at all
    env = RobommeRecordWrapper(env, dataset=str(output_dir), env_id=env_id, episode=episode, seed=seed, save_video=True)
    ok = False
    try:
        env.reset()
        if env_id in ("PatternLock", "RouteStick"):
            planner = FailAwarePandaStickMotionPlanningSolver(
                env, debug=False, vis=False, base_pose=env.unwrapped.agent.robot.pose, visualize_target_grasp_pose=False,
                print_env_info=False, joint_vel_limits=0.3)
        else:
            planner = FailAwarePandaArmMotionPlanningSolver(
                env, debug=False, vis=False, base_pose=env.unwrapped.agent.robot.pose, visualize_target_grasp_pose=False,
                print_env_info=False)
        _patch_planner_screw_to_rrt(planner, ScrewPlanFailure)
        tasks = list(getattr(env.unwrapped, "task_list", []) or [])
        for task_entry in tasks:
            solve_callable = task_entry.get("solve")
            if not callable(solve_callable):
                continue
            env.unwrapped.evaluate(solve_complete_eval=True)
            screw_failed = False
            try:
                solve_result = solve_callable(env, planner)
                if isinstance(solve_result, int) and solve_result == -1:
                    screw_failed = True
                    env.unwrapped.failureflag = torch.tensor([True])
                    env.unwrapped.successflag = torch.tensor([False])
                    env.unwrapped.current_task_failure = True
            except ScrewPlanFailure:
                screw_failed = True
                env.unwrapped.failureflag = torch.tensor([True])
                env.unwrapped.successflag = torch.tensor([False])
                env.unwrapped.current_task_failure = True
            except FailsafeTimeout:
                break
            evaluation = env.unwrapped.evaluate(solve_complete_eval=True)
            if _tensor_to_bool(evaluation.get("success", False)):
                ok = True
                break
            if screw_failed or _tensor_to_bool(evaluation.get("fail", False)):
                break
        else:
            evaluation = env.unwrapped.evaluate(solve_complete_eval=True)
            ok = _tensor_to_bool(evaluation.get("success", False))
        ok = ok or _tensor_to_bool(getattr(env, "episode_success", False))
    except SceneGenerationError:
        ok = False
    finally:
        try:
            env.close()
        except Exception:                                                   # noqa: BLE001
            pass
    return ok


def recorded_steps(h5: Path, episode: int) -> int:
    import h5py
    try:
        with h5py.File(h5, "r") as f:
            g = f.get(f"episode_{episode}")
            return 0 if g is None else sum(1 for k in g.keys() if k.startswith("timestep_"))
    except OSError:
        return 0


def plan(task: str, n: int):
    return [(i, EP_BASE + i, START[task] + 100 * i, CYCLE[i % len(CYCLE)]) for i in range(n)]


def done_rows(path: Path):
    rows = []
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def worker(job):
    task, items, out, wid, gpu = job
    if gpu is not None:
        os.environ["CUDA_VISIBLE_DEVICES"] = str(gpu)
    out = Path(out)
    work = out / task / "work"
    work.mkdir(parents=True, exist_ok=True)
    log = out / task / f"gen_w{wid}.jsonl"
    finished = {r["episode"] for r in done_rows(log) if r.get("ok")}
    exhausted = {}
    for r in done_rows(log):
        exhausted[r["episode"]] = exhausted.get(r["episode"], 0) + 1
    kept = 0
    for i, episode, base, difficulty in items:
        if episode in finished or exhausted.get(episode, 0) >= MAX_SEED_ATTEMPTS:
            continue
        for attempt in range(exhausted.get(episode, 0), MAX_SEED_ATTEMPTS):
            seed = base + attempt
            t0 = time.time()
            err = ""
            try:
                ok = run_one_episode(task, episode, seed, difficulty, work)
            except Exception as e:                                          # noqa: BLE001 (RoboMME's helper retries too)
                ok, err = False, f"{type(e).__name__}: {e}"[:300]
            h5 = work / "hdf5_files" / f"{task}_ep{episode}_seed{seed}.h5"
            if ok and not h5.exists():
                ok, err = False, "no hdf5 written"
            if ok:
                n_steps = recorded_steps(h5, episode)
                if n_steps == 0:
                    ok, err = False, "hdf5 has no recorded step"
            if not ok and h5.exists():
                h5.unlink()
            row = {"task": task, "i": i, "episode": episode, "seed": seed, "attempt": attempt, "difficulty": difficulty,
                   "ok": ok, "seconds": round(time.time() - t0, 1), "error": err, "file": h5.name if ok else ""}
            with open(log, "a") as f:
                f.write(json.dumps(row) + "\n")
            print(f"[robomme-gen] {time.strftime('%F %T')} w{wid} {task} ep {episode} seed {seed} {difficulty}: "
                  f"{'kept' if ok else 'failed'} ({row['seconds']} s){' ' + err if err else ''}", flush=True)
            if ok:
                kept += 1
                break
    return kept


def merge(task: str, out: Path, link: bool = False):
    import h5py
    rows = []
    for log in sorted((out / task).glob("gen_w*.jsonl")):
        rows += done_rows(log)
    kept = sorted((r for r in rows if r.get("ok")), key=lambda r: r["episode"])
    data = out / "data"
    data.mkdir(parents=True, exist_ok=True)
    dst_path = data / f"record_dataset_{task}.h5"
    tmp = data / f".record_dataset_{task}.h5.tmp"
    if tmp.exists():
        tmp.unlink()
    with h5py.File(tmp, "w") as dst:
        for r in kept:
            src_path = out / task / "work" / "hdf5_files" / r["file"]
            with h5py.File(src_path, "r") as src:
                g = f"episode_{r['episode']}"
                if g not in src:
                    raise SystemExit(f"{src_path} has no group {g} (groups {list(src.keys())[:5]})")
                if link:     # 12-17: an HDF5 external link (absolute path), not a second copy of the episode
                    dst[g] = h5py.ExternalLink(str(src_path.resolve()), "/" + g)
                else:
                    src.copy(src[g], dst, name=g)
    os.replace(tmp, dst_path)
    tries = len(rows)
    diff = {}
    for r in kept:
        diff[r["difficulty"]] = diff.get(r["difficulty"], 0) + 1
    summary = {"task": task, "kept": len(kept), "tries": tries, "expert_success_rate": round(len(kept) / max(1, tries), 4),
               "episodes": [kept[0]["episode"], kept[-1]["episode"]] if kept else [],
               "seeds": [min(r["seed"] for r in kept), max(r["seed"] for r in kept)] if kept else [],
               "difficulty": diff, "minutes_of_attempts": round(sum(r.get("seconds", 0) for r in rows) / 60, 1),
               "errors": sorted({r["error"] for r in rows if r.get("error")})[:10], "merged": str(dst_path),
               "merged_as": "external links" if link else "copies"}
    (out / f"GEN_{task}.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(f"[robomme-gen] {task}: {json.dumps(summary)}", flush=True)
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tasks", nargs="+", default=["PickXtimes", "BinFill"])
    ap.add_argument("--n", type=int, required=True, help="kept episodes per task")
    ap.add_argument("--workers", type=int, default=1, help="processes per task")
    ap.add_argument("--merge-only", action="store_true")
    ap.add_argument("--link", action="store_true", help="12-17: merge by HDF5 external links to the per-episode files "
                    "(absolute paths; mount the output at the same path wherever it is read) instead of copying them")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for t in a.tasks:
        if t not in START:
            raise SystemExit(f"no seed range for {t}")
    if not a.merge_only:
        jobs = []
        for t in a.tasks:
            items = plan(t, a.n)
            for w in range(a.workers):
                jobs.append((t, items[w::a.workers], str(out), w, None))
        print(f"[robomme-gen] {time.strftime('%F %T')} {len(jobs)} worker(s): {a.tasks} x {a.n} episodes", flush=True)
        ctx = mp.get_context("spawn")
        with ctx.Pool(len(jobs)) as pool:
            kept = pool.map(worker, jobs)
        print(f"[robomme-gen] {time.strftime('%F %T')} kept per worker {kept}", flush=True)
    bad = []
    for t in a.tasks:
        s = merge(t, out, link=a.link)
        if s["kept"] < a.n:
            bad.append(f"{t}: {s['kept']} of {a.n}")
    if bad:
        print(f"[robomme-gen] NOT ALL KEPT: {bad}", flush=True)
        return 1
    print("[robomme-gen] DONE", flush=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:                                                       # noqa: BLE001
        traceback.print_exc()
        sys.exit(1)
