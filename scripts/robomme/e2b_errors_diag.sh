#!/usr/bin/env bash
# 12-17 (Opus): why four E2b evaluations ended in ERROR within ~30 s, three attempts each (A40 STATES.tsv):
# arprop pauseH / pauseH-r2 / pauseV-r2, ar pauseH-r2. Read-only: the queue's task logs (tails), the label folders'
# listings, SUMMARY.json and policy.log tails -> outputs/fullft/E2B_ERRORS_DIAG.json (the results snapshot carries it).
R=/workspace/FastWAM-memory2; cd $R
Q=${Q:-$R/outputs/memory_v2/queue5}
/opt/mwam/bin/python - "$Q" <<'PYEOF'
import json, sys, glob, os
from pathlib import Path
Q = Path(sys.argv[1]) if sys.argv[1] else None
ids = ["A40-E2b-arprop-PickXtimes-pauseH", "A40-E2b-arprop-PickXtimes-pauseH-r2", "A40-E2b-arprop-PickXtimes-pauseV-r2",
       "A40-E2b-ar-PickXtimes-pauseH-r2"]
labs = ["robomme_r2_arprop_e20_PickXtimes_pauseH", "robomme_r2_arprop_e20_PickXtimes_pauseH_r2",
        "robomme_r2_arprop_e20_PickXtimes_pauseV_r2", "robomme_r2_ar_e20_PickXtimes_pauseH_r2"]
out = {"queue_dir": str(Q), "tasks": {}, "labels": {}}
for t in ids:
    logs = sorted(glob.glob(str(Q / "tasks" / f"{t}*.log"))) if Q else []
    out["tasks"][t] = {p: Path(p).read_text(errors="replace")[-4000:] for p in logs}
for lab in labs:
    rows = {}
    for d in sorted(glob.glob(f"outputs/robomme/closed_loop/{lab}*")):
        p = Path(d)
        rows[d] = {"files": sorted(os.listdir(p))[:40],
                   "summary": json.loads((p / "SUMMARY.json").read_text()) if (p / "SUMMARY.json").is_file() else None,
                   "policy_log_tail": (p / "policy.log").read_text(errors="replace").splitlines()[-20:] if (p / "policy.log").is_file() else None}
    out["labels"][lab] = rows
Path("outputs/fullft/E2B_ERRORS_DIAG.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out)[:4000])
PYEOF
