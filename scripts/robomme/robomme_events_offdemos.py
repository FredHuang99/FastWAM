"""RoboMME R2 check 30, the demos off the common offset (12-02 18:33, Opus; DESCRIBED only, after the check's count).
Check 30 (robomme_events.check30, written before any count) read PickXtimes and BinFill closes - N = +1 in 94 / 100
demos each, 6 each at +2 -> 'matches' False (the line was >= 95 %). This report says what the extra close is, so the user
can decide; it changes no reading. For every demo of the two tasks (the same events: robomme_events.episode_events, V3C):
  each arm-0 close: its frame, the end-effector z at the close, the highest z between the close and the next open
  (lift = that minus the z at the close), and whether a 'top' event was written in between;
  a close counts 'lifted' when the lift is >= LIFT_M (0.03 m) -- a descriptive split, chosen here after seeing the
  count, so it is not a check.
Prints the off-offset demos in full (frames, z, lifts, the gripper command runs) and, for all demos, the table
closes - N and lifted closes - N side by side. Writes <report> (default outputs/fullft/ROBOMME_EVENTS_OFFDEMOS.json).
  PYTHONPATH=src /opt/mwam/bin/python scripts/robomme/robomme_events_offdemos.py --root outputs/memory_v2/press/dense_robomme_v1
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src"))
from fastwam.fullft.robomme_events import V3C, episode_events, gripper_in_force  # noqa: E402

LIFT_M = 0.03


def runs(cmd):
    """[(value, first_frame, last_frame)] of the command-in-force series."""
    out, start = [], 0
    for i in range(1, len(cmd) + 1):
        if i == len(cmd) or cmd[i] != cmd[start]:
            out.append((round(float(cmd[start]), 2), start, i - 1))
            start = i
    return out


def describe(ev, z, cmd):
    closes = sorted(int(e["frame"]) for e in ev if e["kind"] == "close" and int(e["arm"]) == 0)
    opens = sorted(int(e["frame"]) for e in ev if e["kind"] == "open" and int(e["arm"]) == 0)
    tops = sorted(int(e["frame"]) for e in ev if e["kind"] == "top" and int(e["arm"]) == 0)
    rows = []
    for c in closes:
        nxt = [o for o in opens if o > c]
        end = nxt[0] if nxt else len(z) - 1
        seg = z[c:end + 1]
        rows.append({"close": c, "next_open": nxt[0] if nxt else None, "z_close": round(float(z[c]), 4),
                     "z_max_until_open": round(float(seg.max()), 4), "lift": round(float(seg.max() - z[c]), 4),
                     "top_between": any(c < t <= end for t in tops), "lifted": bool(seg.max() - z[c] >= LIFT_M)})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True)
    ap.add_argument("--tasks", nargs="+", default=["PickXtimes", "BinFill"])
    ap.add_argument("--report", default=str(REPO / "outputs/fullft/ROBOMME_EVENTS_OFFDEMOS.json"))
    args = ap.parse_args(argv)
    root = Path(args.root)
    records = [r for r in json.loads((root / "RECORDS.json").read_text()) if r["task"] in args.tasks]
    per = {}
    for r in records:
        e = torch.load(root / "cache" / r["episode_id"].replace("/", "_") / "encodings.pt", map_location="cpu",
                       weights_only=True, mmap=True)
        a, valid = e["actions_raw"].numpy().astype(np.float64), e["action_valid"].numpy().astype(bool)
        z = e["proprio_raw"].numpy().astype(np.float64)[:, 2]
        xyz = e["proprio_raw"].numpy().astype(np.float64)[:, :3]
        ev = episode_events(a[:, -1], valid, xyz, V3C)
        cmd = gripper_in_force(a[:, -1], valid)
        rows = describe(ev, z, cmd)
        per[r["episode_id"]] = {"task": r["task"], "N": int(r["N"]), "split": r.get("split"), "length": len(z),
                                "closes": len(rows), "lifted": sum(x["lifted"] for x in rows), "rows": rows,
                                "gripper_runs": runs(cmd), "events": [(int(x["frame"]), x["kind"]) for x in ev]}
    out = {"run": "RoboMME check 30: the demos off the common offset (described after the count)", "lift_m": LIFT_M,
           "tasks": {}}
    for task in args.tasks:
        eps = {k: v for k, v in per.items() if v["task"] == task}
        c_off = Counter(v["closes"] - v["N"] for v in eps.values())
        l_off = Counter(v["lifted"] - v["N"] for v in eps.values())
        mode = c_off.most_common(1)[0][0] if c_off else None
        off = {k: v for k, v in eps.items() if v["closes"] - v["N"] != mode}
        out["tasks"][task] = {"demos": len(eps), "closes_minus_N": dict(sorted(c_off.items())),
                              "lifted_closes_minus_N": dict(sorted(l_off.items())),
                              "unlifted_closes_per_demo": dict(sorted(Counter(v["closes"] - v["lifted"]
                                                                              for v in eps.values()).items())),
                              "off_demos": off}
        print(f"[off] {task}: {len(eps)} demos; closes - N {dict(sorted(c_off.items()))}; lifted closes - N "
              f"{dict(sorted(l_off.items()))}; off the mode ({mode:+d}): {len(off)}")
        for k, v in off.items():
            print(f"   {k} N {v['N']} split {v['split']} length {v['length']}: closes {v['closes']}, lifted {v['lifted']}")
            for x in v["rows"]:
                print(f"      close {x['close']:4d} -> open {x['next_open']}: z {x['z_close']:.3f} max {x['z_max_until_open']:.3f}"
                      f" lift {x['lift']:+.3f} top_between {x['top_between']}")
            print(f"      gripper runs {v['gripper_runs']}")
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text(json.dumps(out, indent=1) + "\n")
    print("ROBOMME OFFDEMOS DESCRIBED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
