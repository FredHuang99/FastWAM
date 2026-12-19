"""Automatic pruning of INTERMEDIATE exports on the HF relay (11-27 13:30, Opus). User 11-27 13:19 agreed, verbatim to
the question "能否允许巡检在超过 85% 时，自动删掉'评测机已评完、而且评测机上有核对过副本的中间存档'（10 轮、20 轮这类，
最终的 30 轮不删）？" -> "同意". Runs on the A40 (its huggingface_hub login; the token is never printed). Nothing happens
unless HF storage is above START (85 %; 60 % since 12-18, see START) of the quota (HF_USAGE.json, refreshed by hf_usage.py just before). An export
exports/<run>_<tag>/ of hhyfred/memwam-fullft is deleted only when ALL hold:
  1 intermediate: <tag> is not e30 and is below the run's last export (schedule.export_at_epochs of its queue line in
    gaas_queue.txt / h100_queue.txt / h200_queue.txt; default 10, 20, 30); a run found in no queue file is never touched
  2 the A40 holds outputs/fullft/exports/<run>_<tag>/export_<tag>.pt whose sha256 (computed now) equals its local .sha256
    AND the relay's .sha256 (as hf_prune.py)
  3 evaluated on the A40: at least one queue5 task uses that checkpoint, and every such task not on hold is done
  4 the relay copy is older than 24 h (the 5090's early looks / probes fetch new exports from the relay); measured
    by the A40 copy's mtime (11-28: a history squash resets the relay's commit dates)
  5 (12-02, stricter only; OFF since 12-19 22:39 with the user's OK, PRUNE_GUARD5=1 turns it back on) not named in any line of scripts/fullft/q5090.txt: the 5090 was down from 12-01 23:14 to at
    least 12-03, so its early looks / probes on new exports had not run; an export a 5090 line names is kept
Oldest first, until the projected usage is at most STOP (80 %; 50 % since 12-18). One commit, then super_squash_history (the quota reflects it
within 36 h; an export deleted once is never counted again). Writes outputs/fullft/HF_PRUNE_AUTO.json.
--finals (12-03, OFF by default; only with the user's explicit approval -- the 11-27 rule excludes final exports): also
  final exports (the run's last export, e.g. e30 / e60) under guards 2-5 unchanged; the A40 keeps its sha256-checked
  copy, so the relay copy can be put back from there. Averaged files (exports/<run>_avg10 / _avg3) are never touched.
  APPROVED: user 12-03 08:25 "按默认的删除" (to the 06:4x message: allow the A40 auto-clean to also delete final exports
  that have a sha256-checked A40 copy, whose A40 evaluations are all done, that no 5090 line names and that are > 24 h
  old, down to 80 %; the A40 copies stay; averaged files never). Run by A40-HF-autoprune-loop4 (PRUNE_FINALS=1).
--list (with --dry): every candidate and its size, without the sha256 pass and without stopping at the target.
--out: the JSON written (default HF_PRUNE_AUTO.json; a dry listing goes elsewhere so the loop's file stays its own).
  /opt/hf-tools/bin/python scripts/fullft/hf_prune_auto.py [--dry [--list]] [--finals] [--out NAME]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import time
from pathlib import Path

R = Path(__file__).resolve().parents[2]
REPO = "hhyfred/memwam-fullft"
OUT = R / "outputs/fullft"
QUEUES = ["scripts/gaas/gaas_queue.txt", "scripts/fullft/h100_queue.txt", "scripts/fullft/h200_queue.txt"]
START, STOP = 0.60, 0.50
# 12-18 00:38 user, verbatim "这两件事情都批准", to (00:36): "把 A40 中转站自动清理改成'超过 60% 就删、删到 50% 停'，删哪些
#不变" (was 0.85 / 0.80). Why: the relay (790 / 1000 GB) cannot also carry the RoboMME 16-task caches (official ~152 GB,
# generated 200 per task ~266 GB) from the H100 to the new H200; the caches on it are the only other copies of what the
# new H200 deleted, so the exports (A40 holds sha256-checked copies) make the room. Guards 1-5 and --finals unchanged.


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def last_exports() -> dict:
    """run -> its last export epoch (from the queue lines' schedule.export_at_epochs; default 30)."""
    out = {}
    for q in QUEUES:
        p = R / q
        if not p.exists():
            continue
        for line in p.read_text().splitlines():
            if line.lstrip().startswith("#") or "|" not in line:
                continue
            run = line.split("|")[0].strip()
            if not re.fullmatch(r"[A-Za-z0-9_]+", run):
                continue
            m = re.search(r"schedule\.export_at_epochs=\[([0-9., ]+)\]", line)
            eps = [float(x) for x in m.group(1).split(",")] if m else [10.0, 20.0, 30.0]
            out[run] = max(eps)
    return out


def named_by_5090() -> str:
    """The non-comment text of scripts/fullft/q5090.txt (guard 5: an export named there is kept).
    12-19 22:39: OFF unless PRUNE_GUARD5=1. User 16:23: the dual 5090 gets no more tasks (q5090 stays paused), so guard 5
    only blocked; to the 22:00 question (drop guard 5, back to the 11-27 / 12-03 rule, ~100 GB on the relay) the user
    answered "我同意你推荐删除的东西". Guards 1-4 unchanged."""
    if os.environ.get("PRUNE_GUARD5", "0") != "1":
        return ""
    p = R / "scripts/fullft/q5090.txt"
    if not p.exists():
        return ""
    return "\n".join(l for l in p.read_text().splitlines() if not l.lstrip().startswith("#"))


def evaluated(ckpt: str):
    """(used, all_done) over the queue5 tasks whose checkpoint is ckpt (held tasks ignored)."""
    import yaml
    tasks = yaml.safe_load((R / "scripts/memory_v2/jobs/queue5_tasks.yaml").read_text())["tasks"]
    used, done = 0, True
    for t in tasks:
        if t.get("checkpoint") != ckpt or t.get("hold"):
            continue
        used += 1
        st = R / "outputs/memory_v2/queue5/state" / f"{t['id']}.json"
        s = json.loads(st.read_text()).get("status") if st.exists() else None
        done = done and s == "done"
    return used, done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--finals", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--out", default="HF_PRUNE_AUTO.json")
    args = ap.parse_args()
    out = {"time": time.strftime("%F %T"), "rule": f"user 11-27 13:19 (see the docstring); lines {START:.0%} / {STOP:.0%} (user 12-18 00:38)" + (" + finals" if args.finals else ""),
           "deleted": [], "skipped": {}}
    use = json.loads((OUT / "HF_USAGE.json").read_text())
    frac, quota = float(use["used_fraction"]), float(use["quota_gb"]) * 1e9
    out["used_fraction"] = frac
    if frac <= START:
        out["action"] = f"none: {frac:.1%} <= {START:.0%}"
        (OUT / args.out).write_text(json.dumps(out, indent=1) + "\n")
        print(f"HF PRUNE AUTO: {frac:.1%} <= {START:.0%}, nothing to do")
        return 0
    from huggingface_hub import CommitOperationDelete, HfApi, hf_hub_download
    api = HfApi()
    files = {}
    try:
        tree = list(api.list_repo_tree(REPO, path_in_repo="exports", repo_type="model", recursive=True, expand=True))
    except TypeError:                         # an older huggingface_hub without expand: ages from the A40 copies below
        tree = list(api.list_repo_tree(REPO, path_in_repo="exports", repo_type="model", recursive=True))
    for x in tree:
        if hasattr(x, "size"):
            files[x.path] = x
    last = last_exports()
    q5090 = named_by_5090()
    now = time.time()
    cands = []
    for path, f in files.items():
        m = re.fullmatch(r"exports/([A-Za-z0-9_]+)_e(\d+)/export_e(\d+)\.pt", path)
        if not m:
            continue
        name, run, tag = f"{m.group(1)}_e{m.group(2)}", m.group(1), int(m.group(2))
        if run not in last:
            out["skipped"][name] = "run in no queue file"
            continue
        final = tag >= 30 or tag >= last[run]
        if final and not args.finals:
            continue                                            # final exports are never touched (without --finals)
        if re.search(rf"\b{re.escape(name)}\b", q5090):
            out["skipped"][name] = "named in q5090.txt (guard 5)"
            continue
        local = OUT / "exports" / name / f"export_e{tag}.pt"
        # 11-28 03:40: super_squash_history rewrites every file's last commit to the squash time, so after the 22:07 prune
        # every export looked about 4 h old and all were skipped (HF_PRUNE_AUTO.json 23:10-02:11). The age is now the A40
        # copy's mtime (written when the A40 fetched it from the relay, i.e. after the upload): it is never older than
        # the relay copy, so the 24 h guard can only be stricter than intended, never looser.
        when = local.stat().st_mtime if local.exists() else None
        age_h = (now - when) / 3600 if when else None
        if age_h is None or age_h < 24:
            out["skipped"][name] = f"relay copy younger than 24 h ({age_h})"
            continue
        ckpt = f"/workspace/FastWAM-memory2/outputs/fullft/exports/{name}/export_e{tag}.pt"
        used, done = evaluated(ckpt)
        if not used or not done:
            out["skipped"][name] = f"A40 evaluation not complete ({used} tasks, all done {done})"
            continue
        if not local.exists() or not (local.parent / (local.name + ".sha256")).exists():
            out["skipped"][name] = "no A40 copy"
            continue
        cands.append((when, name, tag, local, int(f.size or 0)))
    cands.sort()
    if args.dry and args.list:
        out["candidates"] = [{"name": n, "final": t >= 30 or t >= last[n.rsplit('_e', 1)[0]], "gb": round(sz / 1e9, 2),
                              "a40_copy_age_h": round((now - w) / 3600, 1)} for w, n, t, _, sz in cands]
        out["candidates_gb"] = round(sum(c[4] for c in cands) / 1e9, 1)
        out["projected_if_all"] = round((frac * quota - sum(c[4] for c in cands)) / quota, 4)
        out["action"] = f"dry listing: {len(cands)} candidates, {out['candidates_gb']} GB (sha256 not checked)"
        (OUT / args.out).write_text(json.dumps(out, indent=1) + "\n")
        print(f"HF PRUNE AUTO: {out['action']}; usage {frac:.1%} -> {out['projected_if_all']:.1%} if all went")
        return 0
    used_b, target, ok = frac * quota, STOP * quota, []
    for _, name, tag, local, size in cands:
        if used_b <= target:
            break
        want_local = (local.parent / (local.name + ".sha256")).read_text().split()[0]
        want_relay = Path(hf_hub_download(REPO, f"exports/{name}/export_e{tag}.pt.sha256", repo_type="model")).read_text().split()[0]
        got = sha(local)
        if not (got == want_local == want_relay):
            out["skipped"][name] = f"sha256 differs ({got[:12]} / {want_local[:12]} / {want_relay[:12]})"
            continue
        ok.append(name)
        used_b -= size
        print(f"[autoprune] {name}: A40 copy verified ({got[:16]}), {size / 1e9:.1f} GB", flush=True)
    out["projected_fraction_after"] = round(used_b / quota, 4)
    if ok and not args.dry:
        api.create_commit(REPO, repo_type="model", operations=[CommitOperationDelete(path_in_repo=f"exports/{n}/") for n in ok],
                          commit_message=f"auto-prune {len(ok)} {'' if args.finals else 'intermediate '}exports kept on the A40 (user rule 11-27 13:19{' + finals' if args.finals else ''})")
        api.super_squash_history(repo_id=REPO, repo_type="model")
        out["deleted"] = ok
    out["action"] = ("dry run: would delete " if args.dry else "deleted ") + str(ok)
    (OUT / args.out).write_text(json.dumps(out, indent=1) + "\n")
    print(f"HF PRUNE AUTO: {out['action']}; projected {out['projected_fraction_after']:.1%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
