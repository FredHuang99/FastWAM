#!/usr/bin/env python3
"""Plan v24 diagnostic 22 (tonight-doc section 3; Fable 12-07), described only, written 12-07 01:4x (Opus) before any of
its numbers was computed. Read-only, CPU (A40: the episodes are there).

Question: the co-trained T-block models put each block within 0.2-1.2 cm but up to 15-18.5 deg off -- does the angle
error come from "putting it down where frame 0 says" (a coarse cue), or did the block turn in the hand?
Episodes: the co-trained models' existing object-logged episodes -- joint4 e30 scenes 1-50 (closed_loop/swaptdiag,
joint4_e30) and swapT_joint3_s18 e30 scenes 51-100 (closed_loop/swaptdiag, swapT_joint3_s18_e30_from51).
Per placed block (placed by arm A = the arm that lifted it, swapT_split.measure; B = the other arm):
  jia (甲)  how far the block ended from the required orientation (the other block's start): swapT_split's 3-D angle,
           and the same as a yaw difference (the angle in the table plane), used for the comparison with yi.
  yi  (乙)  had A put it down with the release pose diagnostic 5(d)'s map reads from B's readings at B's own grasp
           (SWAPT_RELEASE_MAP.json: 5(d)'s linear map fitted on all 50 demos, on the 5090), how far off would the block
           be: yaw(predicted hand at release) + (block yaw - hand yaw at A's grasp) - yaw(required).
  bing (丙) how much the block turned in A's hand from A's grasp to A's release: the change of (block yaw - hand yaw).
  Grasp / release = A's first gripper close (< 0.35 after > 0.65) / first opening after it, on the COMMANDED gripper
  (target[6] / target[13], our event rule's gripper part, as obs_grasp.py; physical_after only where a row has no
  target); hand pose = ee_after (the getter the demos' poses came from).
  12-07 02:3x fix (Opus): the first run (A40 02:02) read physical_after and measured 0 of 200 blocks ("a reading
  missing" everywhere). [inferred] a held T block stops the physical fingers above 0.35, so no close was ever found;
  the commanded gripper does go below 0.35 (the event rule reads it). Each row now names what was missing, and the
  output counts, per item, the episodes whose first close was found on the command vs on the physical fingers. Yaw = the heading in the
  table plane of the body axis that is most horizontal at A's grasp (hand) / in the block's start pose (block); the
  base-frame offset of each arm cancels in every difference above.
Written before (tonight-doc, [measured] / [inferred]): joint4's block put down first has a median angle error of 7.4 deg
(15 of 50 >= 12 deg, 3 >= 15 deg); [inferred] yi's median below 3 deg and clearly below jia; bing's median below 3 deg.
Decision tree (plan v24b part 5 section 4): yi's median < 3 deg AND below jia's (yaw, all placed blocks) -> card 49
opens; otherwise card 49 is not opened (the H100 takes the fallback) and the result goes to the FableQueue.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/diag22_swapT.py   -> outputs/fullft/DIAG22.json
  ... --selftest
"""
from __future__ import annotations

import importlib.util
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = Path("/workspace/FastWAM-memory2")
O = R / "outputs/memory_v2/closed_loop"
F = R / "outputs/fullft"
MAP = [F / "SWAPT_RELEASE_MAP.json", F / "relay_in/swapT_map/SWAPT_RELEASE_MAP.json"]
ITEMS = [("swaptdiag", "joint4_e30"), ("swaptdiag", "swapT_joint3_s18_e30_from51")]
SIDES = ("left", "right")


