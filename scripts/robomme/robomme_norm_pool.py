"""12-18 01:0x (Opus): ONE normaliser for the 16-task RoboMME model (†), written before any of its statistics exist.
The rule card 54 set (12-14, robomme_norm.py --stats-from): every root -- official and generated -- is normalised with
the OFFICIAL data's statistics, and the A40's evaluation de-normalises with that same file. With 16 official roots
(dense_robomme_off_<Task>_v1, one per task, 100 demos each, train split = every episode but k % 10 == 9) the official
statistics are their train splits taken together. The normaliser is the LIBERO base's min/max -> [-1, 1] per
dimension, so pooling is exact: min = the smallest of the roots' minima, max = the largest of their maxima (frames
summed); scale / offset from robomme_norm.scale_offset. Mean / std / quantiles are not pooled (the normaliser does not
use them; each root keeps its own in its NORM_STATS.json).
Input: each official root's NORM_STATS.json from  robomme_norm.py --root <root> --stats-only  (own train split; the
angle-wrap check). Refuses (exit 1, nothing written) when a root is missing, reports angle wraps, was itself made with
--stats-from, or has another mode. Output OUT (NORM_STATS.json format: mode, stats{proprio, actions}{min, max, frames,
scale, offset}, sha256 computed as robomme_norm.py does), so that
  robomme_norm.py --root <any root> --stats-from OUT
applies it (it re-checks the sha256). Also lists, per dimension, which task set the min and the max (a reading).
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_norm_pool.py --roots R1 ... R16 --out FILE
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import torch

_spec = importlib.util.spec_from_file_location("robomme_norm", Path(__file__).with_name("robomme_norm.py"))
norm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(norm)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--roots", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    reps, problems = {}, []
    for r in map(Path, a.roots):
        f = r / "NORM_STATS.json"
        if not f.exists():
            problems.append(f"{r.name}: no NORM_STATS.json (run robomme_norm.py --stats-only first)")
            continue
        rep = json.loads(f.read_text())
        if rep.get("borrowed_from"):
            problems.append(f"{r.name}: its NORM_STATS.json borrows statistics ({rep['borrowed_from']}); need its own")
        if rep.get("angle_wrap_episodes"):
            problems.append(f"{r.name}: angle wraps in {rep['angle_wrap_episodes']} episode-keys "
                            f"(first {rep.get('angle_wraps', [])[:2]})")
        reps[r.name] = rep
    modes = {rep["mode"] for rep in reps.values()}
    if len(modes) > 1:
        problems.append(f"different modes: {sorted(modes)}")
    if problems:
        for p in problems:
            print(f"[pool] STOP: {p}", flush=True)
        return 1
    stats, setby = {}, {}
    for k in ("proprio", "actions"):
        lo = torch.stack([torch.tensor(rep["stats"][k]["min"]) for rep in reps.values()])
        hi = torch.stack([torch.tensor(rep["stats"][k]["max"]) for rep in reps.values()])
        names = list(reps)
        mn, imn = lo.min(0)
        mx, imx = hi.max(0)
        scale, offset = norm.scale_offset(mn, mx)
        stats[k] = {"min": mn.tolist(), "max": mx.tolist(),
                    "frames": int(sum(rep["stats"][k]["frames"] for rep in reps.values())),
                    "scale": scale.tolist(), "offset": offset.tolist()}
        setby[k] = {"min": [names[i] for i in imn.tolist()], "max": [names[i] for i in imx.tolist()]}
    body = {"mode": next(iter(modes)), "stats": stats}
    sha = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    out = {**body, "sha256": sha, "pooled_from": {n: {"sha256": rep["sha256"], "train_episodes": rep["train_episodes"]}
                                                  for n, rep in reps.items()},
           "set_by": setby, "rule": "card 54 extended (Status 14.94): official train splits pooled, min/max per dimension"}
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    for k in ("proprio", "actions"):
        print(f"[pool] {k}: min {[round(v, 3) for v in stats[k]['min']]} max {[round(v, 3) for v in stats[k]['max']]} "
              f"({stats[k]['frames']} train frames)", flush=True)
    print(f"[pool] DONE: {len(reps)} roots -> {a.out} (sha256 {sha[:16]})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
