"""Plan v20 card 8 (11-24, Opus; user 11-24: the benchmark's own generation script may be run). SIMULATOR side: runs in
the simulator python with cwd = the RMBench checkout the closed loop evaluates with (same commit, nothing pulled), started
by `fastwam.memory_v2.online gen` (the same render environment as `plan` / `run`).
It loads RMBench's scripts/collect_data.py UNMODIFIED and calls its main() (config demo_clean, its embodiment and camera
settings) with ONE change made from outside: its run() is replaced by run_seeds() below, a copy of collect_data.run()
whose seed loop starts at --start-seed (the original starts at 0 or after seed.txt) or walks an explicit --seeds list,
and whose save path is --out. The two phases are the original's: (1) setup_demo / play_once / plan_success and
check_success -> save_traj_data, seed.txt after every seed; (2) replay with save_data -> merge_pkl_to_hdf5_video (the
official hdf5 + instruction json + scene_info). Resumable (seed.txt / existing hdf5).
  python -B -u gen_demos.py --task observe_and_pickup --start-seed 10000000 --episodes 155 --out <dir>
  python -B -u gen_demos.py --task observe_and_pickup --seeds 0 1 2 --out <dir>          (render check: official seeds)
Output: <out>/demo_clean/<task>/aloha_agilex/{data/episode_*.hdf5, instruction/, seed.txt, scene_info.json} + GEN.json.
11-27 plan v21 card 25 (user 11-27 approved generated data): --target K (observe_and_pickup only; default off = exactly as
before). The benchmark draws the target as its LAST draw of load_actors, np.random.randint(len(self.object))
(envs/observe_and_pickup.py l.130); with --target the hook below lets that draw happen unchanged (the random stream, and
so every later draw, stays the benchmark's) and only replaces the value it returns by K. Nothing else changes: the table,
its objects and their poses are the seed's; the shelf shows candidate K; the expert picks candidate K. A seed whose table
holds K or fewer candidates is skipped (no episode). Every setup writes one line to <save_path>/targets.jsonl
(seed, forced K, the benchmark's own draw, number of candidates, phase).
12-01 plan v23 card 40 (press_button only; default off = exactly as before): --press-quota Q keeps a seed only while its
count pair (card_id_1, card_id_2, read from the environment after setup_demo; envs/press_button.py l.19-20 draw N1 in
1-9, N2 in 1..10-N1) has fewer than Q expert-successful seeds; --press-probe keeps the first expert-successful seed of
each N1 in 1-8 (N2 as drawn). Nothing in the environment is changed: a seed whose pair is full is set up, read and
closed (skipped, no expert run). Every setup writes <save_path>/cards.jsonl (seed, n1, n2, kept / skipped / expert
failed). --max-tries caps the seeds tried in phase 1 (then phase 2 saves what was kept).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import time


def install_capture_hook(task):
    """12-28 (Opus; v7 figure request, user 12-28 13:42): MWAM_CAPTURE_DIR set -> every frame the replay SAVES (phase 2,
    Base_Task._take_picture with save_data) is also rendered by one extra camera with the head camera's pose, fovy, near
    and far at MWAM_CAPTURE_W x MWAM_CAPTURE_H (default 1280 x 960), written as PNG:
        $MWAM_CAPTURE_DIR/<task>/seed_<seed>[_t<K>]/<frame:05d>.png      (frame = the hdf5 frame index, FRAME_IDX)
        .../frames.jsonl      per frame: frame, wall (an entity named 'wall' in the scene)
        .../setup.json        at frame 0: seed, forced target, the env's scalar attributes, observe_and_pickup's
                              candidates (model name / id / x, y, z) and target index, the capture camera's settings
    Nothing the hdf5 holds changes (the head camera and its pictures are untouched; the extra camera only reads the
    scene). Unset -> exactly as before. MWAM_CAPTURE_EVERY N: every N-th frame (default 1)."""
    root = os.environ.get("MWAM_CAPTURE_DIR")
    if not root:
        return
    import importlib
    import numpy as np
    # setup_demo is defined by each task class (not Base_Task): patch the task's own class (12-28 15:48 fix)
    bt_cls = getattr(importlib.import_module(f"envs.{task}"), task)
    W, H = int(os.environ.get("MWAM_CAPTURE_W", "1280")), int(os.environ.get("MWAM_CAPTURE_H", "960"))
    every = max(1, int(os.environ.get("MWAM_CAPTURE_EVERY", "1")))
    target = os.environ.get("MWAM_CAPTURE_TARGET", "")
    orig_setup, orig_take = bt_cls.setup_demo, bt_cls._take_picture

    def save_png(path, img):
        try:
            from PIL import Image
            Image.fromarray(img).save(path)
        except ImportError:
            import cv2
            cv2.imwrite(path, img[..., ::-1])

    def setup_demo(self, *a, **kw):
        self._mwam_seed = kw.get("seed")
        self._mwam_cap, self._mwam_cap_err = None, False
        return orig_setup(self, *a, **kw)

    def take(self):
        orig_take(self)
        if not getattr(self, "save_data", False):
            return
        try:
            capture(self)
        except Exception as e:                       # noqa: BLE001 -- a capture problem never stops the replay
            if not getattr(self, "_mwam_cap_err", False):
                print(f"[gen] capture FAILED at frame {int(self.FRAME_IDX) - 1}: {type(e).__name__}: {e}", flush=True)
                self._mwam_cap_err = True

    def capture(self):
        idx = int(self.FRAME_IDX) - 1
        d = os.path.join(root, task, f"seed_{self._mwam_seed}" + (f"_t{target}" if target else ""))
        os.makedirs(d, exist_ok=True)
        head = self.cameras.static_camera_list[self.cameras.head_camera_id]
        if getattr(self, "_mwam_cap", None) is None:
            fovy = float(getattr(head, "fovy"))
            near, far = float(getattr(head, "near", 0.1)), float(getattr(head, "far", 100.0))
            self._mwam_cap = self.scene.add_camera(name="mwam_capture", width=W, height=H, fovy=fovy, near=near, far=far)
            self._mwam_cap.entity.set_pose(head.entity.get_pose())
            self.scene.update_render()               # 12-28 18:2x: a camera added after the last update_render
                                                     # renders blank grey until the next one (seen on every frame 0)
            info = {"seed": self._mwam_seed, "forced_target": target or None, "width": W, "height": H,
                    "fovy_deg": float(np.rad2deg(fovy)), "near": near, "far": far,
                    "head": {"width": int(getattr(head, "width", 0)), "height": int(getattr(head, "height", 0))},
                    "attrs": {k: v for k, v in vars(self).items()
                              if isinstance(v, (int, float, str, bool)) and not k.startswith("__") and len(str(v)) < 200}}
            objs = getattr(self, "object", None)
            if isinstance(objs, (list, tuple)) and objs:
                names = list(getattr(self, "object_modelnames", []) or [])
                ids = list(getattr(self, "object_ids", []) or [])
                info["candidates"] = [{"index": i, "model": names[i] if i < len(names) else None,
                                       "model_id": ids[i] if i < len(ids) else None,
                                       "xyz": [round(float(x), 4) for x in o.get_pose().p]} for i, o in enumerate(objs)]
                info["target_object_idx"] = getattr(self, "target_object_idx", None)
            json.dump(info, open(os.path.join(d, "setup.json"), "w"), indent=1, default=str)
        self._mwam_cap.entity.set_pose(head.entity.get_pose())
        wall = any(getattr(e, "name", "") == "wall" for e in self.scene.entities)
        with open(os.path.join(d, "frames.jsonl"), "w" if idx == 0 else "a") as f:
            f.write(json.dumps({"frame": idx, "wall": wall}) + "\n")
        if idx % every:
            return
        self._mwam_cap.take_picture()
        rgba = np.asarray(self._mwam_cap.get_picture("Color"))
        img = (np.clip(rgba[..., :3], 0, 1) * 255).round().astype(np.uint8) if rgba.dtype != np.uint8 else rgba[..., :3]
        save_png(os.path.join(d, f"{idx:05d}.png"), img)

    bt_cls.setup_demo, bt_cls._take_picture = setup_demo, take
    print(f"[gen] capture hook: {W}x{H} head-camera copy every {every} saved frame(s) -> {root}", flush=True)


def load_collect():
    sys.path.insert(0, os.getcwd())
    spec = importlib.util.spec_from_file_location("rmbench_collect_data", os.path.join(os.getcwd(), "scripts", "collect_data.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def install_target_hook(task, k):
    """11-27 card 25: see the module docstring. Only observe_and_pickup (its target draw is checked to be the only
    np.random.randint of load_actors whose argument is the number of candidates)."""
    if task != "observe_and_pickup":
        raise SystemExit("--target is for observe_and_pickup only")
    import numpy as np
    mod = importlib.import_module(f"envs.{task}")
    cls = getattr(mod, task)
    orig = cls.load_actors

    def load_actors(self, *a, **kw):
        real = np.random.randint
        state = {"done": False}
        self._mwam_target_missing, self._mwam_drawn_target = False, None

        def forced(*ra, **rk):
            v = real(*ra, **rk)                       # the benchmark's own draw: the random stream is unchanged
            if not state["done"] and len(ra) == 1 and not rk and int(ra[0]) == len(self.object):
                state["done"] = True
                self._mwam_drawn_target = int(v)
                if k < int(ra[0]):
                    return k
                self._mwam_target_missing = True
            return v
        np.random.randint = forced
        try:
            return orig(self, *a, **kw)
        finally:
            np.random.randint = real
    cls.load_actors = load_actors
    print(f"[gen] target hook: {task}.load_actors returns candidate {k} as the target (draw kept)", flush=True)


def note_target(save_path, env, seed, k, phase):
    rec = {"seed": int(seed), "forced": int(k), "drawn": getattr(env, "_mwam_drawn_target", None),
           "candidates": len(getattr(env, "object", []) or []), "target_object_idx": getattr(env, "target_object_idx", None),
           "missing": bool(getattr(env, "_mwam_target_missing", False)), "phase": phase}
    with open(os.path.join(save_path, "targets.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", required=True)
    ap.add_argument("--config", default="demo_clean")
    ap.add_argument("--start-seed", type=int, default=None)
    ap.add_argument("--seeds", type=int, nargs="*", default=None)
    ap.add_argument("--episodes", type=int, default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--target", type=int, default=None, help="11-27 card 25: force candidate K as the target")
    ap.add_argument("--press-quota", type=int, default=0, help="12-01 card 40: seeds per (N1, N2) pair (press_button)")
    ap.add_argument("--press-probe", action="store_true", help="12-01 card 40: one seed per N1 in 1-8 (probe scenes)")
    ap.add_argument("--max-tries", type=int, default=0, help="12-01: at most this many seeds tried in phase 1 (0 = no cap)")
    args = ap.parse_args()
    press = bool(args.press_quota) or bool(args.press_probe)
    if press and args.task != "press_button":
        raise SystemExit("--press-quota / --press-probe are for press_button only")
    if (args.start_seed is None) == (args.seeds is None):
        raise SystemExit("give exactly one of --start-seed / --seeds")
    cd = load_collect()
    if args.target is not None:
        install_target_hook(args.task, int(args.target))
    install_capture_hook(args.task)                  # 12-28: off unless MWAM_CAPTURE_DIR is set
    want = len(args.seeds) if args.seeds is not None else int(args.episodes or 0)
    if args.press_quota:
        want = 45 * int(args.press_quota)
    elif args.press_probe:
        want = 8
    UnStableError = getattr(cd, "UnStableError", Exception)

    def run_seeds(TASK_ENV, a):
        a["save_path"] = os.path.join(args.out, a["task_config"], str(a["task_name"]),
                                      os.path.basename(a["save_path"]))
        a["episode_num"] = want
        os.makedirs(a["save_path"], exist_ok=True)
        meta = {"task": a["task_name"], "config": a["task_config"], "start_seed": args.start_seed, "seeds": args.seeds,
                "episodes": want, "cwd": os.getcwd(), "started": time.strftime("%F %T"), "target": args.target}
        print(f"[gen] {json.dumps(meta)}", flush=True)
        seed_file = os.path.join(a["save_path"], "seed.txt")
        seed_list = []
        if os.path.exists(seed_file):
            seed_list = [int(x) for x in open(seed_file).read().split()]
        queue = list(args.seeds) if args.seeds is not None else None
        epid = (max(seed_list) + 1 if seed_list else args.start_seed) if queue is None else None
        tried = 0
        a["need_plan"] = True
        cards_file = os.path.join(a["save_path"], "cards.jsonl")
        pair_of = {}
        if press and os.path.exists(cards_file):
            for x in map(json.loads, open(cards_file).read().splitlines()):
                if x.get("status") == "kept":
                    pair_of[int(x["seed"])] = (int(x["n1"]), int(x["n2"]))

        def key(n1, n2):
            return n1 if args.press_probe else (n1, n2)

        def full(n1, n2):
            if args.press_probe and not 1 <= n1 <= 8:
                return True
            have = sum(1 for sd in seed_list if sd in pair_of and key(*pair_of[sd]) == key(n1, n2))
            return have >= (1 if args.press_probe else int(args.press_quota))

        def note_card(seed, n1, n2, status):
            with open(cards_file, "a") as f:
                f.write(json.dumps({"seed": int(seed), "n1": int(n1), "n2": int(n2), "status": status}) + "\n")
        # ---- phase 1: seeds whose expert succeeds (collect_data.run, seed loop changed only)
        while len(seed_list) < want:
            if args.max_tries and tried >= int(args.max_tries):
                print(f"[gen] max tries {args.max_tries} reached with {len(seed_list)} of {want}", flush=True)
                break
            if queue is not None:
                if not queue:
                    break
                epid = queue.pop(0)
                if epid in seed_list:
                    continue
            suc_num = len(seed_list)
            tried += 1
            try:
                TASK_ENV.setup_demo(now_ep_num=suc_num, seed=epid, **a)
                if args.target is not None:
                    note_target(a["save_path"], TASK_ENV, epid, args.target, "plan")
                    if getattr(TASK_ENV, "_mwam_target_missing", False):
                        print(f"[gen] seed {epid}: only {len(TASK_ENV.object)} candidates, target {args.target} "
                              f"impossible: skipped", flush=True)
                        TASK_ENV.close_env()
                        if queue is None:
                            epid += 1
                        continue
                if press:
                    n1, n2 = int(TASK_ENV.card_id_1), int(TASK_ENV.card_id_2)
                    if full(n1, n2):
                        note_card(epid, n1, n2, "skipped")
                        TASK_ENV.close_env()
                        if queue is None:
                            epid += 1
                        continue
                TASK_ENV.play_once()
                if TASK_ENV.plan_success and TASK_ENV.check_success():
                    print(f"[gen] seed {epid}: expert success -> episode {suc_num}", flush=True)
                    seed_list.append(epid)
                    TASK_ENV.save_traj_data(suc_num)
                    if press:
                        pair_of[epid] = (n1, n2)
                        note_card(epid, n1, n2, "kept")
                else:
                    print(f"[gen] seed {epid}: expert failed", flush=True)
                    if press:
                        note_card(epid, n1, n2, "expert failed")
                TASK_ENV.close_env()
            except UnStableError as e:
                print(f"[gen] seed {epid}: unstable ({e})", flush=True)
                TASK_ENV.close_env()
                time.sleep(0.3)
            except Exception as e:                                           # noqa: BLE001 (as the original)
                print(f"[gen] seed {epid}: error ({type(e).__name__}: {e})", flush=True)
                TASK_ENV.close_env()
                time.sleep(1)
            if queue is None:
                epid += 1
            with open(seed_file, "w") as f:
                f.write(" ".join(str(s) for s in seed_list) + " ")
        print(f"[gen] phase 1: {len(seed_list)} expert-successful seeds after {tried} tries", flush=True)
        # ---- phase 2: the original data collection (replay, save the official hdf5)
        a["need_plan"], a["render_freq"], a["save_data"] = False, 0, True
        clear_cache_freq = a["clear_cache_freq"]
        st = 0
        while os.path.exists(os.path.join(a["save_path"], "data", f"episode_{st:07d}.hdf5")):
            st += 1
        lang = os.path.join(a["save_path"], "language_annotation.json")
        for k in range(st, len(seed_list)):
            TASK_ENV.setup_demo(now_ep_num=k, seed=seed_list[k], **a)
            if args.target is not None:
                note_target(a["save_path"], TASK_ENV, seed_list[k], args.target, "save")
            traj = TASK_ENV.load_tran_data(k)
            a["left_joint_path"], a["right_joint_path"] = traj["left_joint_path"], traj["right_joint_path"]
            TASK_ENV.set_path_lst(a)
            info_path = os.path.join(a["save_path"], "scene_info.json")
            db = json.load(open(info_path)) if os.path.exists(info_path) else {}
            info = TASK_ENV.play_once()
            db[f"episode_{k}"] = info
            json.dump(db, open(info_path, "w"), ensure_ascii=False, indent=4)
            ldb = json.load(open(lang)) if os.path.exists(lang) else {}
            ldb[f"episode_{k}"] = TASK_ENV.language_annotation
            json.dump(ldb, open(lang, "w"), ensure_ascii=False, indent=4)
            desc = cd.build_episode_instructions(a, info, k)
            TASK_ENV.close_env(clear_cache=((k + 1) % clear_cache_freq == 0))
            TASK_ENV.merge_pkl_to_hdf5_video(instructions=desc["seen"])
            TASK_ENV.remove_data_cache()
            ok = TASK_ENV.check_success()
            print(f"[gen] episode {k} (seed {seed_list[k]}) saved; check_success {ok}", flush=True)
            if not ok:
                raise SystemExit("Collect Error (the replay did not succeed), as the original's assert")
        meta.update(finished=time.strftime("%F %T"), seeds_ok=seed_list, tries=tried)
        json.dump(meta, open(os.path.join(a["save_path"], "GEN.json"), "w"), indent=1)
        print(f"[gen] done: {len(seed_list)} episodes in {a['save_path']}", flush=True)

    cd.run = run_seeds
    import torch.multiprocessing as mp
    mp.set_start_method("spawn", force=True)
    cd.main(args.task, args.config)


if __name__ == "__main__":
    main()
