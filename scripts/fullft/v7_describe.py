"""v7 figure request (12-28, Opus): describe the replays v7_shots.sh captured, and make small previews to choose frames.

For every capture folder outputs/memory_v2/v7shots/capture/<task>/seed_<seed>[_t<K>]/ (gen_demos.py's capture hook):
  * the replay's own hdf5 (outputs/memory_v2/v7shots/gen/<task>[_t<K>]/demo_clean/<task>/aloha_agilex/data, found by
    seed.txt), its events (fullft.events.detect, rule A) and decision_count.count -- every event with its frame
  * for an official pick: the official hdf5 of the same seed (V7_PICK.json) next to the replay: lengths and the largest
    absolute difference of joint_action/vector (the replay is the official demo iff the lengths match and the
    difference is ~0)
  * wall: the first frame whose scene holds an entity named 'wall' (frames.jsonl); candidates and target (setup.json)
  * previews: 320 x 240 JPEG of frame 0, every event frame, the last frame and every 10 % of the episode ->
    outputs/memory_v2/v7shots/preview/<task>/<folder>/f<frame>.jpg (only to choose; the figures use the full PNGs)
  -> outputs/fullft/V7_SHOTS.json and outputs/memory_v2/v7shots/preview/V7_SHOTS.json
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
R = Path("/workspace/FastWAM-memory2")
F = R / "outputs/fullft"
V = Path(os.environ.get("V7_DIR", str(R / "outputs/memory_v2/v7shots")))


def joint(path):
    import h5py
    with h5py.File(path, "r") as f:
        return np.asarray(f["joint_action/vector"], dtype=np.float64) if "joint_action/vector" in f else None


def preview(src, dst):
    try:
        from PIL import Image
        im = Image.open(src).convert("RGB")
        im.thumbnail((320, 240))
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, quality=85)
    except Exception as e:                           # noqa: BLE001
        print(f"  preview {src.name}: {type(e).__name__}: {e}")


def main():
    import decision_count as dc
    import events_stats as es
    from fastwam.fullft.events import EventRule, detect
    pick = json.loads((F / "V7_PICK.json").read_text()) if (F / "V7_PICK.json").exists() else {"picks": []}
    official = {(p["task"], int(p["seed"])): p["official"] for p in pick.get("picks", []) if p.get("seed") is not None}
    rows = []
    for cap in sorted((V / "capture").glob("*/seed_*")):
        task = cap.parent.name
        name = cap.name
        seed = int(name.split("_")[1])
        target = int(name.split("_t")[1]) if "_t" in name else None
        gen = V / "gen" / (task + (f"_t{target}" if target is not None else "")) / "demo_clean" / task / "aloha_agilex"
        seeds = [int(x) for x in (gen / "seed.txt").read_text().split()] if (gen / "seed.txt").exists() else []
        h5 = gen / "data" / f"episode_{seeds.index(seed):07d}.hdf5" if seed in seeds else None
        row = {"task": task, "folder": name, "seed": seed, "target": target, "pngs": len(list(cap.glob("*.png")))}
        setup = json.loads((cap / "setup.json").read_text()) if (cap / "setup.json").exists() else {}
        row["candidates"] = setup.get("candidates")
        row["target_object_idx"] = setup.get("target_object_idx")
        row["fovy_deg"], row["size"] = setup.get("fovy_deg"), [setup.get("width"), setup.get("height")]
        attrs = setup.get("attrs") or {}
        row["attrs"] = {k: v for k, v in attrs.items() if any(w in k.lower() for w in ("card", "num", "count", "try", "idx", "seed"))}
        fr = [json.loads(x) for x in (cap / "frames.jsonl").read_text().splitlines() if x.strip()] if (cap / "frames.jsonl").exists() else []
        row["frames_logged"] = len(fr)
        row["wall_first_frame"] = next((x["frame"] for x in fr if x.get("wall")), None)
        evs = []
        if h5 is not None and h5.exists():
            g, pos = es.read_demo(h5)
            evs = detect(g, pos, EventRule())
            d, raw = dc.count(task, evs)
            row.update(replay_hdf5=str(h5), replay_frames=int(len(g)), d=d, raw=raw,
                       events=[{"kind": e["kind"], "arm": int(e["arm"]), "frame": int(e["frame"])} for e in evs])
            off = official.get((task, seed))
            if off and Path(off).exists():
                a, b = joint(off), joint(h5)
                if a is not None and b is not None:
                    n = min(len(a), len(b))
                    row["match_official"] = {"official": off, "len_official": int(len(a)), "len_replay": int(len(b)),
                                             "max_abs_diff_joint": float(np.abs(a[:n] - b[:n]).max()) if n else None}
        else:
            row["replay_hdf5"] = None
        pngs = sorted(cap.glob("*.png"))
        if pngs:
            last = int(pngs[-1].stem)
            want = {0, last} | {int(e["frame"]) for e in evs} | {round(last * q / 10) for q in range(1, 10)}
            if row["wall_first_frame"] is not None:
                want |= {max(0, row["wall_first_frame"] - 1), row["wall_first_frame"]}
            for k in sorted(want):
                p = cap / f"{k:05d}.png"
                if p.exists():
                    preview(p, V / "preview" / task / name / f"f{k:05d}.jpg")
        rows.append(row)
        print(f"{task} {name}: pngs {row['pngs']}, replay frames {row.get('replay_frames')}, d {row.get('d')}, "
              f"match {row.get('match_official', {}).get('max_abs_diff_joint')}, wall {row['wall_first_frame']}, "
              f"target {row['target_object_idx']}", flush=True)
    out = {"run": "v7 screenshots: replays described", "episodes": rows}
    (F / ("V7_SHOTS.json" if V.name == "v7shots" else f"V7_SHOTS_{V.name}.json")).write_text(json.dumps(out, indent=1) + "\n")
    (V / "preview").mkdir(parents=True, exist_ok=True)
    (V / "preview" / "V7_SHOTS.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"written outputs/fullft/V7_SHOTS.json ({len(rows)} episodes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
