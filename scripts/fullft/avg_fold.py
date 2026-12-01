#!/usr/bin/env python3
"""Plan v23 card 38 side process (12-01, Opus): uniform weight averages over the tail of one training, without
changing the trainer. Registered (h100_queue.txt above rearr_pw_h100_wa19): export_avg10 = the mean of the weights at
e21..e30, export_avg3 = e28..e30; raw export_e30 kept; e21..e29 deleted once folded.
  fold   --run-dir D --epoch K   add export_eK.pt (bf16 weights) to the running sums in fp32 (CPU):
                                 D/AVG10_SUM.pt for K in 21..30, D/AVG3_SUM.pt for K in 28..30. Each sum file holds
                                 {"sum": {key: fp32 tensor}, "epochs": [...]}, written atomically, so a crash never
                                 counts an epoch twice (the epoch list travels with the sum). A K already in a file's
                                 list is skipped there.
  folded --run-dir D --epoch K   exit 0 iff K is in every sum it belongs to (the caller deletes export_eK.pt only then)
  finish --run-dir D             if AVG10 holds exactly 21..30 and AVG3 exactly 28..30: export_avg10.pt /
                                 export_avg3.pt = {"weights": (sum / n) -> bf16, the rest of export_e30.pt, state +
                                 {"averaged": {"epochs", "count", ...}}}; key set, shapes and dtypes must equal
                                 export_e30.pt's (strict-load precondition; the A40 smoke loads it strictly).
                                 A wrong count -> AVG_INVALID.json, no averaged file ("never silently 9").
  The sums are processed one at a time (peak RAM about one fp32 copy of the weights, ~24 GB for FastWAM, plus the
  memory-mapped export). Exits 3 when MemAvailable is below --min-free-gb (the caller retries later).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import torch

TAIL10 = list(range(21, 31))
TAIL3 = [28, 29, 30]
SUMS = {"AVG10_SUM.pt": TAIL10, "AVG3_SUM.pt": TAIL3}


def mem_available_gb():
    try:
        for ln in open("/proc/meminfo"):
            if ln.startswith("MemAvailable:"):
                return int(ln.split()[1]) / 2 ** 20
    except OSError:
        pass
    return float("inf")


def atomic_save(obj, path: Path):
    tmp = path.with_name(path.name + ".partial")
    torch.save(obj, tmp)
    os.replace(tmp, path)


def load_epochs(p: Path):
    if not p.exists():
        return []
    return list(torch.load(p, map_location="cpu", weights_only=False, mmap=True)["epochs"])


def fold(d: Path, k: int):
    src = d / f"export_e{k}.pt"
    w = torch.load(src, map_location="cpu", weights_only=False, mmap=True)["weights"]
    for name, epochs in SUMS.items():
        if k not in epochs:
            continue
        p = d / name
        cur = torch.load(p, map_location="cpu", weights_only=False, mmap=True) if p.exists() else {"sum": None, "epochs": []}
        if k in cur["epochs"]:
            print(f"[avg] {name}: e{k} already folded")
            continue
        if cur["sum"] is None:
            new = {key: v.to(torch.float32).clone() for key, v in w.items()}
        else:
            if set(cur["sum"]) != set(w):
                raise SystemExit(f"[avg] {name}: key set of export_e{k}.pt differs from the sum's")
            new = {key: cur["sum"][key].to(torch.float32) + w[key].to(torch.float32) for key in w}
        atomic_save({"sum": new, "epochs": sorted(cur["epochs"] + [k])}, p)
        del new, cur
        print(f"[avg] {name}: e{k} folded -> epochs {load_epochs(p)}")


def folded(d: Path, k: int) -> bool:
    return all(k in load_epochs(d / name) for name, ep in SUMS.items() if k in ep)


def finish(d: Path):
    ref = torch.load(d / "export_e30.pt", map_location="cpu", weights_only=False, mmap=True)
    bad = {}
    for name, want in SUMS.items():
        got = load_epochs(d / name)
        if got != want:
            bad[name] = {"epochs": got, "want": want}
    if bad:
        (d / "AVG_INVALID.json").write_text(json.dumps({"why": "a sum does not hold exactly its epochs; no averaged "
                                                               "file is written (plan v23 automation item 8)", **bad}, indent=1))
        print(f"[avg] INVALID: {bad}")
        return 1
    for name, tag in (("AVG10_SUM.pt", "avg10"), ("AVG3_SUM.pt", "avg3")):
        s = torch.load(d / name, map_location="cpu", weights_only=False, mmap=True)
        n = len(s["epochs"])
        weights = {key: (v / n).to(torch.bfloat16) for key, v in s["sum"].items()}
        rw = ref["weights"]
        if set(weights) != set(rw) or any(weights[x].shape != rw[x].shape or weights[x].dtype != rw[x].dtype for x in rw):
            raise SystemExit(f"[avg] {tag}: keys / shapes / dtypes differ from export_e30.pt")
        state = dict(ref.get("state") or {})
        state["averaged"] = {"epochs": s["epochs"], "count": n, "how": "uniform mean, fp32 sums of the bf16 exports, "
                             "divided by count, cast to bf16 (scripts/fullft/avg_fold.py)"}
        out = {k: v for k, v in ref.items() if k not in ("weights", "state")}
        out.update(weights=weights, state=state)
        atomic_save(out, d / f"export_{tag}.pt")
        (d / f"AVG_{tag.upper()}.json").write_text(json.dumps({"epochs": s["epochs"], "count": n,
                                                               "keys": len(weights)}) + "\n")
        print(f"[avg] export_{tag}.pt written (epochs {s['epochs']}, count {n}, {len(weights)} tensors)")
        del weights, s
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("fold", "folded", "finish"))
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--epoch", type=int)
    ap.add_argument("--min-free-gb", type=float, default=40.0)
    a = ap.parse_args()
    d = Path(a.run_dir)
    if a.cmd == "folded":
        return 0 if folded(d, a.epoch) else 1
    if mem_available_gb() < a.min_free_gb:
        print(f"[avg] MemAvailable {mem_available_gb():.0f} GB < {a.min_free_gb:.0f}: later")
        return 3
    if a.cmd == "fold":
        if a.epoch not in TAIL10:
            raise SystemExit("epoch must be 21..30")
        fold(d, a.epoch)
        return 0
    return finish(d)


if __name__ == "__main__":
    sys.exit(main())
