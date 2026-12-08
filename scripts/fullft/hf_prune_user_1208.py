"""Relay deletion approved by the user on 12-08 11:59 ("123都删", to the three groups Opus listed at 11:5x with sizes and
reasons; a permanent deletion, user rule). Runs on the A40 (its huggingface_hub login; the token is never printed).
  1 caches of finished trainings, hhyfred/memwam-caches (~88 GB): the five find-same generated caches and the RoboMME one
  2 four final exports with a checked A40 copy, hhyfred/memwam-fullft (~48 GB): deleted only if the A40 file's sha256
    (computed now) equals its local .sha256 and the relay's .sha256 (as hf_prune.py); otherwise skipped
  3 card 38's eight weight-averaged exports, hhyfred/memwam-fullft (~96 GB): the only copies; card 38 read NO GAIN;
    the user approved them knowing that
Nothing else is touched. Each name is first looked up on the relay (missing -> skipped). One commit per repo, then
super_squash_history of that repo (the quota shows it within about 36 h). Writes outputs/fullft/HF_PRUNE_USER_1208.json.
  /opt/hf-tools/bin/python scripts/fullft/hf_prune_user_1208.py [--dry]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path

R = Path(__file__).resolve().parents[2]
CACHES = ["dense_observe_and_pickup_gen800b_v1", "dense_observe_and_pickup_cf755_v1", "dense_observe_and_pickup_gen600_v1",
          "dense_observe_and_pickup_gen155_v1", "dense_observe_and_pickup_cf155_v1", "dense_robomme_v1"]
CHECKED = ["press_cd_e30", "ranking_arprop_s18_e30", "ranking_v3a_s18_e30", "joint4p_e30"]
ONLY_COPY = [f"rearr_pw_h100_wa{s}_avg{k}" for s in (19, 20, 21, 22) for k in (10, 3)]


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()
    from huggingface_hub import CommitOperationDelete, HfApi, hf_hub_download
    api = HfApi()
    out = {"time": time.strftime("%F %T"), "approved": "user 12-08 11:59", "deleted": {}, "skipped": {}, "squashed": []}
    # ---- caches
    crepo = "hhyfred/memwam-caches"
    top = {x.path.split("/")[0] for x in api.list_repo_tree(crepo, repo_type="model")}
    cdel = [c for c in CACHES if c in top]
    for c in CACHES:
        if c not in top:
            out["skipped"][c] = "not on the cache relay"
    # ---- exports
    erepo = "hhyfred/memwam-fullft"
    files = [x.path for x in api.list_repo_tree(erepo, path_in_repo="exports", repo_type="model", recursive=True)
             if hasattr(x, "size")]
    folders = {p.split("/")[1] for p in files if p.count("/") >= 2}
    edel = []
    for n in CHECKED:
        if n not in folders:
            out["skipped"][n] = "not on the relay"; continue
        tag = n.rsplit("_", 1)[-1]
        local = R / "outputs/fullft/exports" / n / f"export_{tag}.pt"
        ls = local.parent / (local.name + ".sha256")
        rs = f"exports/{n}/export_{tag}.pt.sha256"
        if not local.exists() or not ls.exists() or rs not in files:
            out["skipped"][n] = "no checked A40 copy (file or .sha256 missing)"; continue
        want_l = ls.read_text().split()[0]
        want_r = Path(hf_hub_download(erepo, rs, repo_type="model")).read_text().split()[0]
        got = sha(local)
        if not (got == want_l == want_r):
            out["skipped"][n] = f"sha256 differs ({got[:12]} / {want_l[:12]} / {want_r[:12]})"; continue
        print(f"[prune] {n}: A40 copy verified ({got[:16]})", flush=True)
        edel.append(n)
    for n in ONLY_COPY:
        if n in folders:
            edel.append(n)
        else:
            out["skipped"][n] = "not on the relay"
    print(f"[prune] caches to delete: {cdel}", flush=True)
    print(f"[prune] exports to delete: {edel}", flush=True)
    for n, why in out["skipped"].items():
        print(f"[prune] {n}: SKIPPED ({why})", flush=True)
    if not args.dry:
        for repo, names, pre in ((crepo, cdel, ""), (erepo, edel, "exports/")):
            if not names:
                continue
            api.create_commit(repo, repo_type="model", operations=[CommitOperationDelete(path_in_repo=f"{pre}{n}/") for n in names],
                              commit_message=f"delete {len(names)} folders (user-approved 12-08 11:59)")
            out["deleted"][repo] = names
            print(f"[prune] {repo}: deleted {len(names)} folders in one commit", flush=True)
            for k in range(3):
                try:
                    api.super_squash_history(repo_id=repo, repo_type="model")
                    out["squashed"].append(repo)
                    print(f"[prune] {repo}: history squashed", flush=True)
                    break
                except Exception as e:                                  # noqa: BLE001
                    print(f"[prune] {repo}: squash attempt {k + 1} failed: {str(e)[:160]}", flush=True)
                    time.sleep(60)
    (R / "outputs/fullft/HF_PRUNE_USER_1208.json").write_text(json.dumps(out, indent=1) + "\n")
    print("HF PRUNE USER " + ("dry run" if args.dry else ("done" if out["deleted"] else "nothing deleted")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
