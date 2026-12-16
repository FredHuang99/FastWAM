"""RoboMME, all 16 tasks: inventory of the raw training HDF5 (12-16 23:xx, Opus; MemWAM_RoboMME16_Plan_20261216
sections 5 and 8, preparation). Descriptive only: no verdict reads it and nothing is registered on it.

Per task and per episode (record_dataset_<Task>.h5, RoboMME's layout doc/h5_data_format.md; timestep_<i>[_dup<k>]
ordered by (i, k)), split into the conditioning-video phase (info/is_video_demo) and the execution phase:
  steps; first / last timestep index of each phase (the official notes say the return-to-home motion between the
  phases is not recorded, so the index can jump); end-effector path length (sum of |d xyz|) and span per axis;
  gripper width (obs/gripper_state, two fingers summed) min / max; how many times obs/is_gripper_close switches on and
  off; how many times the gripper command (action joint_action[7], -1 close / +1 open) switches, where recorded;
  reversals of z, x and y with a 0.012 m hysteresis (our v3c rule's delta; descriptive here, not the event rule).
Also per task: goal texts (up to 5 distinct), episodes, frames per phase (total / median / max), and the share of
episodes whose video phase moves the end effector more than 0.05 m (= the robot itself acts in the video).

Runs inside RoboMME's own image (h5py + numpy), CPU only, read-only; one process per task.
  uv run --no-sync python /tools/robomme_inventory16.py --data /data --out /out
Writes <out>/INVENTORY16.json (per task) and <out>/INVENTORY16_episodes.jsonl (per episode).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import h5py
import numpy as np

TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube",
         "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask", "ButtonUnmaskSwap",
         "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder",
         "MoveCube", "InsertPeg", "PatternLock", "RouteStick"]
DELTA = 0.012
MOVES = 0.05


def step_key(k: str):
    parts = k.split("_")
    return int(parts[1]), int(parts[2][3:]) if len(parts) > 2 and parts[2].startswith("dup") else 0


def scalar_flag(group, key) -> bool | None:
    if group is None or key not in group:
        return None
    v = group[key][()]
    if isinstance(v, (bytes, str, np.bytes_)):
        return None
    return bool(np.reshape(np.asarray(v), -1)[0])


def vec(group, key, n):
    if group is None or key not in group:
        return None
    v = group[key][()]
    if isinstance(v, (bytes, str, np.bytes_)) or (isinstance(v, np.ndarray) and v.dtype.kind in "OSU"):
        return None
    v = np.asarray(v, dtype=np.float64).reshape(-1)
    return v if v.size == n else None


def as_str(raw) -> str:
    if isinstance(raw, np.ndarray):
        raw = raw.reshape(-1)[0] if raw.size else ""
    if isinstance(raw, (bytes, np.bytes_)):
        return raw.decode("utf-8", errors="replace")
    return str(raw)


def reversals(x: np.ndarray, delta: float = DELTA) -> int:
    """Direction changes of a 1-D path, each confirmed by moving back delta from the running extreme."""
    if x.size < 2:
        return 0
    n, direction, ext = 0, 0, x[0]
    for v in x[1:]:
        if direction >= 0 and v > ext:
            ext = v
            if direction == 0 and v - x[0] >= delta:
                direction = 1
        elif direction <= 0 and v < ext:
            ext = v
            if direction == 0 and x[0] - v >= delta:
                direction = -1
        if direction == 1 and ext - v >= delta:
            n, direction, ext = n + 1, -1, v
        elif direction == -1 and v - ext >= delta:
            n, direction, ext = n + 1, 1, v
    return n


def switches(seq) -> int:
    s = [v for v in seq if v is not None]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


def phase_stats(rows):
    if not rows:
        return {"steps": 0}
    xyz = np.array([r["eef"][:3] for r in rows if r["eef"] is not None])
    width = np.array([r["width"] for r in rows if r["width"] is not None])
    out = {"steps": len(rows), "first_index": rows[0]["index"], "last_index": rows[-1]["index"]}
    if len(xyz) >= 2:
        d = np.linalg.norm(np.diff(xyz, axis=0), axis=1)
        out.update(path=round(float(d.sum()), 4), span=[round(float(v), 4) for v in xyz.max(0) - xyz.min(0)],
                   rev_x=reversals(xyz[:, 0]), rev_y=reversals(xyz[:, 1]), rev_z=reversals(xyz[:, 2]))
    if len(width):
        out.update(width_min=round(float(width.min()), 4), width_max=round(float(width.max()), 4))
    out["close_flag_switches"] = switches([r["closed"] for r in rows])
    cmd = [None if r["cmd"] is None else (r["cmd"] < 0) for r in rows]
    out["command_rows"] = sum(c is not None for c in cmd)
    out["command_switches"] = switches(cmd)
    return out


def one_task(args):
    task, data = args
    path = Path(data) / f"record_dataset_{task}.h5"
    t0 = time.time()
    if not path.exists():
        return task, {"error": f"missing {path}"}, []
    episodes, goals = [], []
    with h5py.File(path, "r") as f:
        for name in sorted((k for k in f.keys() if k.startswith("episode_")), key=lambda k: int(k.split("_")[1])):
            ep = f[name]
            goal = ""
            if "setup" in ep and "task_goal" in ep["setup"]:
                g = ep["setup"]["task_goal"][()]
                goal = as_str(g[0] if isinstance(g, np.ndarray) and g.size else g)
            if goal and goal not in goals and len(goals) < 5:
                goals.append(goal)
            video, execution = [], []
            for k in sorted((k for k in ep.keys() if k.startswith("timestep_")), key=step_key):
                ts = ep[k]
                obs, act, info = ts.get("obs"), ts.get("action"), ts.get("info")
                grip = vec(obs, "gripper_state", 2)
                ja = vec(act, "joint_action", 8)
                row = {"index": step_key(k)[0], "eef": vec(obs, "eef_state", 6),
                       "width": None if grip is None else float(grip.sum()),
                       "closed": scalar_flag(obs, "is_gripper_close"),
                       "cmd": None if ja is None else float(ja[7])}
                (video if scalar_flag(info, "is_video_demo") else execution).append(row)
            v, e = phase_stats(video), phase_stats(execution)
            episodes.append({"task": task, "episode": name, "goal": goal, "video": v, "exec": e})
    n = len(episodes)

    def col(phase, key):
        return np.array([ep[phase].get(key, 0) for ep in episodes], dtype=np.float64)

    summary = {"episodes": n, "goals": goals, "seconds": round(time.time() - t0, 1)}
    for phase in ("video", "exec"):
        steps = col(phase, "steps")
        s = {"episodes_with_phase": int((steps > 0).sum()), "frames_total": int(steps.sum()),
             "frames_median": float(np.median(steps)) if n else 0.0, "frames_max": int(steps.max()) if n else 0}
        for key in ("path", "rev_x", "rev_y", "rev_z", "close_flag_switches", "command_switches"):
            vals = col(phase, key)
            s[f"{key}_median"] = float(np.median(vals)) if n else 0.0
            s[f"{key}_max"] = float(vals.max()) if n else 0.0
        if phase == "video":
            s["share_episodes_robot_moves"] = round(float((col(phase, "path") > MOVES).mean()), 3) if n else 0.0
        summary[phase] = s
    jumps = [ep["exec"]["first_index"] - ep["video"]["last_index"] for ep in episodes
             if ep["video"].get("steps") and ep["exec"].get("steps")]
    summary["index_jump_median"] = float(np.median(jumps)) if jumps else None
    return task, summary, episodes


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--tasks", default=",".join(TASKS))
    a = p.parse_args()
    tasks = [t for t in a.tasks.split(",") if t]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    result, rows = {}, []
    with ProcessPoolExecutor(max_workers=len(tasks)) as pool:
        for task, summary, episodes in pool.map(one_task, [(t, a.data) for t in tasks]):
            result[task] = summary
            rows.extend(episodes)
            v, e = summary.get("video", {}), summary.get("exec", {})
            print(f"[inv16] {task:17s} eps {summary.get('episodes', 0):4d}  video frames {v.get('frames_total', 0):7d} "
                  f"(moves in {v.get('share_episodes_robot_moves', 0):.2f} of eps; close switches med "
                  f"{v.get('close_flag_switches_median', 0):.0f}, z/y rev med {v.get('rev_z_median', 0):.0f}/"
                  f"{v.get('rev_y_median', 0):.0f})  exec frames {e.get('frames_total', 0):7d}  "
                  f"{summary.get('error', '')}", flush=True)
    total_v = sum(r.get("video", {}).get("frames_total", 0) for r in result.values())
    total_e = sum(r.get("exec", {}).get("frames_total", 0) for r in result.values())
    doc = {"what": "RoboMME 16-task raw HDF5 inventory (descriptive)", "data": a.data, "delta": DELTA,
           "moves_threshold_m": MOVES, "frames_video_total": total_v, "frames_exec_total": total_e, "tasks": result}
    (out / "INVENTORY16.json").write_text(json.dumps(doc, indent=1))
    with open(out / "INVENTORY16_episodes.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"[inv16] total frames: video {total_v}, execution {total_e}; -> {out / 'INVENTORY16.json'}", flush=True)
    return 0 if all("error" not in r for r in result.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
