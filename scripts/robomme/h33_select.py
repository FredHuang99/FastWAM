"""H-33: choose the dagger model's (†, robomme16_dagger) checkpoint on the RoboMME VALIDATION set. 12-22 03:xx (Opus),
written before any validation number of † exists (the run starts ~12-22 04:00 on the new H200).

Registered (scripts/gaas/gaas_queue.txt, the robomme16_dagger block; H24_ROBOMME16_REGISTERED.md section 1): "per epoch
the validation set (one seed, 7) + the H-29 probes; the epoch with the best validation mean is chosen ..., then the test
set with seeds 7 / 42 / 0 (H-24)". A comparison on the validation set uses one machine: the A40 (the 8-GPU 5090 failed
acceptance 3(c) on 12-21, so every RoboMME number that decides anything comes from the A40).

How it is read (written now):
  - rows: the A40 runs robomme16_dagger_e<k>_<Task>_val_s7 (export e<k> = the end of epoch k, k = 1..4; inference seed
    7; the lite root; default evaluation settings), digested to ROBOMME_D_robomme16_dagger_e<k>_<Task>_val_s7.json;
  - an epoch counts only when all 16 tasks have 50 rows; its validation mean = the mean over the 16 tasks of
    (successes / 50); an episode that ended in an error (IK failure or any other) counts as a failure (D-1221-1);
  - chosen = the epoch with the highest validation mean; a tie (equal to 1e-9) goes to the EARLIER epoch (fewer updates);
  - the evaluation settings (steps, executed actions per decision) stay the defaults here; choosing them on the
    validation set is the separate sensitivity step (H24_ROBOMME16_REGISTERED.md section 4), done on the chosen epoch.
The validation numbers are described only (section 7); only the choice is used.

  python3 scripts/robomme/h33_select.py --digests outputs/fullft --out outputs/fullft/H33_DAGGER_CHOSEN.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

TASKS = ["BinFill", "PickXtimes", "SwingXtimes", "StopCube", "VideoUnmask", "VideoUnmaskSwap", "ButtonUnmask",
         "ButtonUnmaskSwap", "PickHighlight", "VideoRepick", "VideoPlaceButton", "VideoPlaceOrder", "MoveCube",
         "InsertPeg", "PatternLock", "RouteStick"]
EPOCHS = [1, 2, 3, 4]
N = 50


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--digests", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="robomme16_dagger")
    a = ap.parse_args()
    D = Path(a.digests)
    epochs = {}
    for k in EPOCHS:
        per, why = {}, []
        for t in TASKS:
            f = D / f"ROBOMME_D_{a.run}_e{k}_{t}_val_s7.json"
            if not f.is_file():
                why.append(f"{t}: no digest")
                continue
            rows = json.loads(f.read_text())["rows"]
            if len(rows) != N:
                why.append(f"{t}: {len(rows)} rows, not {N}")
                continue
            per[t] = sum(1 for r in rows if r.get("success") and r.get("status") != "error") / N
        ok = len(per) == len(TASKS) and not why
        epochs[f"e{k}"] = {"complete": ok, "why_not": why, "per_task": per,
                           "mean": (sum(per.values()) / len(TASKS)) if ok else None}
    full = [(k, v["mean"]) for k, v in epochs.items() if v["complete"]]
    if not full:
        out = {"chosen": None, "why": "no epoch with all 16 tasks x 50 rows", "epochs": epochs}
        Path(a.out).write_text(json.dumps(out, indent=1))
        print(json.dumps({"chosen": None}))
        return 1
    best = max(m for _, m in full)
    tag = next(k for k, m in sorted(full, key=lambda x: int(x[0][1:])) if abs(m - best) <= 1e-9)
    out = {"chosen": tag, "tag": tag, "mean": best, "rule": "best validation mean over 16 tasks, seed 7, A40; tie -> earlier",
           "epochs": epochs}
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps({"chosen": tag, "means": {k: (round(v["mean"], 4) if v["mean"] is not None else None) for k, v in epochs.items()}}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
