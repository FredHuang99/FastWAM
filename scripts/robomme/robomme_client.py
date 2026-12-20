"""RoboMME closed loop, simulator side (plan v22 6.6 step 4), 11-28 17:29 Opus. Runs ONLY inside RoboMME's own image
(robomme:582ab30; numpy + robomme, no fastwam import): `uv run --no-sync python /mwam/robomme_client.py ...`.
The policy (src/fastwam/fullft/robomme_policy.py, in mwam5090) listens on an AF_UNIX socket in a folder both containers
mount; messages = 4-byte header length + JSON header + raw uint8 images (the framing is copied here, not imported).
Per test episode k (RoboMME's own builder: BenchmarkEnvBuilder(task, dataset, action_space="ee_pose", max_steps), the
episode's environment seed fixed in its metadata):
  reset -> goal = info["task_goal"][0] (the string the training demos carry: robomme_convert.py reads task_goal[0]);
  the current frame = the last element of each *_list observation (earlier ones are video-demo frames, skipped as in
  the conversion); frame 0 = that frame;
  loop: send every frame since the last decision (front / wrist uint8, eef_state 6, gripper_state 2) -> receive
  `execute` absolute ee_pose actions -> env.step each; stop at info["status"] == "error" (e.g. an IK failure), or
  terminated / truncated (outcome = info["status"]; success = "success"), or --max-steps executed actions.
Writes <out>/episodes.jsonl (task, episode, goal, success, status, steps, seconds, error) and <out>/SUMMARY.json.
  python robomme_client.py --socket /cl/rpc.sock --key-file /cl/rpc.key --task PickXtimes --episodes 0 1 --out /cl
"""
from __future__ import annotations

import argparse
import json
import struct
import time
from pathlib import Path
from typing import Optional

import numpy as np


def pack(header: dict, payload: bytes = b"") -> bytes:
    h = json.dumps(header).encode()
    return struct.pack(">I", len(h)) + h + payload


def unpack(message: bytes):
    (n,) = struct.unpack(">I", message[:4])
    return json.loads(message[4:4 + n].decode()), message[4 + n:]


def last(x, ndim: int):
    """The current element of a RoboMME *_list observation value: a list of per-substep values, or one value, or a
    stacked array of them (one more dimension than a single value of `ndim` dimensions)."""
    if isinstance(x, (list, tuple)):
        x = x[-1]
    a = np.asarray(x)
    return a[-1] if a.ndim == ndim + 1 else a


def nth(x, i: int, ndim: int):
    """Element i of a RoboMME *_list observation value (12-19: the conditioning demonstration's frames)."""
    if isinstance(x, (list, tuple)):
        return np.asarray(x[i])
    a = np.asarray(x)
    return a[i] if a.ndim == ndim + 1 else a


def list_len(obs: dict) -> int:
    x = obs["front_rgb_list"]
    if isinstance(x, (list, tuple)):
        return len(x)
    a = np.asarray(x)
    return int(a.shape[0]) if a.ndim == 4 else 1


def frame_at(obs: dict, i: int, k: int, shown: bool) -> tuple:
    """12-19 Y0: element i of the reset's lists as frame k; shown = a frame of the conditioning demonstration."""
    front = np.ascontiguousarray(np.asarray(nth(obs["front_rgb_list"], i, 3), dtype=np.uint8))
    wrist = np.ascontiguousarray(np.asarray(nth(obs["wrist_rgb_list"], i, 3), dtype=np.uint8))
    eef = np.asarray(nth(obs["eef_state_list"], i, 1), dtype=np.float64).reshape(-1)[:6]
    grip = np.asarray(nth(obs["gripper_state_list"], i, 1), dtype=np.float64).reshape(-1)[:2]
    if front.shape != wrist.shape or front.ndim != 3:
        raise ValueError(f"front {front.shape} / wrist {wrist.shape}")
    return {"frame": k, "eef": eef.tolist(), "grip": grip.tolist(), "shape": list(front.shape), "shown": bool(shown)}, front, wrist


def frame_of(obs: dict, k: int) -> tuple:
    front = np.ascontiguousarray(np.asarray(last(obs["front_rgb_list"], 3), dtype=np.uint8))
    wrist = np.ascontiguousarray(np.asarray(last(obs["wrist_rgb_list"], 3), dtype=np.uint8))
    eef = np.asarray(last(obs["eef_state_list"], 1), dtype=np.float64).reshape(-1)[:6]
    grip = np.asarray(last(obs["gripper_state_list"], 1), dtype=np.float64).reshape(-1)[:2]
    if front.shape != wrist.shape or front.ndim != 3:
        raise ValueError(f"front {front.shape} / wrist {wrist.shape}")
    return {"frame": k, "eef": eef.tolist(), "grip": grip.tolist(), "shape": list(front.shape)}, front, wrist


