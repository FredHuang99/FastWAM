#!/usr/bin/env python3
"""12-15 (Opus): described pairing of two runs on the same scenes (no verdict): success, paired D with the paired
bootstrap CI, only-new / only-ref. Writes outputs/fullft/DESC_<name>.json.
  python3 scripts/fullft/describe_pair.py <name> <task> <new_folder>:<new_label> <ref_folder>:<ref_label>
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("deed_verdict", HERE / "deed_verdict.py")
dv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dv)


def main():
    name, task, new, ref = sys.argv[1:5]
    order, a = dv.success(*new.split(":"), task)
    _, b = dv.success(*ref.split(":"), task)
    out = {"name": name, "task": task, "new": new, "ref": ref, "finished": [len(a), len(b)],
           "success": [sum(a.values()), sum(b.values())]}
    if a and b:
        out["paired"] = dv.compare(a, b, order)
    p = Path("/workspace/FastWAM-memory2/outputs/fullft") / f"DESC_{name}.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
