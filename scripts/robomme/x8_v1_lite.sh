#!/usr/bin/env bash
# 8-GPU RTX 5090 server, 12-19 07:0x (Opus; acceptance 3(b)): card 54's evaluation root, lite, from the A40's results
# snapshot (results-a40:snap/fullft/ROBOMME_V1_LITE.json, written by A40-x8-3b-v1-lite): NORM_STATS.json byte for byte
# (sha256 checked) and IDENTITY.json with the encoder paths of eval_roots/robomme16_lite (the same files: the loader
# identifies each by its hash) and no goal map -- the A40's e5 runs used T5 for every goal, so does this root.
#   -> outputs/eval_roots/robomme_v1_lite/{NORM_STATS.json, IDENTITY.json}
set -eu
cd ${R:-$HOME/mwam/FastWAM-memory2}
git fetch -q origin results-a40
git show origin/results-a40:snap/fullft/ROBOMME_V1_LITE.json > /tmp/x8_v1_lite.json
# 12-19 10:0x: outputs/ belongs to root here (our containers create it), so the files are written inside the policy
# image as root (the first run failed: PermissionError on outputs/eval_roots)
docker run --rm -i -v "$PWD":/r -w /r -v /tmp/x8_v1_lite.json:/tmp/x8_v1_lite.json:ro mwam-policy:latest /opt/mwam/bin/python - <<'PY'
import hashlib, json, pathlib
d = json.load(open("/tmp/x8_v1_lite.json"))
out = pathlib.Path("outputs/eval_roots/robomme_v1_lite"); out.mkdir(parents=True, exist_ok=True)
norm = d["NORM_STATS.json"]["text"].encode("utf-8")
assert hashlib.sha256(norm).hexdigest() == d["NORM_STATS.json"]["sha256"], "NORM_STATS.json changed in transit"
(out / "NORM_STATS.json").write_bytes(norm)
src = json.loads(d["IDENTITY.json"]["text"])
lite = json.load(open("scripts/robomme/eval_roots/robomme16_lite/IDENTITY.json"))["config"]["paths"]
ident = {"what": "12-19 x8_v1_lite.sh: dense_robomme_v1 (card 54's root on the A40), lite: NORM_STATS.json byte for byte; "
                 "encoder paths of robomme16_lite (same files, hash-identified); no goal map (the A40 used T5 for every goal)",
         "config": {**src.get("config", {}), "paths": lite}, "convert": "",
         "a40": {"identity_sha256": d["IDENTITY.json"]["sha256"], "norm_sha256": d["NORM_STATS.json"]["sha256"],
                 "paths": src.get("config", {}).get("paths"), "convert": src.get("convert")}}
(out / "IDENTITY.json").write_text(json.dumps(ident, indent=1) + "\n")
print("[x8-v1-lite] ok:", out, "norm", d["NORM_STATS.json"]["sha256"][:16], "A40 paths", ident["a40"]["paths"])
PY