def same_error_thrice(recent: list, row: dict) -> None:
    """12-21 05:4x: an environment-wide breakage that does not raise RuntimeError would otherwise turn every episode
    into an error row and the run would look complete; three episodes in a row ending with the same error end the run
    instead (scene-generation failures are per seed and differ)."""
    recent.append(row.get("error", "") if row.get("status") == "error" and row.get("steps", 0) == 0 else None)
    del recent[:-3]
    if len(recent) == 3 and recent[0] and recent[0] == recent[1] == recent[2]:
        raise RuntimeError(f"the same error ended 3 episodes in a row: {recent[0]}")


class PolicyError(RuntimeError):
    """12-21: the policy server answered not-ok; ends the run (as does a lost connection: OSError / EOFError, and any
    RuntimeError but RoboMME's SceneGenerationError, which ends that episode only, as an error row)."""


class Remote:
    def __init__(self, conn):
        self.conn = conn

    def call(self, header: dict, payload: bytes = b"") -> dict:
        self.conn.send_bytes(pack(header, payload))
        reply, _ = unpack(self.conn.recv_bytes())
        if not reply.get("ok"):
            raise PolicyError(f"policy error: {reply.get('error')}")
        return reply

    def decide(self, pending):
        payload = b"".join(front.tobytes() + wrist.tobytes() for _, front, wrist in pending)
        return self.call({"cmd": "decide", "frames": [f for f, _, _ in pending]}, payload)["actions"]


