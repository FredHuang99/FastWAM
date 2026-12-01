"""Plan v23 card 40 (12-01, Opus): checks of the generated press_button scenes BEFORE any cache is built (tonight-doc
6.4; card 8's set adapted to press_button, the adaptations fixed here before any generated scene exists). CPU.
Only the TOP-LEVEL "pass" counts.
  1 pairs: the training set holds exactly QUOTA expert-successful scenes for each of the 45 count pairs (N1 1-9,
    N2 1..10-N1), all saved; the probe set one scene for each N1 in 1-8 (pairs read from the environment, cards.jsonl)
  2 presses: in every generated demo (training and probe) the events by press_fast's writer (PRESS_FAST_RULE.json,
    fullft.events.detect) give, per button (the button nearest the pressing end-effector at the press, 5 cm at most, as
    press_told_text.py), exactly N1 presses on the left button, N2 on the middle one and one on the check button
  3 frames: the frame count depends on N1 + N2, and the generated pairs are uniform while the official demos follow
    the environment's draw, so the medians are compared per N1 + N2 (each sum with >= 3 official demos): generated
    median within +-10 % of the official one in every such sum (card 8: +-10 % of the median)
  4 expert success: kept / (kept + expert failed) of the generated training set within +-10 points of the official
    rate (50 kept from seed 0 to the largest official seed; card 8's rule; skipped seeds are not tries)
  5 head camera: median frame-0 brightness of the generated training set inside the official [min, max] (card 8)
  6 render: card 8's render gate on the official seeds re-generated with the current code (GEN_CHECK_RENDER.json,
    gen_check.py --gate background, the gate the user approved for generated scenes on 11-24)
Writes the events file of the generated demos (keys press_button/gen_pb_<seed>, probe gen_pbp_<seed>; the rule field
of press_fast's file) and PRESS_GEN_CHECK.json; prints PRESS GEN CHECK PASS / FAIL.
  PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/press_gen_check.py --train <dir> --probe <dir> --official <dir> \
      --rule outputs/fullft/PRESS_FAST_RULE.json --render <GEN_CHECK_RENDER.json> --events-out <file> --out <json>
(<dir> = .../demo_clean/press_button/aloha_agilex)
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts/memory_v2/press"))
BUTTON_X = (-0.15, 0.0, 0.15)
UNCLEAR = 0.05
PAIRS = [(a, b) for a in range(1, 10) for b in range(1, 11 - a)]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def kept_pairs(folder: Path):
    """seed -> (n1, n2) for the kept seeds whose episode was saved; order = seed.txt order (episode index)."""
    seeds = [int(x) for x in (folder / "seed.txt").read_text().split()] if (folder / "seed.txt").exists() else []
    pair, failed = {}, 0
    if (folder / "cards.jsonl").exists():
        for x in map(json.loads, (folder / "cards.jsonl").read_text().splitlines()):
            if x["status"] == "kept":
                pair[int(x["seed"])] = (int(x["n1"]), int(x["n2"]))
            elif x["status"] == "expert failed":
                failed += 1
    out = []
    for i, s in enumerate(seeds):
        f = folder / "data" / f"episode_{i:07d}.hdf5"
        if f.exists() and s in pair:
            out.append((s, pair[s], f))
    return out, failed


def presses(es, detect, rule, path):
    grip, pos = es.read_demo(path)
    evs = detect(grip, pos, rule)
    n, problems = [0, 0, 0], []
    for e in evs:
        if e.get("kind") != "bottom":
            continue
        x = float(pos[min(int(e["frame"]), len(pos) - 1)][int(e["arm"])][0])
        k = min(range(3), key=lambda i: abs(x - BUTTON_X[i]))
        if abs(x - BUTTON_X[k]) > UNCLEAR:
            problems.append(f"press at x {x:.3f} near no button")
        n[k] += 1
    return evs, n, problems, len(pos)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", required=True)
    ap.add_argument("--probe", required=True)
    ap.add_argument("--official", required=True)
    ap.add_argument("--rule", required=True)
    ap.add_argument("--render", required=True)
    ap.add_argument("--events-out", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--quota", type=int, default=8)
    ap.add_argument("--no-images", action="store_true", help="tests only: skip check 5")
    args = ap.parse_args()
    from fastwam.fullft.events import EventRule, detect
    es = load("events_stats", REPO / "scripts/fullft/events_stats.py")
    r = json.loads(Path(args.rule).read_text())
    rule = EventRule(**{k: float(r[k]) for k in ("delta", "min_path", "provisional") if k in r})
    checks, episodes = {}, {}

    train, failed = kept_pairs(Path(args.train))
    probe, _ = kept_pairs(Path(args.probe))
    c = Counter(p for _, p, _ in train)
    pn1 = Counter(p[0] for _, p, _ in probe)
    checks["1_pairs"] = {"train_scenes": len(train), "pairs_present": len(c), "min_per_pair": min(c.values()) if c else 0,
                         "max_per_pair": max(c.values()) if c else 0,
                         "missing_pairs": [list(p) for p in PAIRS if c.get(p, 0) < args.quota],
                         "probe_scenes": len(probe), "probe_n1": sorted(pn1),
                         "pass": all(c.get(p, 0) == args.quota for p in PAIRS) and len(train) == 45 * args.quota
                         and sorted(pn1) == list(range(1, 9)) and len(probe) == 8}

    bad, frames_gen = [], defaultdict(list)
    for tag, rows in (("gen_pb", train), ("gen_pbp", probe)):
        for s, (n1, n2), f in rows:
            evs, n, problems, length = presses(es, detect, rule, f)
            episodes[f"press_button/{tag}_{s}"] = evs
            if tag == "gen_pb":
                frames_gen[n1 + n2].append(length)
            if problems or n != [n1, n2, 1]:
                bad.append({"seed": s, "card": [n1, n2], "presses_left_middle_check": n, "problems": problems[:3]})
    checks["2_presses"] = {"demos": len(train) + len(probe), "mismatches": len(bad), "first": bad[:10],
                           "pass": not bad and (len(train) + len(probe)) > 0}

    off_files = sorted((Path(args.official) / "data").glob("episode_*.hdf5"))
    frames_off, off_sum = defaultdict(list), {}
    for f in off_files:
        _, n, _, length = presses(es, detect, rule, f)
        frames_off[n[0] + n[1]].append(length)
    per_sum, ok3 = {}, True
    for sm in sorted(frames_off):
        if len(frames_off[sm]) < 3:
            continue
        mo = float(np.median(frames_off[sm]))
        mg = float(np.median(frames_gen[sm])) if frames_gen.get(sm) else None
        good = mg is not None and abs(mg - mo) <= 0.10 * mo
        ok3 &= good
        per_sum[sm] = {"official_n": len(frames_off[sm]), "official_median": mo,
                       "generated_n": len(frames_gen.get(sm, [])), "generated_median": mg, "pass": good}
    checks["3_frames_by_sum"] = {"sums": per_sum, "pass": bool(per_sum) and ok3}

    off_seeds = [int(x) for x in (Path(args.official) / "seed.txt").read_text().split()]
    o_rate = len(off_seeds) / (max(off_seeds) + 1)
    g_rate = len(train) / max(1, len(train) + failed)
    checks["4_expert_success"] = {"official": round(o_rate, 4), "generated": round(g_rate, 4),
                                  "generated_kept": len(train), "generated_failed": failed,
                                  "pass": abs(g_rate - o_rate) <= 0.10}

    if args.no_images:
        checks["5_head_brightness"] = {"pass": True, "skipped": "tests"}
    else:
        import build_dense as bd
        common, data_path = bd.setup()
        cfg = json.loads((Path("/workspace/FastWAM-memory2/outputs/memory_v2/press/dense_press_button_v1")
                          / "IDENTITY.json").read_text())["config"]

        def bright(files):
            out = []
            for f in files:
                rec = bd.make_record(common, f, "press_button", "train")
                raw = data_path.Raw(cfg, rec)
                try:
                    out.append(float(np.asarray(raw.images(0)[0]).mean()))
                finally:
                    raw.close()
            return out
        bo, bg = bright(off_files), bright([f for _, _, f in train])
        mb = float(np.median(bg)) if bg else None
        checks["5_head_brightness"] = {"official_min": round(min(bo), 2), "official_max": round(max(bo), 2),
                                       "generated_median": None if mb is None else round(mb, 2),
                                       "pass": mb is not None and min(bo) <= mb <= max(bo)}

    rp = Path(args.render)
    rj = json.loads(rp.read_text()) if rp.exists() else {}
    checks["6_render_gate"] = {"file": str(rp), "pass": rj.get("pass") is True}

    ok = all(v["pass"] for v in checks.values())
    for k, v in checks.items():
        print(f"[pgen] {k}: {json.dumps(v)[:400]}")
    rule_text = str(rule)
    Path(args.events_out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.events_out).write_text(json.dumps({"rule": rule_text, "episodes": episodes}) + "\n")
    Path(args.out).write_text(json.dumps({"pass": ok, "checks": checks, "quota": args.quota,
                                          "events_file": args.events_out}, indent=1) + "\n")
    print("PRESS GEN CHECK " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
