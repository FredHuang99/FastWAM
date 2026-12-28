"""v7 figure request items 2 and 4 (12-28, Opus): read the closed-loop reruns made with the capture camera (MWAM_CAPTURE=1,
sim_adapter.py) and pick their frames. CPU, read-only for the episodes; writes previews and outputs/fullft/V7_REP.json.

Item 4  closed_loop/v7cap/ar2_{clock,prop}_e30_p1024_vis_cap/on/swap_blocks/seed_<s>/ (E22a's scene, pause 1024 shown,
        E1's injection point): success and E22a's failure class (e5_verdict.finished); the injection (stress.jsonl);
        gripper / end-effector events of the executed targets (fullft.events.detect, rule A); the first decision after
        the pause: its frame, history_ids and every ledger entry [frame, arm, kind, confirmed, ordinal] (the clock
        model's 32 clock slots / the event model's records), how many fall inside the pause; the pause's simulated
        seconds (k x median physics steps per target x physics timestep, executed_actions.jsonl)
Item 2  closed_loop/v7cap/obs_ar_e30_cap/on/observe_and_pickup/seed_*/ (MWAM_OBJECT_LOG=1): obs_split.episode per scene
        (picked wrong / nothing / moved before the wall / success), the target and lifted candidates' model names,
        the first executed target at which the wrongly lifted object is >= 5 cm up
Captures: capture.jsonl maps each PNG (c<n>.png) to the policy frame id at that moment (several PNGs with one frame
id = frames injected by the pause). Previews (320 x 240 JPEG) of the frames listed under "frames" go to
outputs/memory_v2/v7shots/rep_preview/<label>/<seed>/.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
R = Path(os.environ.get("MWAM_R", "/workspace/FastWAM-memory2"))
O = R / "outputs/memory_v2/closed_loop/v7cap"
F = R / "outputs/fullft"
P = R / "outputs/memory_v2/v7shots/rep_preview"


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rows(p):
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def preview(src, dst, size=(320, 240)):
    try:
        from PIL import Image
        im = Image.open(src).convert("RGB")
        im.thumbnail(size)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, quality=85)
    except Exception as e:                            # noqa: BLE001
        print(f"  preview {src}: {type(e).__name__}: {e}")


def captures(d):
    """policy frame id -> [capture n, ...] in order."""
    out = {}
    for x in rows(d / "capture.jsonl"):
        out.setdefault(int(x["frame_id"]), []).append(int(x["n"]))
    return out


def swap_episode(d, e5):
    import numpy as np
    from fastwam.fullft.events import EventRule, detect
    res = json.loads((d / "result.json").read_text()) if (d / "result.json").exists() else {}
    st = rows(d / "stress.jsonl")
    ex = rows(d / "executed_actions.jsonl")
    g = np.asarray([[r["command_echo_before"][6], r["command_echo_before"][13]] for r in ex], dtype=np.float64)
    pos = np.asarray([[r["ee_before"]["left"][:3], r["ee_before"]["right"][:3]] for r in ex], dtype=np.float64) \
        if ex and ex[0].get("ee_before") else None
    evs = [{"kind": e["kind"], "arm": int(e["arm"]), "frame": int(e["frame"])} for e in detect(g, pos, EventRule())] \
        if pos is not None and len(g) else []
    steps = [r["physics_steps"] for r in ex if r.get("physics_steps")]
    dt = next((r["physics_timestep"] for r in ex if r.get("physics_timestep")), None)
    out = {"success": bool(res.get("success")), "termination": res.get("termination"), "stress": st[:1], "events": evs,
           "targets_executed": len(ex), "physics_steps_per_target_median": statistics.median(steps) if steps else None,
           "physics_timestep": dt}
    if st and steps and dt:
        out["pause_seconds"] = int(st[0]["k"]) * statistics.median(steps) * float(dt)
    lo = int(st[0]["frame"]) if st else None
    hi = lo + int(st[0]["k"]) - 1 if st else None
    after = next((x for x in rows(d / "decisions.jsonl") if hi is not None and int(x["frame_id"]) > hi), None)
    if after:
        led = after.get("ledger") or []
        out["first_decision_after_pause"] = {
            "frame_id": after["frame_id"], "history_ids": after.get("history_ids"), "ledger": led,
            "ledger_in_pause": sum(1 for e in led if lo <= int(e[0]) <= hi), "ledger_entries": len(led),
            "history_in_pause": sum(1 for i in after.get("history_ids") or [] if lo <= int(i) <= hi)}
    return out


def main():
    e5 = module("e5_verdict", "e5_verdict.py")
    osp = module("obs_split", "obs_split.py")
    rep = {"run": "v7 items 2 / 4: capture reruns (described)", "swap": {}, "find_same": []}
    for lab in ("ar2_clock_e30_p1024_vis_cap", "ar2_prop_e30_p1024_vis_cap"):
        for d in sorted((O / lab / "on" / "swap_blocks").glob("seed_*")):
            ep = swap_episode(d, e5)
            seed = int(d.name.split("_")[1])
            fin = e5.finished(O, lab, "swap_blocks", [seed])
            ep["class"] = fin.get(seed, (None, None))[1] if fin else None
            caps = captures(d)
            ep["captures"] = sum(len(v) for v in caps.values())
            want = {0} | {e["frame"] for e in ep["events"]}
            if ep["stress"]:
                f0 = int(ep["stress"][0]["frame"])
                want |= {f0, f0 + 1}
            fd = ep.get("first_decision_after_pause") or {}
            if fd:
                want.add(int(fd["frame_id"]))
            frames = {}
            for f in sorted(want):
                ns = caps.get(f) or []
                if ns:
                    frames[f] = ns[0]
                    preview(d / "capture" / f"c{ns[0]:05d}.png", P / lab / d.name / f"f{f:05d}_c{ns[0]:05d}.jpg")
            if ep["stress"]:                         # three frames inside the pause (start / middle / end)
                f0 = int(ep["stress"][0]["frame"])
                ns = caps.get(f0) or []
                for q, n in (("start", ns[1] if len(ns) > 1 else None), ("mid", ns[len(ns) // 2] if ns else None),
                             ("end", ns[-1] if ns else None)):
                    if n is not None:
                        preview(d / "capture" / f"c{n:05d}.png", P / lab / d.name / f"pause_{q}_c{n:05d}.jpg")
                ep["pause_captures"] = len(ns)
            ep["frames"] = frames
            rep["swap"][f"{lab}/{d.name}"] = ep
            print(f"{lab} {d.name}: success {ep['success']} class {ep['class']}; pause {ep['stress'][:1]}; "
                  f"first decision after {fd.get('frame_id')} ledger {fd.get('ledger_in_pause')}/{fd.get('ledger_entries')} "
                  f"in pause; seconds {ep.get('pause_seconds')}; captures {ep['captures']}", flush=True)
    for d in sorted(list((O / "obs_ar_e30_cap" / "on" / "observe_and_pickup").glob("seed_*")) +
                    list((O / "obs_ar_e30_cap2" / "on" / "observe_and_pickup").glob("seed_*"))):
        lab = d.parts[-4]
        if not (d / "OBJECTS_META.json").exists():
            continue
        e = osp.episode(d, 0.05)
        caps = captures(d)
        e["captures"] = sum(len(v) for v in caps.values())
        lift_at = None
        if e["class"].startswith("lifted another"):
            i = next(x for x in e["lifted"] if x != e["target"])
            z0 = None
            for r in rows(d / "executed_actions.jsonl"):
                p = ((r.get("objects_after") or {}).get("_actors") or {}).get(f"object[{i}]")
                if p is None:
                    continue
                z0 = float(p[2]) if z0 is None else z0
                if float(p[2]) - z0 >= 0.05:
                    lift_at = int(r["completed_target_id"]) - 1
                    break
            for f in (0, lift_at):
                if f is not None and caps.get(f):
                    preview(d / "capture" / f"c{caps[f][0]:05d}.png", P / lab / d.name / f"f{f:05d}.jpg")
        e["wrong_lifted_frame"] = lift_at
        e["label"] = lab
        # item 11: the first executed target after which the scene holds the wall (object record '_actors' has 'wall'),
        # and the task's get_obs_cnt there (envs/observe_and_pickup.py: check_success adds the wall at its 20th call)
        for r in rows(d / "executed_actions.jsonl"):
            oa = r.get("objects_after") or {}
            if "wall" in (oa.get("_actors") or {}):
                e["wall_first_target"] = int(r["completed_target_id"]) - 1
                e["wall_get_obs_cnt"] = (oa.get("_flags") or {}).get("get_obs_cnt")
                e["wall_physics_step_id"] = r.get("physics_step_id")
                break
        rep["find_same"].append(e)
        print(f"{lab} {d.name}: {e['class']}; target {e['target']} {e['names'][e['target']] if e['names'] and e['target'] is not None else ''}; "
              f"lifted {e['lifted']} {[e['names'][i] for i in e['lifted']] if e['names'] else ''}; lift frame {lift_at}", flush=True)
    (F / "V7_REP.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    P.mkdir(parents=True, exist_ok=True)
    (P / "V7_REP.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print("written outputs/fullft/V7_REP.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
