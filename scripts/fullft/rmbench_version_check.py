#!/usr/bin/env python3
"""W-02 (4) / W-06 (12-17, Opus; zero compute, read-only): which RMBench code does this machine run? sha256 of the nine
task files, _base_task.py, utils/transforms.py and robot/robot.py of every RMBench copy found, against the known commits
(d3be26a init 06-xx, 7d1cdfc 09-20, 5d8601c 11-30 fixes, 25b56cf 12-01 HEAD), plus `git rev-parse HEAD` where the copy is
a git checkout. -> outputs/fullft/RMBENCH_VERSION_<host>.json and a printed table.
    python3 scripts/fullft/rmbench_version_check.py [extra RMBench roots ...]
"""
import hashlib
import json
import socket
import subprocess
import sys
from pathlib import Path

KNOWN = {
 "7d1cdfc": {
  "envs/_base_task.py": "c42ccd3bdb14a2476eb7d698d10cfd8793e182c3f46e34c264841e84f0661d94",
  "envs/put_back_block.py": "c9b3a84566b434c6f73189d9ea7354851d3be48004569ad60675c11cc452d18d",
  "envs/swap_blocks.py": "8dfad4b95df971e8cc75aff4035f2921e5ad2daec39a3ca30e686921de04cf64",
  "envs/battery_try.py": "5f2b1b66eb86f90ab43256905da98caf6ea8c645e4f40fa8787c30df389409eb",
  "envs/cover_blocks.py": "db265b55c14e3d4fcac55f8de2717c23d6fefcbd57a1a87a8ed732aabb7addb8",
  "envs/rearrange_blocks.py": "28747cbe2b36581bdf92643b6fa1283c80ddad7d988860071f03bcbaa83b3a5b",
  "envs/blocks_ranking_try.py": "c736397b499877ab62f80894b3ee56179ffaffe94f4215f205352077b30bbf82",
  "envs/swap_T.py": "99d2ffced05298153a76d3bbe6a8f31c183e7c06b3eb91662f91a4c65877c866",
  "envs/observe_and_pickup.py": "b9fa7e0c37ed404bcd168b22d507f21e50f9368bd4e5ea9b532b1f8fb1da2b86",
  "envs/press_button.py": "c3cd5ad5369b7973cdf593ddddace58df97a4da1bdafc07dbb38f46adad35b09",
  "envs/utils/transforms.py": "b8ec2a27275868dc476ca1e2c2c8264fdc2f8a907278ed531b53d13e82b338ca",
  "envs/robot/robot.py": "c0a89268d2deb4ce6cae62977a9f5c798deea23ffd75c4a29821b7f8a397776e"
 },
 "5d8601c": {
  "envs/_base_task.py": "565b1dc8230fb82cb7c6f17c2d575d7a0fd74dadda04f6f23858857ede53e233",
  "envs/put_back_block.py": "c9b3a84566b434c6f73189d9ea7354851d3be48004569ad60675c11cc452d18d",
  "envs/swap_blocks.py": "9fc9e1256a334d560b3d8cf886adaaedce753b9ec9049abec5746a692a3ef9b4",
  "envs/battery_try.py": "5f2b1b66eb86f90ab43256905da98caf6ea8c645e4f40fa8787c30df389409eb",
  "envs/cover_blocks.py": "db265b55c14e3d4fcac55f8de2717c23d6fefcbd57a1a87a8ed732aabb7addb8",
  "envs/rearrange_blocks.py": "28747cbe2b36581bdf92643b6fa1283c80ddad7d988860071f03bcbaa83b3a5b",
  "envs/blocks_ranking_try.py": "f312e2c5a821963a1eac3ce5e9f8a9a330f3bfe120da7ca6caa54abdc57342ef",
  "envs/swap_T.py": "99d2ffced05298153a76d3bbe6a8f31c183e7c06b3eb91662f91a4c65877c866",
  "envs/observe_and_pickup.py": "f650565ca94b5a0cfabb4f076f1bc5f1144153f3ae0fec4826bef1b6699aea3c",
  "envs/press_button.py": "732c72c3a94b7c06e79c2d36aeb1ecde1c7d93dfacbe5e8074ca3b66201dbdd7",
  "envs/utils/transforms.py": "05e4365b4dd0ae70eabf800cb11d31b959422442edd4a78ed46db9d762e70139",
  "envs/robot/robot.py": "3962648e66039e8ec0eaea686cac853fb8eb34621e1c8815a4ed936ae0fac13e"
 },
 "25b56cf": {
  "envs/_base_task.py": "565b1dc8230fb82cb7c6f17c2d575d7a0fd74dadda04f6f23858857ede53e233",
  "envs/put_back_block.py": "c9b3a84566b434c6f73189d9ea7354851d3be48004569ad60675c11cc452d18d",
  "envs/swap_blocks.py": "9fc9e1256a334d560b3d8cf886adaaedce753b9ec9049abec5746a692a3ef9b4",
  "envs/battery_try.py": "5f2b1b66eb86f90ab43256905da98caf6ea8c645e4f40fa8787c30df389409eb",
  "envs/cover_blocks.py": "db265b55c14e3d4fcac55f8de2717c23d6fefcbd57a1a87a8ed732aabb7addb8",
  "envs/rearrange_blocks.py": "28747cbe2b36581bdf92643b6fa1283c80ddad7d988860071f03bcbaa83b3a5b",
  "envs/blocks_ranking_try.py": "f312e2c5a821963a1eac3ce5e9f8a9a330f3bfe120da7ca6caa54abdc57342ef",
  "envs/swap_T.py": "99d2ffced05298153a76d3bbe6a8f31c183e7c06b3eb91662f91a4c65877c866",
  "envs/observe_and_pickup.py": "f650565ca94b5a0cfabb4f076f1bc5f1144153f3ae0fec4826bef1b6699aea3c",
  "envs/press_button.py": "732c72c3a94b7c06e79c2d36aeb1ecde1c7d93dfacbe5e8074ca3b66201dbdd7",
  "envs/utils/transforms.py": "05e4365b4dd0ae70eabf800cb11d31b959422442edd4a78ed46db9d762e70139",
  "envs/robot/robot.py": "3962648e66039e8ec0eaea686cac853fb8eb34621e1c8815a4ed936ae0fac13e"
 },
 "d3be26a": {
  "envs/_base_task.py": "96fda674dcfefa7d18c3613f26a277ddffc1c0823d16c72a0775bf40757da076",
  "envs/put_back_block.py": "c9b3a84566b434c6f73189d9ea7354851d3be48004569ad60675c11cc452d18d",
  "envs/swap_blocks.py": "8dfad4b95df971e8cc75aff4035f2921e5ad2daec39a3ca30e686921de04cf64",
  "envs/battery_try.py": "5f2b1b66eb86f90ab43256905da98caf6ea8c645e4f40fa8787c30df389409eb",
  "envs/cover_blocks.py": "db265b55c14e3d4fcac55f8de2717c23d6fefcbd57a1a87a8ed732aabb7addb8",
  "envs/rearrange_blocks.py": "28747cbe2b36581bdf92643b6fa1283c80ddad7d988860071f03bcbaa83b3a5b",
  "envs/blocks_ranking_try.py": "c736397b499877ab62f80894b3ee56179ffaffe94f4215f205352077b30bbf82",
  "envs/swap_T.py": "99d2ffced05298153a76d3bbe6a8f31c183e7c06b3eb91662f91a4c65877c866",
  "envs/observe_and_pickup.py": "b9fa7e0c37ed404bcd168b22d507f21e50f9368bd4e5ea9b532b1f8fb1da2b86",
  "envs/press_button.py": "c3cd5ad5369b7973cdf593ddddace58df97a4da1bdafc07dbb38f46adad35b09",
  "envs/utils/transforms.py": "b8ec2a27275868dc476ca1e2c2c8264fdc2f8a907278ed531b53d13e82b338ca",
  "envs/robot/robot.py": "c0a89268d2deb4ce6cae62977a9f5c798deea23ffd75c4a29821b7f8a397776e"
 }
}
ROOTS = ["/workspace/FastWAM/resources/RMBench", "/workspace/FastWAM-memory2/resources/RMBench",
         "/workspace/RMBench", str(Path.home() / "RMBench"), "/opt/RMBench"] + sys.argv[1:]


