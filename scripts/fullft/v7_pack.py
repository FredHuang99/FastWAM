"""v7 figure request (12-28, Opus): pick the frames, by fixed rules from each replay's own events, and copy them out.

Inputs (all on the A40): the r2 demo replays (outputs/fullft/V7_SHOTS_v7shots_r2.json + outputs/memory_v2/v7shots_r2/
capture/<task>/<folder>/<frame>.png, frame 0 fixed), the capture reruns (outputs/fullft/V7_REP.json + closed_loop/v7cap/
<label>/on/<task>/seed_<s>/capture/c<n>.png, capture.jsonl maps n -> the adapter's frame id), V7_PICK.json.
Choices made by Opus from the previews (12-28 19:5x) and written here before the copy:
  item 1  official find-same training demos episode 2 (reference toycar) and episode 1 (reference stapler): frame 0
  item 2  obs_ar e30, test scene 1 (seed 4300000, rerun obs_ar_e30_cap2): reference mouse, lifted the toycar --
          frame 0 and the frame the toycar is >= 5 cm up (V7_REP wrong_lifted_frame)
  item 3  B1 table 44000000 (candidates toycar / mouse / stapler / bell / playingcards): targets 0 (toycar), 4 (stapler),
          2 (playingcards): frame 0 each
  item 4  E22a scene 1 (seed 4300000), pause 1024 shown, reruns ar2_{clock,prop}_e30_p1024_vis_cap: first / second
          release before the pause, the middle injected frame, the re-captured frame at the first decision after the
          pause, the clock model's last frame (it presses), the event model's first grasp after the pause; every memory
          slot / record frame of that first decision at 320 x 240 (policy id i -> capture n = i if i < F else i + 1)
  items 5-7, 10   rearrange ep 0, put_back ep 2, swap ep 0, press_button ep 0, battery_try seed 1, swap_T ep 0, by the
          event rules in RULES below (decision_count.py's types)
  item 11 (demo side) the first frame of the screen: the largest jump of the top 40 % of the image between consecutive
          frames 0-80 of each official find-same replay
  -> outputs/memory_v2/v7shots/fig1_frames/  (PNGs, slots/*.png, FRAMES.json)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import numpy as np

R = Path(__import__("os").environ.get("MWAM_R", "/workspace/FastWAM-memory2"))
F = R / "outputs/fullft"
V2 = R / "outputs/memory_v2/v7shots_r2"
CL = R / "outputs/memory_v2/closed_loop/v7cap"
OUT = R / "outputs/memory_v2/v7shots/fig1_frames"


def load(p):
    return json.loads(Path(p).read_text())


def rows(p):
    return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()] if Path(p).exists() else []


def ev(e, kind, arm=None):
    return sorted(x["frame"] for x in e.get("events", []) if x["kind"] == kind and (arm is None or x["arm"] == arm))


def first_after(frames, f):
    return next((x for x in frames if x > f), None)


def small(src, dst, size=(320, 240)):
    from PIL import Image
    im = Image.open(src).convert("RGB").resize(size, Image.BILINEAR)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst)


def main():
    if OUT.exists():                                  # a re-pick starts clean; the previous pick is kept aside
        import time
        OUT.rename(OUT.with_name(f"fig1_frames.old_{int(time.time())}"))
    OUT.mkdir(parents=True, exist_ok=True)
    shots = {(e["task"], e["folder"]): e for e in load(F / "V7_SHOTS_v7shots_r2.json")["episodes"]}
    rep = load(F / "V7_REP.json")
    out = {"items": [], "notes": []}

    def demo(item, task, folder, frame, name, what, decisions=None):
        e = shots.get((task, folder))
        src = V2 / "capture" / task / folder / f"{frame:05d}.png"
        if e is None or not src.exists():
            out["notes"].append(f"MISSING item {item}: {task}/{folder} frame {frame}")
            return
        dst = OUT / name
        shutil.copy2(src, dst)
        out["items"].append({"item": item, "file": name, "task": task, "source": f"replay {folder}", "frame": frame,
                             "what": what, "candidates_left_to_right": order(e) if task == "observe_and_pickup" else None,
                             "target_object_idx": e.get("target_object_idx"), "decisions": decisions})

    def order(e):
        c = e.get("candidates") or []
        s = sorted(c, key=lambda x: x["xyz"][0])
        return [{"rank_from_left": i + 1, "model": x["model"], "index": x["index"], "x": x["xyz"][0],
                 "answer": x["index"] == e.get("target_object_idx")} for i, x in enumerate(s)]

    # item 1 / 3
    for ep in (2, 1):
        demo(1, "observe_and_pickup", f"seed_{ep}", 0, f"a1_official_ep{ep}_f00000.png", "frame 0: reference on the shelf")
    for t in (0, 4, 2):
        demo(3, "observe_and_pickup", f"seed_44000000_t{t}", 0, f"a3_cf_seed44000000_t{t}_f00000.png", "frame 0")
    # item 11 (demo side): screen onset
    from PIL import Image
    wall = {}
    for ep in range(6):
        d = V2 / "capture" / "observe_and_pickup" / f"seed_{ep}"
        prev, best = None, (0.0, None)
        for k in range(0, 81):
            p = d / f"{k:05d}.png"
            if not p.exists():
                continue
            a = np.asarray(Image.open(p).convert("L"), dtype=np.float32)
            top = a[: int(a.shape[0] * 0.4)]
            if prev is not None:
                j = float(np.abs(top - prev).mean())
                if j > best[0]:
                    best = (j, k)
            prev = top
        wall[f"seed_{ep}"] = {"first_screen_frame": best[1], "jump": round(best[0], 2)}
    out["item11_demo_screen_frame"] = wall
    # items 5-7, 10
    e = shots.get(("rearrange_blocks", "seed_0"), {})
    o1, press = (ev(e, "open", 1) or [None])[0], (ev(e, "bottom", 0) or [None])[0]
    vi = first_after(ev(e, "close", 1), press) if press is not None else None
    dec = {"S": ev(e, "bottom", 0), "VI": [vi]}
    for f, n, w in ((0, "start", "start"), (o1, "first_placed", "first block placed (right release)"),
                    (press, "press", "button pressed (left arm lowest)"), (vi, "move_other", "grasps the other block (identity decision)")):
        if f is not None:
            demo(5, "rearrange_blocks", "seed_0", f, f"c5_rearrange_ep0_{n}_f{f:05d}.png", w, dec)
    e = shots.get(("put_back_block", "seed_2"), {})
    o1, press = (ev(e, "open", 1) or [None])[0], (ev(e, "bottom", 0) or [None])[0]
    back = first_after(ev(e, "open", 1), press) if press is not None else None
    dec = {"S": ev(e, "bottom", 0), "VL": [back]}
    for f, n, w in ((0, "start", "start"), (o1 + 10 if o1 is not None else None, "middle", "block resting in the middle"),
                    (press, "press", "button pressed"), (back, "put_back", "block put back at its original place (seen-place decision)")):
        if f is not None:
            demo(6, "put_back_block", "seed_2", f, f"c6_putback_ep2_{n}_f{f:05d}.png", w, dec)
    e = shots.get(("swap_blocks", "seed_0"), {})
    opens = sorted(ev(e, "open"))
    closes = sorted(ev(e, "close"))
    # the press: after release 3 the left arm closes its gripper and pushes the button; the replay stops at success, so
    # the press is the episode's LAST captured frame and no "bottom" event follows it (12-28 22:2x; 494 was the placing
    # descent, 515 the arm back at its side)
    press = None
    cdir = V2 / "capture" / "swap_blocks" / "seed_0"
    lc = ev(e, "close", 0)
    if len(opens) >= 3 and lc and lc[-1] > opens[2] and cdir.exists():
        last = max((int(p.stem) for p in cdir.glob("[0-9]*.png")), default=None)
        press = last if last is not None and last > lc[-1] else None
    s1 = closes[1] if len(closes) > 1 else None
    s2 = closes[2] if len(closes) > 2 else None
    dec = {"S": [s1, s2, press], "opens": opens, "closes": closes}
    for f, n, w in ((0, "start", "start"), (s1, "S1_move2", "grasp for move 2: which block to move now (stage)"),
                    (s2, "S2_move3", "grasp for move 3: the first-moved block goes back (stage)"),
                    (press, "S3_press", "after move 3: the swap is done, presses the button (stage)")):
        if f is not None:
            demo(7, "swap_blocks", "seed_0", f, f"c7_swap_ep0_{n}_f{f:05d}.png", w, dec)
    e = shots.get(("press_button", "seed_0"), {})
    b = ev(e, "bottom", 0)
    before = max([x["frame"] for x in e.get("events", []) if b and x["frame"] < b[0]] or [0])
    if b:
        demo(10, "press_button", "seed_0", (before + b[0]) // 2, f"d10_press_ep0_halfway_f{(before + b[0]) // 2:05d}.png",
             "first press, halfway down (count decision after every press)",
             {"C_presses": b, "cards": {k: v for k, v in (e.get("attrs") or {}).items() if "card" in k}})
    e = shots.get(("battery_try", "seed_1"), {})
    bt = ev(e, "bottom")
    if bt:
        f = first_after(sorted(ev(e, "top")), bt[0])
        if f is not None:
            demo(10, "battery_try", "seed_1", f, f"d10_battery_s1_after_first_fail_f{f:05d}.png",
                 "right after the first (failed) try's check press", {"opens": ev(e, "open"), "checks_bottom": bt})
    e = shots.get(("swap_T", "seed_0"), {})
    o = ev(e, "open")
    if o:
        demo(10, "swap_T", "seed_0", o[0], f"d10_swapT_ep0_place_f{o[0]:05d}.png",
             "first T placed at the other T's original pose (seen-place decision)", {"VL_opens": o})
    # items 2 / 4 from the capture reruns
    def cap_png(d, n):
        return d / "capture" / f"c{n:05d}.png"

    fs = [x for x in rep.get("find_same", []) if x.get("label") == "obs_ar_e30_cap2" and x.get("seed") == "seed_4300000"]
    if fs:
        x = fs[0]
        d = CL / "obs_ar_e30_cap2" / "on" / "observe_and_pickup" / "seed_4300000"
        m = {}
        for r in rows(d / "capture.jsonl"):
            m.setdefault(int(r["frame_id"]), []).append(int(r["n"]))
        for f, n, w in ((0, "f00000", "frame 0: reference (mouse) on the shelf"),
                        (x.get("wrong_lifted_frame"), "lift", "lifts the wrong object (toycar)")):
            if f is not None and m.get(f):
                name = f"a2_test_scene1_obsar_{n}_f{f:05d}.png"
                shutil.copy2(cap_png(d, m[f][0]), OUT / name)
                out["items"].append({"item": 2, "file": name, "task": "observe_and_pickup",
                                     "source": "eval scene 1 (seed 4300000), obs_ar e30, rerun obs_ar_e30_cap2", "frame": f,
                                     "what": w, "target": x["target"], "names": x["names"], "lifted": x["lifted"]})
    for lab, tag in (("ar2_clock_e30_p1024_vis_cap", "clock"), ("ar2_prop_e30_p1024_vis_cap", "event")):
        key = f"{lab}/seed_4300000"
        x = rep.get("swap", {}).get(key)
        if not x:
            out["notes"].append(f"MISSING item 4 {key}")
            continue
        d = CL / lab / "on" / "swap_blocks" / "seed_4300000"
        caps = rows(d / "capture.jsonl")
        m = {}
        for r in caps:
            m.setdefault(int(r["frame_id"]), []).append(int(r["n"]))
        F0 = int(x["stress"][0]["frame"])
        opens = sorted(e2["frame"] for e2 in x["events"] if e2["kind"] == "open" and e2["frame"] <= F0)
        picks = []
        if len(opens) >= 1 and m.get(opens[0]):
            picks.append((m[opens[0]][0], opens[0], "move1_done", "first move done (release)"))
        if len(opens) >= 2 and m.get(opens[1]):
            picks.append((m[opens[1]][0], opens[1], "move2_done", "second move done (release)"))
        inj = m.get(F0, [])
        if len(inj) > 2:
            picks.append((inj[len(inj) // 2], F0, "pause_mid", "inside the pause (middle injected frame)"))
            picks.append((inj[-1], F0, "first_decision_after_pause", "first decision after the pause (re-captured frame)"))
        if tag == "clock":
            # the press: the first executed target after which the task's press_cnt >= 1 (objects_after); the capture
            # of the next frame shows the pressed button (12-28 21:2x: the episode runs on to the step limit, so its
            # last frame is not the press)
            pf = None
            for i, r in enumerate(rows(d / "executed_actions.jsonl")):
                if int((r.get("objects_after") or {}).get("press_cnt") or 0) >= 1:
                    pf = i + 1
                    break
            if pf is not None and m.get(pf):
                picks.append((m[pf][0], pf, "press", f"has pressed the button before move 3 (press_cnt >= 1 after target {pf - 1})"))
            else:
                out["notes"].append(f"item 4 clock: no press_cnt >= 1 found (pf {pf})")
        else:
            g = first_after(sorted(e2["frame"] for e2 in x["events"] if e2["kind"] == "close"), F0)
            if g is not None and m.get(g):
                picks.append((m[g][0], g, "grasp_first_moved", "grasps the block moved first (move 3)"))
        for n, f, nm, w in picks:
            name = f"b4_{tag}_scene1_{nm}_c{n:05d}.png"
            shutil.copy2(cap_png(d, n), OUT / name)
            out["items"].append({"item": 4, "file": name, "task": "swap_blocks", "source": f"E22a scene 1 (seed 4300000), {lab}",
                                 "frame": f, "capture": n, "what": w})
        fd = x.get("first_decision_after_pause") or {}
        slots = []
        for ent in fd.get("ledger") or []:
            i = int(ent[0])
            n = i if i < F0 else i + 1
            src, used = cap_png(d, n), n
            # these reruns predate the capture frame-0 fix: c00000 is a blank render, so take the next capture and say so
            from PIL import Image
            while src.exists() and float(np.asarray(Image.open(src).convert("L"), dtype=np.float32).std()) < 2.0 and used < n + 3:
                used += 1
                src = cap_png(d, used)
            if used != n:
                out["notes"].append(f"item 4 {tag} slot frame {i}: capture c{n:05d} is blank (capture camera's first render, "
                                    f"before the frame-0 fix), used c{used:05d}")
            name = f"slots/b4_{tag}_slot_f{i:05d}_c{used:05d}.png"
            if src.exists():
                small(src, OUT / name)
            slots.append({"policy_frame": i, "capture": n, "capture_used": used, "entry": ent,
                          "in_pause": F0 <= i <= F0 + int(x["stress"][0]["k"]) - 1, "file": name if src.exists() else None})
        out[f"item4_{tag}_first_decision"] = {"frame_id": fd.get("frame_id"), "history_ids": fd.get("history_ids"),
                                              "slots": slots, "pause": [F0, F0 + int(x["stress"][0]["k"]) - 1],
                                              "success": x["success"], "class": x["class"]}
    (OUT / "FRAMES.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(f"{len(out['items'])} frames, notes {out['notes']}; item 11 demo {wall}")
    for it in out["items"]:
        print(f"  item {it['item']} {it['file']} frame {it['frame']}: {it['what']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
