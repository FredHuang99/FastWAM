#!/usr/bin/env bash
# A40 (12-13, Opus; plan v25): progress of the two generation jobs, for the 6-hourly inspection (the snapshot carries
# outputs/fullft/*.json, not the task logs): card 53's press scenes (press_gen_more_a40.sh workers) and card 54's RoboMME
# episodes (robomme_gen_a40.sh full_r2, run by the user on the A40 host into mwam-a40's outputs). Read-only; CPU.
R=/workspace/FastWAM-memory2; F=$R/outputs/fullft; G=$F/gen_press_more; M=$R/outputs/robomme_gen/full_r2
/opt/mwam/bin/python - "$G" "$M" "$F/GEN_PROGRESS_V25.json" <<'PYEOF'
import json, sys, time
from pathlib import Path
g, m, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
res = {"at": time.strftime("%F %T"), "press_workers": {}, "robomme": {}}
for k in range(4):
    tr = g / f"w{k}/demo_clean/press_button/aloha_agilex"
    d = tr / "data"
    res["press_workers"][f"w{k}"] = {"hdf5": len(list(d.glob("*.hdf5"))) if d.exists() else 0,
                                     "finished": (tr / "GEN.json").exists(),
                                     "newest_min_ago": round((time.time() - max((p.stat().st_mtime for p in d.glob("*.hdf5")), default=0)) / 60, 1) if d.exists() else None}
for t in ("PickXtimes", "BinFill"):
    rows = []
    for f in sorted((m / t).glob("gen_w*.jsonl")) if (m / t).exists() else []:
        rows += [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
    res["robomme"][t] = {"tries": len(rows), "kept": sum(1 for r in rows if r.get("ok")),
                         "gen_json": (m / f"GEN_{t}.json").exists()}
res["robomme"]["convert_records"] = (m / "convert/RECORDS.json").exists()
out.write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps(res))
PYEOF
