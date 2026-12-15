#!/usr/bin/env bash
# 12-16 (Opus): what the two E2-fix smokes returned (episodes.jsonl rows incl. the client's error rows, policy.log tails)
R=/workspace/FastWAM-memory2; cd $R
/opt/mwam/bin/python - <<'PYEOF'
import json
from pathlib import Path
out = {}
for lab in ["robomme_e2fix_arprop_none_ep0", "robomme_e2fix_arprop_pauseV_ep01"]:
    d = Path("outputs/robomme/closed_loop") / lab
    ep = d / "episodes.jsonl"
    pl = d / "policy.log"
    out[lab] = {"rows": [json.loads(x) for x in ep.read_text().splitlines() if x.strip()] if ep.is_file() else None,
                "summary": json.loads((d / "SUMMARY.json").read_text()) if (d / "SUMMARY.json").is_file() else None,
                "policy_log_tail": pl.read_text(errors="replace").splitlines()[-15:] if pl.is_file() else None}
Path("outputs/fullft/E2_DIAG2.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out)[:3000])
PYEOF
