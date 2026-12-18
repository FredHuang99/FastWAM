"""12-19 (Opus) read-only checks for RoboMME (FableAnswer v34 section 7 items 2 and 5; section 8), CPU only.
  offbyone  (FableAnswer 1.9 / 7.2) the frame convention of OUR generated data against the official training data, on
            the conversions (<convert>/RECORDS.json + npz): PickHighlight's highlight should start at row 10 in the
            official data and at row 11 in ours; VideoUnmask's box should be off at rows 0-31 in the official data
            and at rows 1-32 in ours (row 0 = the box still on). Same pixel rules as the audit (robomme_audit16.py
            pixel_score), threshold 40 px per 256 x 256 frame scaled by area, a window = the first run of >= 5 rows.
              python robomme_checks_1219.py offbyone --official V/convert_v4 --gen V/gen16/convert_v4 --out X.json
  tokens    the instruction's T5 token count of every official dense episode (text_valid of encodings.pt): the
            record's tokens sit on the text context's padding positions (128 in all), so instruction + record <= 128
            (FableAnswer 4; the user's 12-19 decision 2: 64 entries on RoboMME)
              python robomme_checks_1219.py tokens --dense V/dense --out X.json      (needs torch)
  a2ref     the reference for A2 (FableAnswer 7.5): the nine tasks with a conditioning demonstration, episodes 0-9 of
            the official training HDF5: seed, difficulty, goal, and per demonstration row the end-effector xyz and the
            finger width (4 decimals), plus the first 5 executed rows
              python robomme_checks_1219.py a2ref --data V/data --out X.json           (needs h5py)
"""
from __future__ import annotations

import argparse
import base64
import zlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DEMO9 = ["VideoUnmask", "VideoUnmaskSwap", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]


def pixel_score(img, white):
    img = np.asarray(img)
    if white:
        return int(np.all(img > 220, axis=-1).sum())
    r, g, b = img[..., 0].astype(np.int16), img[..., 1].astype(np.int16), img[..., 2].astype(np.int16)
    red = (r > 150) & (g < 90) & (b < 90)
    green = (g > 150) & (r < 90) & (b < 90)
    blue = (b > 150) & (r < 90) & (g < 90)
    return int((red | green | blue).sum())


def first_run(exc, thr, min_run=5):
    start, n = None, 0
    for i, v in enumerate(exc >= thr):
        if v:
            start = i if start is None else start
            n += 1
        else:
            if start is not None and n >= min_run:
                return [start, i - 1]
            start, n = None, 0
    return [start, len(exc) - 1] if start is not None and n >= min_run else None


def windows(convert_root: Path, task: str, k: int):
    root = convert_root / task
    recs = [r for r in json.loads((root / "RECORDS.json").read_text()) if r["task"] == task]
    recs.sort(key=lambda r: r["episode_id"])
    out = []
    for r in recs:
        if len(out) >= k:
            break
        if not (root / r["file"]).exists():
            continue
        z = np.load(root / r["file"])
        imgs = z["front_rgb"]
        white = task == "PickHighlight"
        sc = np.array([pixel_score(im, white) for im in imgs], dtype=np.float64)
        thr = 40.0 * imgs.shape[1] * imgs.shape[2] / (256 * 256)
        lo, hi = (0, 3) if white else (36, 44)
        base = float(np.median(sc[lo:hi]))
        demo = z["is_video_demo"] if "is_video_demo" in z.files else None
        out.append({"episode": r["episode_id"], "rows": int(len(sc)), "size": list(imgs.shape[1:3]),
                    "demo_rows": None if demo is None else int(np.asarray(demo).sum()),
                    "window": first_run(sc - base, thr), "excess_rows_0_3": [int(x - base) for x in sc[:4]],
                    "excess_rows_30_34": [int(x - base) for x in sc[30:35]]})
    return out


def offbyone(a):
    res = {"what": "frame convention: official vs generated (FableAnswer 1.9)", "at": time.strftime("%F %T")}
    for task, want_off, want_gen in (("PickHighlight", 10, 11), ("VideoUnmask", [0, 31], [1, 32])):
        o = windows(Path(a.official), task, a.k)
        g = windows(Path(a.gen), task, a.k)
        if task == "PickHighlight":
            ok_o = all(w["window"] and w["window"][0] == want_off for w in o)
            ok_g = all(w["window"] and w["window"][0] == want_gen for w in g)
        else:
            ok_o = all(w["window"] == want_off for w in o)
            ok_g = all(w["window"] == want_gen for w in g)
        res[task] = {"official": o, "generated": g, "official_as_expected": bool(ok_o), "generated_as_expected": bool(ok_g),
                     "expected": {"official": want_off, "generated": want_gen}}
        print(f"[checks] offbyone {task}: official {[w['window'] for w in o]} (expected {want_off}: {ok_o}); "
              f"generated {[w['window'] for w in g]} (expected {want_gen}: {ok_g})", flush=True)
    res["verdict"] = ("ONE ROW: shift the generated data's frames by +1 when assembling samples"
                      if all(res[t]["official_as_expected"] and res[t]["generated_as_expected"] for t in ("PickHighlight", "VideoUnmask"))
                      else "NOT AS EXPECTED: see the windows")
    print(f"[checks] offbyone verdict: {res['verdict']}", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=0))
    return 0