def check(root: Path) -> dict:
    out = {"root": str(root), "files": {}, "matches": {}}
    try:
        out["git_head"] = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True,
                                         text=True, timeout=20).stdout.strip() or None
    except Exception as e:                       # noqa: BLE001
        out["git_head"] = None
    for f in KNOWN["7d1cdfc"]:
        p = root / f
        out["files"][f] = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
    for c, table in KNOWN.items():
        same = [f for f in table if table[f] and out["files"].get(f) == table[f]]
        out["matches"][c] = f"{len(same)}/{len(table)}"
    best = max(KNOWN, key=lambda c: int(out["matches"][c].split("/")[0]))
    out["best"] = best
    out["differs_from_best"] = [f for f in KNOWN[best] if out["files"].get(f) != KNOWN[best][f]]
    return out


def main():
    res = {"host": socket.gethostname(), "copies": []}
    for r in dict.fromkeys(ROOTS):
        root = Path(r)
        if (root / "envs" / "_base_task.py").exists():
            c = check(root)
            res["copies"].append(c)
            print(f"[rmb] {root}: git {c['git_head']}; matches {c['matches']}; best {c['best']}; differs {c['differs_from_best']}",
                  flush=True)
    if not res["copies"]:
        print("[rmb] no RMBench copy found under", ROOTS, flush=True)
    out = Path("/workspace/FastWAM-memory2/outputs/fullft")
    if not out.exists():
        out = Path("outputs/fullft")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"RMBENCH_VERSION_{res['host']}.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
