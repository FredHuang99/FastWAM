#!/usr/bin/env python3
"""Plan v23, intermediate checkpoints DESCRIBED (12-03 08:50, Opus). Prints success / finished per task for one label in
one closed_loop folder and, for press_button, the per-button over / right / under and the least squares of the presses
(v23_verdict.press_described). Reads only; writes outputs/fullft/V23_DESC_<label>.json (never a V23_<CARD>.json, so no
registered verdict file is touched). No reading here is a verdict: the cards' MAIN rules are on e30 (or e10 for card 40).
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_describe.py v23 joint4p_e10 press_button rearrange_blocks
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("v23_verdict", HERE / "v23_verdict.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    names = [a[7:] for a in argv if a.startswith("--name=")]           # 12-07: optional output name
    argv = [a for a in argv if not a.startswith("--name=")]
    folder, label, tasks = argv[0], argv[1], argv[2:]
    name = names[0] if names else label
    out = {"run": f"described (not a verdict): {folder}:{label}", "tasks": {}}
    for t in tasks:
        _, x = v.success(folder, label, t)
        out["tasks"][t] = {"success": sum(x.values()) if x else 0, "finished": len(x) if x else 0}
        print(f"[desc] {folder}:{label} {t}: {out['tasks'][t]['success']}/{out['tasks'][t]['finished']}")
    if "press_button" in tasks:
        d = v.press_described(folder, label)
        d.pop("_rows", None)
        out["press_described"] = d
        print(f"[desc] press_button described: {json.dumps(d, default=str)[:2500]}")
    (v.F / f"V23_DESC_{name}.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print("V23 DESCRIBED")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
