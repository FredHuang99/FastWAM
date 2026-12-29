"""12-30 (Opus; writer's alignment request v1, Q4 / Q5). Read-only, descriptive: what the event variant's record holds
around a pause, and whether every pause of the pause test was valid. No new episodes; reads closed_loop folders only.

Q4, per event-variant cell (ar2_prop_e30, the pause kept in memory = arm 'history' / '_vis'):
  dated_in_pause   episodes with at least one record entry whose event frame (entry[0]) lies in the injected frames
                   [F, F + k - 1], at ANY decision of the episode (also entries confirmed after the pause)
  written_in_pause episodes with an entry whose write (confirmation) frame (entry[3]) lies in [F, F + k - 1], whatever its
                   event frame (e.g. the earlier rule's 4-frame lag landing inside the pause)
  first_after      at the first decision after the pause (frame_id > F + k - 1): entries, entries dated in the pause
                   (= the slot share of e22_verdict / e5b.clock_share), and whether the record equals the omitted
                   arm's record at its first decision after the same point, entry by entry: (kind, arm) in order, and
                   also with event frames (the omitted arm numbers the frames after F from F on, so a kept-arm frame
                   f > F + k - 1 is compared as f - k)
  new              dated-in-pause entries without a twin in the omitted arm (same arm and kind, event frame within
                   +-10 of F), as e1_entries.py
Q5, per cell of both variants (kept and omitted arms): episodes finished, injections == 1, and each validity field of
  e1_verdict.episode (displacement < 1 cm, no task counter changed, active arm back within 0.05 rad): counts of failures
  and the worst value seen.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/q4_pause_check.py --out Q4_PAUSE_AUDIT_<machine>.json
Writes outputs/fullft/<out>.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

O = Path("/workspace/FastWAM-memory2/outputs/memory_v2/closed_loop")
F = Path("/workspace/FastWAM-memory2/outputs/fullft")
DISP, RETURN = 0.01, 0.05
CLOCK, EVENT = "ar2_clock_e30", "ar2_prop_e30"
# (variant, task, pause frames) -> (folder, kept label, omitted labels in order of preference)
CELLS = {
    (EVENT, "swap_blocks", 64): ("e1", f"{EVENT}_e1pause_vis", [f"{EVENT}_e1pause_hid"]),
    (EVENT, "swap_blocks", 256): ("e22", f"{EVENT}_p256_vis", [f"{EVENT}_p256_hid2"]),
    (EVENT, "swap_blocks", 1024): ("e22", f"{EVENT}_p1024_vis", [f"{EVENT}_p1024_hid2", f"{EVENT}_p1024_hid"]),
    (EVENT, "put_back_block", 64): ("e1", f"{EVENT}_e1pause_vis", [f"{EVENT}_e1pause_hid"]),
    (EVENT, "put_back_block", 256): ("e22", f"{EVENT}_p256_vis", [f"{EVENT}_p256_hid2", f"{EVENT}_p256_hid"]),
    (CLOCK, "swap_blocks", 64): ("e5", f"{CLOCK}_e1pause_vis", [f"{CLOCK}_e1pause_hid"]),
    (CLOCK, "swap_blocks", 256): ("e22", f"{CLOCK}_p256_vis", [f"{CLOCK}_p256_hid2"]),
    (CLOCK, "swap_blocks", 1024): ("e22", f"{CLOCK}_p1024_vis", [f"{CLOCK}_p1024_hid2"]),
    (CLOCK, "put_back_block", 64): ("e5", f"{CLOCK}_e1pause_vis", [f"{CLOCK}_e1pause_hid"]),
    (CLOCK, "put_back_block", 256): ("e22", f"{CLOCK}_p256_vis", [f"{CLOCK}_p256_hid2", f"{CLOCK}_p256_hid"]),
}


def rows(path: Path):
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []


def entries(x):
    return [e for e in (x.get("ledger") or []) if isinstance(e, (list, tuple)) and len(e) >= 3]


def load(d: Path):
    """One episode folder -> dict, or None if unfinished."""
    if not (d / "result.json").exists():
        return None
    r = json.loads((d / "result.json").read_text())
    st = rows(d / "stress.jsonl")
    dec = rows(d / "decisions.jsonl")
    return {"success": bool(r.get("success")), "stress": st, "decisions": dec}


def validity(ep):
    st = ep["stress"]
    out = {"injections": len(st)}
    if not st:
        out.update(valid=False, disp=None, counters=None, ret=None)
        return out
    s = st[0]
    disp, ret, cnt = s.get("displacement_m"), s.get("arm_return_rad"), s.get("counters_changed")
    out.update(disp=disp, ret=ret, counters=cnt,
               valid=len(st) == 1 and (disp if disp is not None else 1) < DISP and not cnt
               and (ret if ret is not None else 1) <= RETURN)
    return out


def first_after(dec, hi):
    for x in dec:
        if int(x.get("frame_id", -1)) > hi:
            return x
    return None


def event_cell(base: Path, kept: str, omitted: str, task: str, k_expected: int):
    kd, od = base / kept / "on" / task, base / omitted / "on" / task
    seeds = sorted(int(p.name[5:]) for p in kd.glob("seed_*") if p.name[5:].isdigit())
    c = Counter()
    ex, kinds, mism = [], Counter(), []
    for s in seeds:
        v = load(kd / f"seed_{s}")
        if v is None or not v["stress"]:
            continue
        h = load(od / f"seed_{s}")
        st = v["stress"][0]
        lo, k = int(st["frame"]), int(st["k"])
        hi = lo + k - 1
        c["episodes"] += 1
        c[f"k={k}"] += 1
        dated, written = {}, {}
        for x in v["decisions"]:
            for e in entries(x):
                key = (int(e[0]), int(e[1]), str(e[2]))
                conf = int(e[3]) if len(e) > 3 and e[3] is not None else None
                if lo <= key[0] <= hi:
                    dated[key] = conf
                if conf is not None and lo <= conf <= hi:
                    written[key] = conf
        hid_all = {(int(e[0]), int(e[1]), str(e[2])) for x in (h["decisions"] if h else []) for e in entries(x)}
        new = [k_ for k_ in dated if not any(t[1] == k_[1] and t[2] == k_[2] and abs(t[0] - lo) <= 10 for t in hid_all)]
        if dated:
            c["dated_in_pause"] += 1
            for (f, arm, kind), conf in dated.items():
                kinds[(kind, "active" if arm == int(st.get("active_arm", -9)) else "other")] += 1
        if new:
            c["new"] += 1
        if written:
            c["written_in_pause"] += 1
        fa = first_after(v["decisions"], hi)
        same_ka = same_exact = None
        if fa is not None:
            ent = entries(fa)
            c["first_after_found"] += 1
            if any(lo <= int(e[0]) <= hi for e in ent):
                c["first_after_has_pause_entry"] += 1
            c["first_after_entries_total"] += len(ent)
            if h:
                hfa = first_after_hidden(h["decisions"], lo, int(fa.get("frame_id")) - k)
                if hfa is not None:
                    ka_v = [(str(e[2]), int(e[1])) for e in ent]
                    ka_h = [(str(e[2]), int(e[1])) for e in entries(hfa)]
                    same_ka = ka_v == ka_h
                    ex_v = [(str(e[2]), int(e[1]), int(e[0]) if int(e[0]) < lo else int(e[0]) - k) for e in ent]
                    ex_h = [(str(e[2]), int(e[1]), int(e[0])) for e in entries(hfa)]
                    same_exact = ex_v == ex_h
                    c["compared"] += 1
                    c["same_kind_arm"] += bool(same_ka)
                    c["same_exact"] += bool(same_exact)
                    c["same_set_exact"] += bool(sorted(ex_v) == sorted(ex_h))
                    # 12-30 v2: also compare after dropping the kept arm's entries dated in the pause and keeping only
                    # entries confirmed before the omitted arm's decision frame (mapped), to see what differs
                    if not same_exact and len(mism) < 8:
                        rel = lambda e, kk: [str(e[2]), int(e[1]), int(e[0]) - lo, (int(e[3]) - lo) if len(e) > 3 and e[3] is not None else None]
                        mism.append({"seed": s, "kept_frame": int(fa.get("frame_id")), "omitted_frame": int(hfa.get("frame_id")),
                                     "kept": [rel(e, k) for e in ent], "omitted": [rel(e, k) for e in entries(hfa)],
                                     "omitted_frames_near": [int(x.get("frame_id", -1)) for x in h["decisions"]
                                                             if lo - 24 <= int(x.get("frame_id", -1)) <= lo + 24],
                                     "kept_frames_near": [int(x.get("frame_id", -1)) for x in v["decisions"]
                                                          if lo - 24 <= int(x.get("frame_id", -1)) <= hi + 24]})
        if dated or written or (same_ka is False) or (same_exact is False):
            if len(ex) < 60:
                ex.append({"seed": s, "pause": [lo, hi], "active_arm": st.get("active_arm"),
                           "dated": [[kk[2], kk[1], kk[0] - lo, None if cf is None else cf - lo] for kk, cf in sorted(dated.items())],
                           "written": [[kk[2], kk[1], kk[0] - lo, cf - lo] for kk, cf in sorted(written.items())],
                           "new": [[kk[2], kk[1], kk[0] - lo] for kk in sorted(new)],
                           "first_after_frame": None if fa is None else int(fa.get("frame_id")),
                           "same_kind_arm": same_ka, "same_exact": same_exact,
                           "success_kept": v["success"], "success_omitted": h["success"] if h else None})
    return {"kept": kept, "omitted": omitted, "counts": dict(c), "kinds": {f"{a}|{b}": n for (a, b), n in kinds.items()},
            "episodes_listed": ex, "mismatch_examples": mism}


def first_after_hidden(dec, lo, target_frame):
    """The omitted arm's decision at the same point: the first one with frame_id >= the kept arm's frame - k (>= lo)."""
    for x in dec:
        f = int(x.get("frame_id", -1))
        if f >= max(lo, target_frame):
            return x
    return None


def valid_cell(base: Path, label: str, task: str):
    d = base / label / "on" / task
    c = Counter()
    worst = {"disp": 0.0, "ret": 0.0}
    bad = []
    for p in sorted(d.glob("seed_*")):
        ep = load(p)
        if ep is None:
            c["unfinished"] += 1
            continue
        c["finished"] += 1
        v = validity(ep)
        if v["injections"] != 1:
            c["injections_not_1"] += 1
        if v["disp"] is None or v["disp"] >= DISP:
            c["disp_fail"] += 1
        if v["counters"]:
            c["counter_fail"] += 1
        if v["ret"] is None or v["ret"] > RETURN:
            c["return_fail"] += 1
        if not v["valid"]:
            c["invalid"] += 1
            bad.append({"seed": p.name, **{x: v[x] for x in ("injections", "disp", "counters", "ret")}})
        if v["disp"] is not None:
            worst["disp"] = max(worst["disp"], float(v["disp"]))
        if v["ret"] is not None:
            worst["ret"] = max(worst["ret"], float(v["ret"]))
        if ep["stress"]:
            c[f"k={int(ep['stress'][0].get('k', -1))}"] += 1
            c[f"arm={ep['stress'][0].get('arm')}"] += 1
            c[f"inject={ep['stress'][0].get('inject')}"] += 1
    return {"label": label, "counts": dict(c), "worst_disp_m": worst["disp"], "worst_return_rad": worst["ret"],
            "invalid_episodes": bad[:20]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(O))
    ap.add_argument("--out", default="Q4_PAUSE_AUDIT.json")
    ap.add_argument("--outdir", default=str(F))
    args = ap.parse_args()
    root, fdir = Path(args.root), Path(args.outdir)
    out = {"what": __doc__.split("\n")[0], "event": {}, "validity": {}}
    for (var, task, L), (folder, kept, omitted_list) in CELLS.items():
        base = root / folder
        name = f"{var}|{task}|{L}"
        if not (base / kept / "on" / task).is_dir():
            out["validity"][name] = "kept arm not on this machine"
            print(f"{name}: kept arm {kept} not here")
            continue
        omitted = next((o for o in omitted_list if (base / o / "on" / task).is_dir()), omitted_list[0])
        val = {"kept": valid_cell(base, kept, task), "omitted": valid_cell(base, omitted, task)}
        out["validity"][name] = val
        print(f"{name}: kept {val['kept']['counts']} worst disp {val['kept']['worst_disp_m']:.4f} m ret "
              f"{val['kept']['worst_return_rad']:.4f} rad | omitted ({omitted}) {val['omitted']['counts']} worst disp "
              f"{val['omitted']['worst_disp_m']:.4f} m ret {val['omitted']['worst_return_rad']:.4f} rad")
        if var == EVENT:
            ev = event_cell(base, kept, omitted, task, L)
            out["event"][name] = ev
            print(f"  record: {ev['counts']} kinds {ev['kinds']}")
            for e in ev["mismatch_examples"][:4]:
                print(f"    MISMATCH {e}")
    fdir.mkdir(parents=True, exist_ok=True)
    (fdir / args.out).write_text(json.dumps(out, indent=1) + "\n")
    print(f"wrote {fdir / args.out}")


if __name__ == "__main__":
    main()