# 12-15 (Opus; paper prep E2): null events (Zhang & An, arXiv 2611.14488, Sec. 3 / A): at the first action-chunk
# boundary after policy steps `at` (48, 160) the robot pauses (holds its last absolute ee_pose target) or fidgets (the
# held target rotated about the gripper's own z axis by amp * sin, two back-and-forth cycles) for `steps` environment
# steps (100 = 5 s), the policy not queried. visible: those frames reach the policy like any other (frame index
# advances); hidden: they are executed but never sent and the frame index does not advance. Policy steps alone count
# against max_steps (the environment's own limit is raised by the injected steps). No null event -> exactly as before.
def _rpy_to_matrix(r, p, y):
    cr, sr, cp, sp, cy, sy = np.cos(r), np.sin(r), np.cos(p), np.sin(p), np.cos(y), np.sin(y)
    return np.array([[cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
                     [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
                     [-sp, cp * sr, cp * cr]])


def _matrix_to_rpy(m):
    p = np.arcsin(-np.clip(m[2, 0], -1.0, 1.0))
    return np.array([np.arctan2(m[2, 1], m[2, 2]), p, np.arctan2(m[1, 0], m[0, 0])])


def null_actions(kind: str, hold, steps: int, amp: float):
    hold = np.asarray(hold, dtype=np.float64)
    if kind == "pause":
        return [hold.copy() for _ in range(steps)]
    if kind == "fidget":
        base = _rpy_to_matrix(*hold[3:6])
        out = []
        for i in range(steps):
            th = amp * np.sin(4.0 * np.pi * i / max(1, steps - 1))
            rz = np.array([[np.cos(th), -np.sin(th), 0.0], [np.sin(th), np.cos(th), 0.0], [0.0, 0.0, 1.0]])
            a = hold.copy()
            a[3:6] = _matrix_to_rpy(base @ rz)
            out.append(a)
        return out
    raise ValueError(f"null event kind {kind!r}")


def run_episode(env, remote: Remote, task: str, episode: int, max_steps: int, null: Optional[dict] = None) -> dict:
    t0 = time.monotonic()
    obs, info = env.reset()
    goal = info["task_goal"][0] if isinstance(info.get("task_goal"), (list, tuple)) else str(info.get("task_goal"))
    rep = remote.call({"cmd": "reset", "task": task, "episode": int(episode), "goal": goal})
    if rep.get("demo") == "keep":                       # 12-19 Y0: the demonstration's frames first, then the current
        n = list_len(obs)
        pending = [frame_at(obs, i, i, i < n - 1) for i in range(n)]
        k, steps = n - 1, 0
    else:
        pending, k, steps = [frame_of(obs, 0)], 0, 0
    status, error = "max_steps", ""
    todo = sorted(int(x) for x in (null or {}).get("at", [])) if null else []
    events, last_action = [], None
    while steps < max_steps:
        done = False
        if todo and steps >= todo[0] and last_action is not None:              # a chunk boundary after policy step at
            todo.pop(0)
            f0, _, _ = frame_of(obs, k)
            ev = {"at_policy_step": steps, "kind": null["kind"], "visible": bool(null["visible"]), "eef_before": f0["eef"],
                  "grip_before": f0["grip"]}
            for a in null_actions(null["kind"], last_action, int(null.get("steps", 100)), float(null.get("amp", 0.3))):
                obs, reward, terminated, truncated, info = env.step(np.asarray(a, dtype=np.float32))
                if info is not None and info.get("status") == "error":
                    status, error, done = "error", "during null event: " + str(info.get("error_message", ""))[:280], True
                    break
                if bool(terminated) or bool(truncated):
                    status, done = str(info.get("status", "unknown")), True
                    break
                if null["visible"]:
                    k += 1
                    pending.append(frame_of(obs, k))
            f1, _, _ = frame_of(obs, k)
            if not null["visible"] and pending:          # hidden: the policy's current frame is the world after it
                pending[-1] = frame_of(obs, k)
            ev.update(eef_after=f1["eef"], grip_after=f1["grip"],
                      moved_m=round(float(np.linalg.norm(np.asarray(f1["eef"][:3]) - np.asarray(f0["eef"][:3]))), 4))
            events.append(ev)
            if done:
                break
        actions = remote.decide(pending)
        pending = []
        for a in actions:
            last_action = np.asarray(a, dtype=np.float64)
            obs, reward, terminated, truncated, info = env.step(np.asarray(a, dtype=np.float32))
            steps += 1
            if info is not None and info.get("status") == "error":
                status, error, done = "error", str(info.get("error_message", ""))[:300], True
                break
            if bool(terminated) or bool(truncated):
                status, done = str(info.get("status", "unknown")), True
                break
            k += 1
            pending.append(frame_of(obs, k))
            if steps >= max_steps:
                break
        if done:
            break
    row = {"task": task, "episode": int(episode), "goal": goal, "success": status == "success", "status": status,
           "steps": steps, "seconds": round(time.monotonic() - t0, 1), "error": error}
    if null:
        row["null_events"] = events
    return row


def run_job(conn, job: dict) -> dict:
    """12-01 (plan v23 automation item 7): the resident client (robomme_daemon.py) got a job from the policy server over
    an open connection; run it here and send each episode's row back ({"cmd": "result"}); the server writes
    episodes.jsonl / SUMMARY.json on its side (mwam5090). Then close."""
    import sys
    import traceback
    remote = Remote(conn)
    task, dataset, max_steps = job.get("task", "PickXtimes"), job.get("dataset", "test"), int(job.get("max_steps", 1300))
    n = ok = 0

    def report(msg):
        # 12-16 (E2 0-episode runs): anything that stops the job before or between episodes goes back as a row, so the
        # server's episodes.jsonl / SUMMARY.json show it (the resident client's own log is on the host only)
        remote.call({"cmd": "result", "row": {"task": task, "episode": -1, "goal": "", "success": False, "status": "error",
                                              "steps": 0, "seconds": 0.0, "error": ("client: " + msg)[-1500:]}})
    try:
        from robomme.env_record_wrapper import BenchmarkEnvBuilder
        null = job.get("null_event") or None                                # 12-15 E2 (see null_actions)
        extra = len(null.get("at", [])) * int(null.get("steps", 100)) if null else 0
        builder = BenchmarkEnvBuilder(env_id=task, dataset=dataset, action_space="ee_pose", max_steps=max_steps + extra)
        episodes = job.get("episodes") or list(range(builder.get_episode_num()))
        if not episodes:
            report(f"no episodes: get_episode_num() = {builder.get_episode_num()} for {task} / {dataset}; python "
                   f"{sys.version.split()[0]}")
    except Exception:                                                       # noqa: BLE001
        report("before the first episode: " + traceback.format_exc())
        remote.call({"cmd": "close"})
        return {"episodes": 0, "success": 0}
    recent: list = []
    try:
        for ep in episodes:
            env = None
            try:
                try:
                    env = builder.make_env_for_episode(int(ep))             # 12-21: inside (scene generation can fail here)
                    row = run_episode(env, remote, task, int(ep), max_steps, null)
                except (PolicyError, OSError, EOFError):
                    raise
                except RuntimeError as e:
                    # 12-21 05:4x: only RoboMME's SceneGenerationError ends just this episode. Any other RuntimeError
                    # (A40 12-21: "vk::createInstanceUnique: ErrorIncompatibleDriver" -- the renderer is broken) ends
                    # the run as before 12-21, so the eval script sees a CLIENT FAILURE and waits for the fix instead of
                    # writing 50 error rows and calling the task done (f1824b64 did that to all 16 A40 tasks).
                    if type(e).__name__ != "SceneGenerationError":
                        raise
                    row = {"task": task, "episode": int(ep), "goal": "", "success": False, "status": "error",
                           "steps": 0, "seconds": 0.0, "error": f"client: {type(e).__name__}: {e}"[:300]}
                except Exception as e:                                      # noqa: BLE001 (a simulator error ends this episode only)
                    row = {"task": task, "episode": int(ep), "goal": "", "success": False, "status": "error",
                           "steps": 0, "seconds": 0.0, "error": f"client: {type(e).__name__}: {e}"[:300]}
            finally:
                if env is not None:
                    env.close()
            remote.call({"cmd": "result", "row": row})
            same_error_thrice(recent, row)
            n += 1
            ok += bool(row["success"])
            print(f"[robomme-client] {time.strftime('%F %T')} {task} episode {ep}: {row['status']} after {row['steps']} "
                  f"steps ({row['seconds']} s){' ' + row['error'] if row.get('error') else ''}", flush=True)
    except Exception:                                                       # noqa: BLE001 (12-16: reported, then closed)
        try:
            report(f"after {n} episodes: " + traceback.format_exc())
        except Exception:                                                   # noqa: BLE001
            pass
        raise
    finally:
        remote.call({"cmd": "close"})
    return {"episodes": n, "success": ok}


def main():
    from multiprocessing.connection import Client
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--socket", required=True, help="an AF_UNIX path, or host:port (TCP)")
    ap.add_argument("--key-file", default="", help="default: the key in $MWAM_RPC_KEY")
    ap.add_argument("--task", default="PickXtimes")
    ap.add_argument("--dataset", default="test")
    ap.add_argument("--episodes", type=int, nargs="*", default=None, help="default: every episode of the split")
    ap.add_argument("--max-steps", type=int, default=1300, help="RoboMME's MME-VLA setting")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    from robomme.env_record_wrapper import BenchmarkEnvBuilder
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    builder = BenchmarkEnvBuilder(env_id=a.task, dataset=a.dataset, action_space="ee_pose", max_steps=a.max_steps)
    episodes = a.episodes if a.episodes else list(range(builder.get_episode_num()))
    import os
    key = Path(a.key_file).read_bytes().strip() if a.key_file else os.environ.get("MWAM_RPC_KEY", "").encode()
    host, sep, port = a.socket.rpartition(":")
    address, family = (((host or "127.0.0.1"), int(port)), "AF_INET") if sep and port.isdigit() and "/" not in a.socket \
        else (a.socket, "AF_UNIX")
    rows, recent = [], []
    with Client(address, family=family, authkey=key) as conn:
        remote = Remote(conn)
        try:
            for ep in episodes:
                # 12-21 02:3x: as run_job above (12-16), an environment error ends this episode only and is recorded as
                # an error row (H-25 release condition 1 counts these: < 2%). Before, VideoPlaceButton val episode 15
                # (SceneGenerationError "Target 4 sampling failed", in the env's _load_scene) ended the whole client
                # and 35 episodes stayed missing on the 8x (12-21 02:00). A policy error or a lost connection still ends it.
                env = None
                try:
                    env = builder.make_env_for_episode(ep)
                    row = run_episode(env, remote, a.task, ep, a.max_steps)
                except (PolicyError, OSError, EOFError):
                    raise
                except RuntimeError as e:                                   # 12-21 05:4x: see run_job
                    if type(e).__name__ != "SceneGenerationError":
                        raise
                    row = {"task": a.task, "episode": int(ep), "goal": "", "success": False, "status": "error",
                           "steps": 0, "seconds": 0.0, "error": f"client: {type(e).__name__}: {e}"[:300]}
                except Exception as e:                                      # noqa: BLE001
                    row = {"task": a.task, "episode": int(ep), "goal": "", "success": False, "status": "error",
                           "steps": 0, "seconds": 0.0, "error": f"client: {type(e).__name__}: {e}"[:300]}
                finally:
                    if env is not None:
                        try:
                            env.close()
                        except Exception:                                   # noqa: BLE001
                            pass
                rows.append(row)
                with (out / "episodes.jsonl").open("a") as f:
                    f.write(json.dumps(row) + "\n")
                same_error_thrice(recent, row)
                print(f"[robomme-client] {time.strftime('%F %T')} {a.task} episode {ep}: {row['status']} "
                      f"after {row['steps']} steps ({row['seconds']} s){' ' + row['error'] if row['error'] else ''}",
                      flush=True)
        finally:
            remote.call({"cmd": "close"})
    summary = {"task": a.task, "dataset": a.dataset, "episodes": len(rows), "success": sum(r["success"] for r in rows),
               "errors": sum(r["status"] == "error" for r in rows), "max_steps": a.max_steps}
    (out / "SUMMARY.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(f"[robomme-client] DONE {json.dumps(summary)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
