"""12-19 (Opus): one closed-loop run folder -> one small JSON for a results snapshot (<= 1.5 MB), the same on the A40
and the 8-GPU 5090:
  rows      episodes.jsonl (task, episode, goal, success, status, steps, seconds, error)
  frame0    frame0.jsonl: the episode's own first frame, both cameras (sha256, mean / std, 28 x 28 thumbnail) -- item 3(a)
  records   per episode from decisions.jsonl: decisions, the record's length at the last decision and its largest
            length, and the kinds at the last decision -- H-25 release condition 3 ("闭环日志里的记录条数分布和训练集相符")
  text      the policy log's text-source lines (cache / t5)
  python3 scripts/robomme/closed_loop_digest.py <run folder> <out.json>
"""
import collections
import json
import sys
from pathlib import Path


def main() -> int:
    d, out = Path(sys.argv[1]), Path(sys.argv[2])
    rows = [json.loads(x) for x in open(d / "episodes.jsonl") if x.strip()] if (d / "episodes.jsonl").exists() else []
    f0 = [json.loads(x) for x in open(d / "frame0.jsonl") if x.strip()] if (d / "frame0.jsonl").exists() else []
    rec = collections.OrderedDict()
    if (d / "decisions.jsonl").exists():
        for x in open(d / "decisions.jsonl"):
            if not x.strip():
                continue
            r = json.loads(x)
            k = f"{r.get('task')}/{r.get('episode')}"
            led = r.get("ledger") or []
            e = rec.setdefault(k, {"task": r.get("task"), "episode": r.get("episode"), "decisions": 0, "max_len": 0})
            e["decisions"] += 1
            e["max_len"] = max(e["max_len"], len(led))
            e["last_len"] = len(led)
            e["last_kinds"] = dict(collections.Counter(z[2] for z in led))
    text = [x.strip() for x in open(d / "policy.log", errors="replace") if "text for" in x][:80] if (d / "policy.log").exists() else []
    doc = {"run": d.name, "rows": rows, "frame0": f0, "records": list(rec.values()), "text": text}
    out.write_text(json.dumps(doc))
    print(f"[digest] {d.name}: {len(rows)} rows, {len(f0)} frame0, {len(rec)} episodes with decisions, "
          f"{out.stat().st_size / 1e6:.2f} MB -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
