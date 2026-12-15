#!/usr/bin/env bash
# 12-15 22:3x (Opus check-in): every paper-prep E2 evaluation (and clock none-r3) wrote SUMMARY.json with 0 episodes in
# 2-5 min. Collect the server-side policy.log tails and directory listings, and what the cache relay holds for the
# generated find-same caches (old H200's obs_s1600_s18 could not fetch dense_observe_and_pickup_gen155_v1). Read-only.
R=/workspace/FastWAM-memory2; cd $R
O=outputs/fullft/E2_DIAG.json
PY=/opt/mwam/bin/python
$PY - <<'PYEOF'
import json, subprocess
from pathlib import Path
CL = Path("outputs/robomme/closed_loop")
out = {"dirs": {}}
for lab in ["robomme_r2_clock_e20_PickXtimes_r3", "robomme_r2_arprop_e20_PickXtimes_pauseV", "robomme_r2_ar_e20_PickXtimes_pauseV",
            "robomme_r2_clock_e20_PickXtimes_r2"]:
    d = CL / lab
    row = {"exists": d.is_dir()}
    if d.is_dir():
        row["files"] = {p.name: p.stat().st_size for p in d.iterdir()}
        pl = d / "policy.log"
        row["policy_log_tail"] = pl.read_text(errors="replace").splitlines()[-40:] if pl.is_file() else None
    out["dirs"][lab] = row
for pre in ["cache/dense_observe_and_pickup_gen155_v1", "cache/dense_observe_and_pickup_gen600_v1",
            "cache/dense_observe_and_pickup_gen800b_v1", "cache/dense_swap_T_g400_v1", "cache/dense_press_button_g360_v1"]:
    try:
        r = subprocess.run(["/opt/mwam/bin/python", "scripts/memory_v2/migrate/relay.py", "ls", "--prefix", pre],
                           capture_output=True, text=True, timeout=300)
        out.setdefault("relay", {})[pre] = (r.stdout + r.stderr).splitlines()[-6:]
    except Exception as e:                                   # noqa: BLE001
        out.setdefault("relay", {})[pre] = [f"{type(e).__name__}: {e}"]
Path("outputs/fullft/E2_DIAG.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out)[:3000])
PYEOF