def tokens(a):
    import torch
    res = {"what": "instruction T5 tokens per official dense episode (text context 128)", "at": time.strftime("%F %T"), "tasks": {}}
    for root in sorted(Path(a.dense).glob("dense_robomme_off_*_v1")):
        recs = json.loads((root / "RECORDS.json").read_text())
        n = []
        goals = {}
        for r in recs:
            f = root / "cache" / r["episode_id"].replace("/", "_") / "encodings.pt"
            if not f.exists():
                continue
            e = torch.load(f, map_location="cpu", weights_only=True, mmap=True)
            k = int(torch.as_tensor(e["text_valid"]).bool().sum())
            n.append(k)
            goals[k] = r.get("goal", goals.get(k))
        task = root.name[len("dense_robomme_off_"):-len("_v1")]
        if n:
            res["tasks"][task] = {"episodes": len(n), "min": min(n), "max": max(n), "free_positions_min": 128 - max(n)}
            print(f"[checks] tokens {task:17s} episodes {len(n):4d} tokens {min(n)}-{max(n)}  free >= {128 - max(n)}", flush=True)
    worst = max((v["max"] for v in res["tasks"].values()), default=None)
    res["max_tokens"] = worst
    print(f"[checks] tokens: longest instruction {worst} tokens -> at least {None if worst is None else 128 - worst} free positions", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=0))
    return 0


def a2ref(a):
    import h5py
    sys.path.insert(0, str(HERE))
    import robomme_audit16 as au                                      # the audit's loader (rows with eef / gripper)
    res = {"what": "A2 reference: official demonstration rows, episodes 0-9 of the nine demo tasks", "at": time.strftime("%F %T"), "tasks": {}}
    for task in DEMO9:
        path = Path(a.data) / f"record_dataset_{task}.h5"
        eps = []
        if not path.exists():
            print(f"[checks] a2ref {task}: missing {path}", flush=True)
            continue
        with h5py.File(path, "r") as f:
            names = sorted((k for k in f.keys() if k.startswith("episode_")), key=lambda k: int(k.split("_")[1]))
            for name in names[:a.k]:
                E = au.load_episode(f[name], False, False)
                sh = np.where(E["shown"])[0]
                dn = np.where(~E["shown"])[0][:5]
                rows = lambda idx: [[round(float(v), 4) for v in E["xyz"][i]] + [round(float(E["width"][i]), 4)] for i in idx]
                one = {"episode": name, "seed": E["seed"], "difficulty": E["difficulty"], "goal": E["goal"],
                       "shown_rows": int(len(sh)), "first_done_row": int(dn[0]) if len(dn) else None}
                if getattr(a, "exact", False):
                    # 12-19 04:5x: the first reference rounded to 0.1 mm; the A2 run then differed mostly by adjacent
                    # events swapping order -- what a rounding can do to a threshold crossing. The rows as read, float64
                    # bytes, zlib + base64 (decoded by robomme_a2.py).
                    pack = lambda idx: base64.b64encode(zlib.compress(np.ascontiguousarray(
                        np.column_stack([E["xyz"][idx], E["width"][idx]]), np.float64).tobytes(), 9)).decode()
                    one.update(shown_z=pack(sh), done_first5_z=pack(dn), dtype_xyz=str(np.asarray(E["xyz"]).dtype))
                else:
                    one.update(shown=rows(sh), done_first5=rows(dn))
                eps.append(one)
        res["tasks"][task] = eps
        print(f"[checks] a2ref {task:17s} episodes {len(eps)} shown rows {[e['shown_rows'] for e in eps]}", flush=True)
    Path(a.out).write_text(json.dumps(res, separators=(",", ":")))
    print(f"[checks] a2ref -> {a.out} ({Path(a.out).stat().st_size / 1e6:.2f} MB)", flush=True)
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("offbyone"); p.add_argument("--official", required=True); p.add_argument("--gen", required=True)
    p.add_argument("--out", required=True); p.add_argument("--k", type=int, default=5)
    p = sub.add_parser("tokens"); p.add_argument("--dense", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("a2ref"); p.add_argument("--data", required=True); p.add_argument("--out", required=True)
    p.add_argument("--exact", action="store_true", help="12-19: the rows unrounded (float64, zlib + base64)")
    p.add_argument("--k", type=int, default=10)
    a = ap.parse_args()
    return {"offbyone": offbyone, "tokens": tokens, "a2ref": a2ref}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
