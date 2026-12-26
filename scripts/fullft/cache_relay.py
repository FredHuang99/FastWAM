"""Move a dense cache FOLDER between our machines through a private HF repo (plan v11, Opus checklist 2).

The machines cannot reach each other. relay.py moves a few flat files; a cache folder has one encodings.pt per
episode (same name in every sub-folder), so it needs its own tool that keeps the folder structure and checks every
byte on arrival. The HF token is read by huggingface_hub from the container's login; it is never printed or written.

  put DIR [--name NAME]          sha256 manifest of every file -> upload_folder(path_in_repo=NAME); the manifest
                                 NAME/RELAY_MANIFEST.json is uploaded LAST (its presence means the folder is complete)
  get --name NAME --dest PARENT  snapshot_download of NAME/* into PARENT/NAME, then `verify`
  verify DIR [--name NAME]       every manifest file present with the same size and sha256; cache markers consistent
                                 (CACHE.json present, one COMPLETE.json per episode in RECORDS.json)
  ls                             names of the folders whose manifest is on the repo
  put ... --known FILE           (12-18) FILE = a manifest of what the receiver already holds (e.g. the one saved by an
                                 earlier put of the same folder, <folder>/.relayed_<NAME>.json): files with the same path
                                 and sha256 are not uploaded; the new manifest still lists every file, so the receiver
                                 checks the whole folder (the RoboMME generated roots go up in two parts: 200, then rest)
  get --name NAME --dest D --into FOLDER   (12-18) download NAME's files into D (a staging folder), move them into
                                 FOLDER (an earlier part of the same root, e.g. the first 200 episodes), put NAME's
                                 manifest there and verify FOLDER as a whole against it
  rm --name NAME --expect FILE   (12-18; user 12-18 00:38 approved: "新 H200 取到并核对过的 RoboMME 缓存，删掉中转站上的
                                 副本") delete NAME/ from the relay in one commit, then squash the history so the space
                                 is freed. Only RoboMME roots (dense_robomme_off_* / dense_robomme_g16_*), and only when
                                 the relay's manifest of NAME has exactly the files of FILE (the manifest the receiver
                                 verified against); anything else -> nothing deleted, exit 2.
Exit code 0 only if the step fully succeeded. Run with a python that has huggingface_hub (5090: /opt/hf-tools/bin/python,
H200: /opt/mwam/bin/python).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

REPO = "hhyfred/memwam-caches"
MANIFEST = "RELAY_MANIFEST.json"
RM_PREFIXES = ("dense_robomme_off_", "dense_robomme_g16_")
FILE_LIMIT = 20000          # the Hub's per-repo file count (commit refused above it; 12-20)


def sha256(path: Path, chunk: int = 1 << 24) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(chunk)
            if not block:
                return h.hexdigest()
            h.update(block)


def files_of(folder: Path):
    """Relative paths of every regular file under folder (no hidden HF cache folders, no manifest)."""
    out = []
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder)
        if p.is_file() and not any(part.startswith(".") for part in rel.parts) and rel.name != MANIFEST \
                and not rel.name.endswith((".tmp", ".norm_tmp")):     # 12-18: an interrupted write's leftovers
            out.append(rel.as_posix())
    return out


def build_manifest(folder: Path, name: str) -> dict:
    rows = {}
    for rel in files_of(folder):
        p = folder / rel
        rows[rel] = {"size": p.stat().st_size, "sha256": sha256(p)}
    return {"name": name, "files": rows, "total_bytes": sum(r["size"] for r in rows.values()),
            "created": time.strftime("%Y-%m-%d %H:%M:%S")}


def cache_markers(folder: Path) -> list:
    """Problems with the dense-cache markers (empty list = consistent). Folders that are not dense caches pass."""
    records = folder / "RECORDS.json"
    if not records.exists():
        return []
    problems = []
    if not (folder / "CACHE.json").exists():
        problems.append("CACHE.json missing (the build did not finish)")
    rows = json.loads(records.read_text(encoding="utf-8"))
    if (folder / "CACHE.json").exists():     # 12-18: a root that grew (RoboMME 200 -> 400) needs a new build marker
        n = json.loads((folder / "CACHE.json").read_text(encoding="utf-8")).get("episodes")
        if n is not None and n != len(rows):
            problems.append(f"CACHE.json says {n} episodes, RECORDS.json lists {len(rows)} (the build did not finish)")
    complete = len(list((folder / "cache").glob("*/COMPLETE.json")))
    if complete != len(rows):
        problems.append(f"COMPLETE.json in {complete} episode folders, RECORDS.json lists {len(rows)}")
    return problems


def verify(folder: Path, manifest: dict) -> list:
    problems = []
    for rel, want in manifest["files"].items():
        p = folder / rel
        if not p.is_file():
            problems.append(f"missing {rel}")
        elif p.stat().st_size != want["size"]:
            problems.append(f"size {rel}: {p.stat().st_size} != {want['size']}")
        elif sha256(p) != want["sha256"]:
            problems.append(f"sha256 {rel} differs")
    extra = sorted(set(files_of(folder)) - set(manifest["files"]))
    if extra:
        problems.append(f"{len(extra)} files not in the manifest, e.g. {extra[:3]}")
    return problems + cache_markers(folder)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("put", "get", "verify", "ls", "rm"))
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--name", default="")
    ap.add_argument("--dest", default="")
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--tries", type=int, default=3)
    ap.add_argument("--known", default="", help="put: a manifest of files the receiver already holds (not uploaded)")
    ap.add_argument("--expect", default="", help="rm: the manifest the receiver verified NAME against")
    ap.add_argument("--into", default="", help="get: merge the downloaded files into this folder, then verify it")
    args = ap.parse_args()

    if args.cmd == "verify":
        folder = Path(args.folder)
        name = args.name or folder.name
        manifest = json.loads((folder / MANIFEST).read_text()) if (folder / MANIFEST).exists() else None
        if manifest is None:
            raise SystemExit(f"[cache] no {MANIFEST} in {folder}")
        problems = verify(folder, manifest)
        print(f"[cache] verify {name}: {'OK' if not problems else 'FAILED'}; {len(manifest['files'])} files, "
              f"{manifest['total_bytes'] / 2 ** 30:.2f} GiB", flush=True)
        for line in problems[:20]:
            print("   ", line)
        sys.exit(1 if problems else 0)

    from huggingface_hub import HfApi, snapshot_download
    api = HfApi()

    if args.cmd == "rm":
        name = args.name.strip("/")
        if not name.startswith(RM_PREFIXES) or "/" in name:
            print(f"[cache] rm {name}: refused (only {' / '.join(RM_PREFIXES)}* folders may be deleted)", flush=True)
            sys.exit(2)
        if not args.expect:
            raise SystemExit("rm needs --expect (the manifest the receiver verified)")
        from huggingface_hub import CommitOperationDelete, hf_hub_download
        want = json.loads(Path(args.expect).read_text())["files"]
        try:
            got = json.loads(Path(hf_hub_download(args.repo, f"{name}/{MANIFEST}", repo_type="model",
                                                  force_download=True)).read_text())["files"]
        except Exception as e:                           # noqa: BLE001
            print(f"[cache] rm {name}: no manifest on the relay ({type(e).__name__}); nothing deleted", flush=True)
            sys.exit(2)
        if got != want:
            print(f"[cache] rm {name}: the relay's manifest differs from {args.expect} ({len(got)} vs {len(want)} files); "
                  f"nothing deleted", flush=True)
            sys.exit(2)
        api.create_commit(repo_id=args.repo, repo_type="model", operations=[CommitOperationDelete(path_in_repo=f"{name}/")],
                          commit_message=f"rm {name} (fetched and verified by the receiver)")
        print(f"[cache] RM DONE {name}: {len(got)} files, {sum(r['size'] for r in got.values()) / 2 ** 30:.2f} GiB",
              flush=True)
        try:
            api.super_squash_history(repo_id=args.repo, repo_type="model")
            print("[cache] history squashed (the space is freed once HF recounts it)", flush=True)
        except Exception as e:                           # noqa: BLE001 (the delete stands; the next rm squashes again)
            print(f"[cache] squash failed: {type(e).__name__}: {e}", flush=True)
        return

    if args.cmd == "ls":
        names = sorted({Path(x.path).parts[0] for x in api.list_repo_tree(args.repo, repo_type="model", recursive=True)
                        if hasattr(x, "size") and Path(x.path).name == MANIFEST})
        print("\n".join(names))
        return

    if args.cmd == "put":
        folder = Path(args.folder).resolve()
        name = args.name or folder.name
        problems = cache_markers(folder)
        if problems:
            raise SystemExit(f"[cache] {name} is not a finished cache: {problems}")
        t0 = time.time()
        manifest = build_manifest(folder, name)
        print(f"[cache] {name}: manifest of {len(manifest['files'])} files, {manifest['total_bytes'] / 2 ** 30:.2f} GiB "
              f"({time.time() - t0:.0f} s)", flush=True)
        allow = list(manifest["files"])   # 12-18: exactly the manifest's files (a file appearing meanwhile is not sent)
        if args.known:
            known = json.loads(Path(args.known).read_text())["files"]
            allow = [rel for rel, row in manifest["files"].items() if known.get(rel, {}).get("sha256") != row["sha256"]]
            print(f"[cache] {name}: {len(manifest['files']) - len(allow)} of {len(manifest['files'])} files already with "
                  f"the receiver ({args.known}); uploading {len(allow)} "
                  f"({sum(manifest['files'][r]['size'] for r in allow) / 2 ** 30:.2f} GiB)", flush=True)
        api.create_repo(args.repo, repo_type="model", private=True, exist_ok=True)
        # 12-20 08:0x: the Hub refuses a commit that would leave the repo over 20000 files (VideoRepick / InsertPeg rests,
        # 12-20 03:48-07:30: "would contain 20136 files ... over the limit of 20000"), after the whole upload. Count first;
        # with no room, wait 10 min (so a caller that retries at once does not spin) and exit 3. Room comes back when the
        # receiver fetches, verifies and rm's its roots.
        if allow:
            have = sum(1 for _ in api.list_repo_files(args.repo, repo_type="model"))
            need = len(allow) + 1
            if have + need > FILE_LIMIT:
                print(f"[cache] {name}: NO ROOM: {args.repo} has {have} files, this put adds {need}, the Hub's limit is "
                      f"{FILE_LIMIT}; waiting for the receiver to fetch and delete (sleep 600 s, exit 3)", flush=True)
                time.sleep(600)
                raise SystemExit(3)
            print(f"[cache] {name}: room ok ({have} + {need} <= {FILE_LIMIT} files)", flush=True)
        for attempt in range(1, args.tries + 1):
            if allow == []:
                break
            try:
                t0 = time.time()
                api.upload_folder(repo_id=args.repo, repo_type="model", folder_path=str(folder), path_in_repo=name,
                                  allow_patterns=allow, ignore_patterns=[".*", "*/.*", MANIFEST, "*.tmp", "*.norm_tmp"],
                                  commit_message=f"cache {name}")
                print(f"[cache] {name}: uploaded in {time.time() - t0:.0f} s (attempt {attempt})", flush=True)
                break
            except Exception as e:                       # noqa: BLE001 (network; retried, then reported)
                print(f"[cache] {name}: upload attempt {attempt} failed: {type(e).__name__}: {e}", flush=True)
                if attempt == args.tries:
                    raise SystemExit(1)
                time.sleep(60 * attempt)
        tmp = Path(f"/tmp/{name}_{MANIFEST}")
        tmp.write_text(json.dumps(manifest, indent=1) + "\n")
        api.upload_file(path_or_fileobj=str(tmp), path_in_repo=f"{name}/{MANIFEST}", repo_id=args.repo,
                        repo_type="model", commit_message=f"cache {name} manifest")
        (folder / f".relayed_{name}.json").write_text(json.dumps(manifest, indent=1) + "\n")   # 12-18: for --known
        print(f"[cache] PUT DONE {name} -> {args.repo}/{name}", flush=True)
        return

    # get
    if not args.name or not args.dest:
        raise SystemExit("get needs --name and --dest")
    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    for attempt in range(1, args.tries + 1):
        try:
            t0 = time.time()
            snapshot_download(args.repo, repo_type="model", allow_patterns=[f"{args.name}/*"], local_dir=str(dest))
            print(f"[cache] {args.name}: downloaded in {time.time() - t0:.0f} s (attempt {attempt})", flush=True)
            break
        except Exception as e:                           # noqa: BLE001
            print(f"[cache] {args.name}: download attempt {attempt} failed: {type(e).__name__}: {e}", flush=True)
            if attempt == args.tries:
                raise SystemExit(1)
            time.sleep(60 * attempt)
    folder = dest / args.name
    if not (folder / MANIFEST).is_file():
        # 12-26 17:5x (8-GPU 5090, rmb_x8_simkit_v1: "Fetching 0 files", then no manifest): on this repo (~19,000 files)
        # the snapshot's file listing can leave out a whole folder (cf. the 12-22 note below: some files left out). The
        # manifest is uploaded last and is what `ls` and the sender check, so fetch it by name; the by-name pass below
        # then fetches every file the manifest lists.
        from huggingface_hub import hf_hub_download
        print(f"[cache] {args.name}: the snapshot brought no {MANIFEST}; fetching it by name", flush=True)
        hf_hub_download(args.repo, filename=f"{args.name}/{MANIFEST}", repo_type="model", local_dir=str(dest))
    if args.into:                                        # 12-18: a later part of a root -> merge, then check the whole
        into = Path(args.into)
        into.mkdir(parents=True, exist_ok=True)
        moved = 0
        for rel in files_of(folder):
            (into / rel).parent.mkdir(parents=True, exist_ok=True)
            os.replace(folder / rel, into / rel)
            moved += 1
        os.replace(folder / MANIFEST, into / MANIFEST)
        print(f"[cache] {args.name}: {moved} files moved into {into}", flush=True)
        folder = into
    manifest = json.loads((folder / MANIFEST).read_text())
    problems = verify(folder, manifest)
    # 12-22 15:xx (Opus): the old H200's first get of dense_observe_and_pickup_cf1555_v1 (13:26) came back without
    # some files (e.g. cache/observe_and_pickup_gen_cf_45000073_t1/*) although the put was one commit; whatever the
    # listing did, fetch each missing / wrong file of the manifest by name (hf_hub_download), up to 3 rounds, then verify.
    if problems and not args.into:
        from huggingface_hub import hf_hub_download
        for rnd in range(1, 4):
            bad = [rel for rel, want in manifest["files"].items()
                   if not (folder / rel).is_file() or (folder / rel).stat().st_size != want["size"]
                   or sha256(folder / rel) != want["sha256"]]
            if not bad:
                break
            print(f"[cache] {args.name}: {len(bad)} files missing or wrong after the snapshot: fetching them by name "
                  f"(round {rnd}, 8 at a time)", flush=True)

            def one(rel):
                try:
                    (folder / rel).unlink(missing_ok=True)
                    hf_hub_download(args.repo, filename=f"{args.name}/{rel}", repo_type="model", local_dir=str(dest))
                except Exception as e:                   # noqa: BLE001 (reported by verify below)
                    print(f"[cache]   {rel}: {type(e).__name__}: {e}", flush=True)

            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(8) as pool:
                list(pool.map(one, bad))
        problems = verify(folder, manifest)
    print(f"[cache] GET {'OK' if not problems else 'FAILED'} {args.name}: {len(manifest['files'])} files, "
          f"{manifest['total_bytes'] / 2 ** 30:.2f} GiB in {folder}", flush=True)
    for line in problems[:20]:
        print("   ", line)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