def _module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rotm(q):
    w, x, y, z = q
    n = math.sqrt(w * w + x * x + y * y + z * z) or 1.0
    w, x, y, z = w / n, x / n, y / n, z / n
    return [[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
            [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
            [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]]


def flat_axis(q):
    """Index of the body axis with the smallest vertical component."""
    m = rotm(q)
    return min(range(3), key=lambda k: abs(m[2][k]))


def yaw(q, k):
    m = rotm(q)
    return math.degrees(math.atan2(m[1][k], m[0][k]))


def wrap(a):
    return (a + 180.0) % 360.0 - 180.0


def gripper_events(g):
    opened, c = False, None
    for t, v in enumerate(g):
        if v is None:
            continue
        if c is None:
            if v > 0.65:
                opened = True
            elif opened and v < 0.35:
                c = t
        elif v > 0.65:
            return c, t
    return c, None


GRIP_CHECK = {}


def grip_series(acts, s, physical=False):
    """Gripper of arm s per executed target: the command (target[6] / [13]); physical_after where there is no target."""
    col = 6 if s == "left" else 13
    out = []
    for r in acts:
        t, p = r.get("target") or [], r.get("physical_after") or []
        if not physical and len(t) >= 14:
            out.append(float(t[col]))
        else:
            out.append(float(p[col]) if len(p) >= 14 else None)
    return out


def predict(arm_map, x7):
    """Release pose of the mapped arm from the other arm's 7-d pose (5(d)'s sign alignment, intercept)."""
    ref = arm_map["ref_quat"]
    q = list(x7[3:7])
    if sum(a * b for a, b in zip(q, ref)) < 0:
        q = [-v for v in q]
    xa = list(x7[:3]) + q + [1.0]
    pos = [sum(xa[i] * arm_map["W_pos"][i][j] for i in range(8)) for j in range(3)]
    qq = [sum(xa[i] * arm_map["W_quat"][i][j] for i in range(8)) for j in range(4)]
    n = math.sqrt(sum(v * v for v in qq)) or 1.0
    return pos, [v / n for v in qq]


def block_rows(d: Path, sp, relmap):
    m = sp.measure(d)
    if not m or "why" in m:
        return []
    acts = sp.rows(d / "executed_actions.jsonl")
    quat = [(r.get("objects_after") or {}).get("_quat") or {} for r in acts]
    ee = [r.get("ee_after") or {} for r in acts]
    grip = {s: grip_series(acts, s) for s in SIDES}
    ev = {s: gripper_events(grip[s]) for s in SIDES}
    GRIP_CHECK.setdefault(d.parent.parent.parent.name, []).append(
        {s: [ev[s][0] is not None, gripper_events(grip_series(acts, s, physical=True))[0] is not None] for s in SIDES})
    other = {"T_block1": "T_block2", "T_block2": "T_block1"}
    placed = [b for b in sp.BLOCKS if m[b].get("lifted") and m[b].get("down_at") is not None and m[b].get("lifted_by")]
    order = sorted(placed, key=lambda b: m[b]["down_at"])
    out = []
    for b in placed:
        A = m[b]["lifted_by"]
        B = "right" if A == "left" else "left"
        ga, ra = ev[A]
        gb, _ = ev[B]
        row = {"seed": d.name.split("_", 1)[1], "block": b, "arm": A, "first": b == order[0], "success": m["success"],
               "jia_angle_3d": m[b].get("ang_err_deg")}
        q0b, q0o, qfin = quat[0].get(b), quat[0].get(other[b]), quat[-1].get(b)
        miss = [n for n, v in (("A grasp", ga), ("A release", ra), ("B grasp", gb)) if v is None]
        miss += [n for n, v in (("block start quat", q0b), ("other block start quat", q0o), ("block final quat", qfin)) if not v]
        if not miss:
            miss += [n for n, v in (("A hand at grasp", ee[ga].get(A)), ("A hand at release", ee[ra].get(A)),
                                    ("B hand at grasp", ee[gb].get(B)), ("block quat at A grasp", quat[ga].get(b)),
                                    ("block quat at A release", quat[ra].get(b))) if not v]
        if miss:
            row["why"] = "a reading missing: " + ", ".join(miss)
            out.append(row)
            continue
        kb = flat_axis(q0b)
        kh = flat_axis(ee[ga][A][3:7])
        target = yaw(q0o, kb)
        rel_g = wrap(yaw(quat[ga][b], kb) - yaw(ee[ga][A][3:7], kh))
        rel_r = wrap(yaw(quat[ra][b], kb) - yaw(ee[ra][A][3:7], kh))
        row["jia_yaw"] = round(abs(wrap(yaw(qfin, kb) - target)), 1)
        row["bing_in_hand_turn"] = round(abs(wrap(rel_r - rel_g)), 1)
        pos, qh = predict(relmap["arms"][A], ee[gb][B][:7])
        row["yi_record_map"] = round(abs(wrap(yaw(qh, kh) + rel_g - target)), 1)
        row["hand_at_release_vs_map_deg"] = round(abs(wrap(yaw(ee[ra][A][3:7], kh) - yaw(qh, kh))), 1)
        row["hand_at_release_vs_map_cm"] = round(100 * math.dist(ee[ra][A][:3], pos), 1)
        row["frames"] = {"A_grasp": ga, "A_release": ra, "B_grasp": gb}
        out.append(row)
    return out


def summary(rows):
    def med(k, sel):
        v = [r[k] for r in sel if r.get(k) is not None]
        return {"n": len(v), "median": round(statistics.median(v), 1) if v else None,
                "ge_12": sum(x >= 12 for x in v), "ge_15": sum(x >= 15 for x in v)}
    out = {}
    for name, sel in (("all_blocks", rows), ("first_placed", [r for r in rows if r["first"]]),
                      ("later_placed", [r for r in rows if not r["first"]])):
        ok = [r for r in sel if "why" not in r]
        out[name] = {"blocks": len(sel), "measured": len(ok), **{k: med(k, ok) for k in (
            "jia_angle_3d", "jia_yaw", "yi_record_map", "bing_in_hand_turn", "hand_at_release_vs_map_deg",
            "hand_at_release_vs_map_cm")}}
    return out


def run():
    relmap = next((json.loads(p.read_text()) for p in MAP if p.exists()), None)
    if relmap is None:
        return {"verdict": "WAIT (SWAPT_RELEASE_MAP.json not here: the 5090's swapT_relmap_5090.py)"}
    sp = _module("swapT_split", "swapT_split.py")
    rows = []
    for folder, label in ITEMS:
        root = O / folder / label / "on" / "swap_T"
        for d in sorted(root.glob("seed_*")) if root.exists() else []:
            if d.name.split("_", 1)[1].isdigit():
                rows += [dict(r, item=f"{folder}:{label}") for r in block_rows(d, sp, relmap)]
    s = summary(rows)
    s["why_counts"] = dict(Counter(r["why"] for r in rows if "why" in r))
    s["first_close_found"] = {k: {"episodes": len(v), **{f"{side}_{how}": sum(e[side][i] for e in v)
                                  for side in SIDES for i, how in enumerate(("command", "physical"))}}
                              for k, v in GRIP_CHECK.items()}
    a = s["all_blocks"]
    yi, jia, bing = a["yi_record_map"]["median"], a["jia_yaw"]["median"], a["bing_in_hand_turn"]["median"]
    out = {"run": "plan v24 diagnostic 22 (described): where the T-block angle error comes from",
           "map": {k: relmap["arms"][k]["loo_check"] for k in relmap.get("arms", {})}, "items": ITEMS,
           "summary": s, "rows": rows}
    out["expectation_written_before"] = {
        "yi median < 3 deg and clearly below jia (all blocks, yaw)": (yi is not None and jia is not None and yi < 3 and yi < jia),
        "bing median < 3 deg": bing is not None and bing < 3}
    out["card49_condition"] = bool(yi is not None and jia is not None and yi < 3 and yi < jia)
    out["verdict"] = "DESCRIBED" if a["measured"] >= 50 else f"PARTIAL ({a['measured']} measured blocks)"
    return out


def selftest():
    import tempfile
    def qz(deg):
        h = math.radians(deg) / 2
        return [math.cos(h), 0.0, 0.0, math.sin(h)]
    # identity map for the left arm: predicted release = B's pose (W = [I; 0])
    W_pos = [[1.0 if i == j else 0.0 for j in range(3)] for i in range(8)]
    W_q = [[1.0 if i == j + 3 else 0.0 for j in range(4)] for i in range(8)]
    relmap = {"arms": {s: {"ref_quat": [1, 0, 0, 0], "W_pos": W_pos, "W_quat": W_q, "loo_check": {}} for s in SIDES}}
    pos, q = predict(relmap["arms"]["left"], [0.1, 0.2, 0.3] + qz(30))
    assert abs(pos[0] - 0.1) < 1e-9 and abs(yaw(q, 0) - 30) < 1e-6, (pos, q)
    assert abs(wrap(190) + 170) < 1e-9 and flat_axis(qz(10)) in (0, 1)

    class SP:
        BLOCKS = ("T_block1", "T_block2")

        @staticmethod
        def measure(d):
            return {"success": False, "T_block1": {"lifted": True, "down_at": 6, "lifted_by": "left", "ang_err_deg": 9.0},
                    "T_block2": {"lifted": True, "down_at": 9, "lifted_by": "right", "ang_err_deg": 2.0}}

        @staticmethod
        def rows(p):
            return ACTS
    # block1 starts at yaw 0, block2 at yaw 40. Left grasps block1 at t=2 (hand yaw 10), turns it 3 deg in hand,
    # releases at t=6 with hand yaw 47 -> block yaw 47 - 10 + 3 = 40 + ... ; right grasps block2 at t=3 (hand yaw 40)
    ACTS = []
    for t in range(10):
        gl = 1.0 if t < 2 or t >= 6 else 0.0
        gr = 1.0 if t < 3 or t >= 9 else 0.0
        hl = 10 if t < 4 else 47
        b1 = 0 if t < 2 else (hl - 10 + (3 if t >= 5 else 0))
        ACTS.append({"objects_after": {"_quat": {"T_block1": qz(b1), "T_block2": qz(40)}},
                     "ee_after": {"left": [0, 0, 0] + qz(hl), "right": [0, 0, 0] + qz(40)},
                     "target": [0] * 6 + [gl] + [0] * 6 + [gr],
                     "physical_after": [0] * 6 + [max(gl, 0.5)] + [0] * 6 + [max(gr, 0.5)]})
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "seed_1"
        d.mkdir()
        rows = block_rows(d, SP, relmap)
    r1 = next(r for r in rows if r["block"] == "T_block1")
    # final block1 yaw = 47 - 10 + 3 = 40 -> jia_yaw 0; required = block2 start 40; in-hand turn 3;
    # map: predicted hand yaw = B's grasp hand yaw 40 -> 40 + (0 - 10) - 40 = -10 -> yi 10
    assert r1["jia_yaw"] == 0.0 and r1["bing_in_hand_turn"] == 3.0 and r1["yi_record_map"] == 10.0, r1
    assert r1["first"] is True
    # the old reading (physical fingers, held block stops them at 0.5) finds no close; the command does
    assert gripper_events(grip_series(ACTS, "left", physical=True)) == (None, None)
    assert gripper_events(grip_series(ACTS, "left")) == (2, 6)
    for a_ in ACTS:
        a_.pop("target")
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "seed_1"
        d.mkdir()
        rows = block_rows(d, SP, relmap)
    assert all(r["why"].startswith("a reading missing: A grasp") for r in rows), rows
    print("SELFTEST PASS")
    return 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    out = run()
    path = F / "DIAG22.json"
    path.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, default=str)[:3000])
    print(f"DIAG22: {out['verdict']}; card 49 condition {out.get('card49_condition')} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
