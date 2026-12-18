import importlib.util, sys
import numpy as np
spec = importlib.util.spec_from_file_location("v4", str(__import__("pathlib").Path(__file__).resolve().parents[1] / "robomme_events_v4.py"))
v4 = importlib.util.module_from_spec(spec); sys.modules["v4"] = v4; spec.loader.exec_module(v4)

def pickplace():
    w, xyz = [], []
    x, y, z = 0.0, 0.0, 0.20
    def add(n, wv, dz=0.0, dx=0.0, dy=0.0):
        nonlocal x, y, z
        for _ in range(n):
            x += dx; y += dy; z += dz; w.append(wv); xyz.append((x, y, z))
    add(5, 0.08)
    add(10, 0.08, dz=-0.01)            # down 10 cm
    for k in range(8): add(1, 0.08 - 0.005 * (k + 1))   # close onto a 4 cm cube
    add(5, 0.04)
    add(10, 0.04, dz=0.01)             # up
    add(10, 0.04, dx=0.01)             # move 10 cm
    add(10, 0.04, dz=-0.01)            # down
    for k in range(8): add(1, 0.04 + 0.005 * (k + 1))   # open
    add(5, 0.08)
    add(10, 0.08, dz=0.01)
    return np.array(w), np.array(xyz)

def test_pickplace():
    w, xyz = pickplace()
    ev = v4.detect_v4(w, xyz)
    g = [(e["kind"], e.get("hold")) for e in ev if e["family"] == "gripper"]
    assert g == [("close", True), ("open", None)], g
    assert len(v4.grasps(ev)) == 1 and len(v4.releases(ev)) == 1
    h = [e["kind"] for e in ev if e["family"] == "height"]
    assert h.count("bottom") == 2, h

def test_pause_invariance():
    w, xyz = pickplace()
    ev = v4.detect_v4(w, xyz)
    # insert a 20-row pause at row 30
    w2 = np.concatenate([w[:30], np.repeat(w[29:30], 20), w[30:]])
    x2 = np.concatenate([xyz[:30], np.repeat(xyz[29:30], 20, axis=0), xyz[30:]])
    ev2 = v4.detect_v4(w2, x2)
    k1 = [(e["kind"], e["family"]) for e in ev]; k2 = [(e["kind"], e["family"]) for e in ev2]
    assert k1 == k2, (k1, k2)

def test_empty_close_and_button():
    w = [0.08]*5 + [0.08 - 0.01*(k+1) for k in range(8)] + [0.0]*20
    xyz = [(0, 0, 0.2)]*13 + [(0, 0, 0.2 - 0.01*k) for k in range(1, 6)] + [(0, 0, 0.15 + 0.01*k) for k in range(1, 6)] + [(0,0,0.2)]*10
    ev = v4.detect_v4(np.array(w), np.array(xyz))
    closes = [e for e in ev if e["kind"] == "close"]
    assert len(closes) == 1 and not closes[0]["hold"]
    assert len(v4.button_presses(ev)) == 1

def test_turns_square_and_reverse():
    pts = []
    for i in range(10): pts.append((0.01*i, 0, 0.1))
    for i in range(10): pts.append((0.1, 0.01*i, 0.1))       # left turn (counter-clockwise)
    for i in range(10): pts.append((0.1 - 0.01*i, 0.1, 0.1))  # left again
    for i in range(10): pts.append((0.01*i, 0.1, 0.1))        # reverse
    xyz = np.array(pts); w = np.full(len(pts), 0.08)
    ev = [e for e in v4.detect_v4(w, xyz) if e["family"] == "horizontal"]
    kinds = [e["kind"] for e in ev]
    assert kinds == ["turn_left", "turn_left", "reverse"], kinds

def test_stream_equals_batch_and_phase():
    w, xyz = pickplace()
    shown = np.zeros(len(w), bool); shown[:20] = True
    det = v4.DetectorV4()
    st = []
    for t in range(len(w)):
        st += det.step(t, w[t], xyz[t], "shown" if shown[t] else "done")
    st.sort(key=lambda e: (e["frame"], e["family"]))
    assert st == v4.detect_v4(w, xyz, shown)
    assert v4.grasps(st)[0]["phase"] == "shown"


# ---- v4.1 (12-19; FableAnswer v34 approval 3; AUDIT16_V2_REGISTERED.md) ----
def line(a, b, n):
    return [tuple(np.asarray(a) + (np.asarray(b) - np.asarray(a)) * k / (n - 1)) for k in range(n)]

def replay_episode(path_pts):
    """the demonstration walks the path, an unrecorded move goes back to its start, the execution walks it again"""
    xyz = np.array(path_pts + path_pts, dtype=float)
    shown = np.array([True] * len(path_pts) + [False] * len(path_pts))
    return np.full(len(xyz), 0.08), xyz, shown

def test_v41_switches_off_is_v4():
    w, xyz = pickplace()
    shown = np.zeros(len(w), bool); shown[:20] = True
    assert v4.detect_v4(w, xyz, shown, v4.RuleV4()) == v4.detect_v4(w, xyz, shown)
    one_phase = v4.detect_v4(w, xyz, None, v4.V41)          # no phase switch: 3a / 3b never fire
    assert one_phase == v4.detect_v4(w, xyz, None)

def test_phase_switch_makes_no_event():                     # 3a
    pts = line((0, 0, 0.1), (0.2, 0, 0.1), 21)              # a straight 20 cm line, no turn anywhere
    w, xyz, shown = replay_episode(pts)
    old = [e for e in v4.detect_v4(w, xyz, shown) if e["family"] == "horizontal"]
    assert len(old) >= 1                                    # v4: the jump B -> A reads as a reverse
    new = [e for e in v4.detect_v4(w, xyz, shown, v4.V41) if e["family"] in ("horizontal", "height")]
    assert new == [], new
    pts = [(0.01 * i, 0, 0.1) for i in range(10)] + [(0.1, 0.01 * i, 0.1) for i in range(10)]   # one left turn
    w, xyz, shown = replay_episode(pts)
    turns = [(e["phase"], e["kind"]) for e in v4.detect_v4(w, xyz, shown, v4.V41) if e["family"] == "horizontal"]
    assert turns == [("shown", "turn_left"), ("done", "turn_left")], turns

def test_demo_end_event():                                  # 3b
    pts = [(0.01 * i, 0, 0.1) for i in range(10)] + [(0.1, 0.01 * i, 0.1) for i in range(10)]
    w, xyz, shown = replay_episode(pts)
    ev = [e for e in v4.detect_v4(w, xyz, shown, v4.V41) if e["kind"] == "demo_end"]
    last = int(np.where(shown)[0][-1])
    assert len(ev) == 1 and ev[0]["frame"] == last and ev[0]["confirmed"] == last + 1 and ev[0]["phase"] == "shown"
    assert np.allclose(ev[0]["xyz"], xyz[last], atol=1e-5) and ev[0]["family"] == "marker"

def arc(deg, n=60, r=0.1):
    return [(r * np.sin(np.radians(deg) * k / (n - 1)), r - r * np.cos(np.radians(deg) * k / (n - 1)), 0.1) for k in range(n)]

def test_cumulative_turns_on_a_smooth_arc():                # 3c
    xyz = np.array(arc(180.0)); w = np.full(len(xyz), 0.08)  # a half circle, 31 cm of path, turning left smoothly
    adj = [e for e in v4.detect_v4(w, xyz, None, v4.V41_CANDIDATES["adj60"]) if e["family"] == "horizontal"]
    c60 = [e for e in v4.detect_v4(w, xyz, None, v4.V41_CANDIDATES["cum60"]) if e["family"] == "horizontal"]
    c40 = [e for e in v4.detect_v4(w, xyz, None, v4.V41_CANDIDATES["cum40"]) if e["family"] == "horizontal"]
    assert adj == []
    assert 2 <= len(c60) <= 3 and all(e["kind"] == "turn_left" for e in c60), c60
    assert len(c40) > len(c60) and all(e["kind"] == "turn_left" for e in c40), c40

def test_cumulative_reads_a_straddled_corner():
    # a 90-degree corner whose 2 cm step straddles it: v4 sees 45 + 45 and misses it; cumulative 60 does not
    pts = line((0, 0, 0.1), (0.1, 0, 0.1), 11) + line((0.1, 0.01, 0.1), (0.1, 0.1, 0.1), 10)
    xyz = np.array(pts); w = np.full(len(pts), 0.08)
    assert [e for e in v4.detect_v4(w, xyz) if e["family"] == "horizontal"] == []
    c60 = [e["kind"] for e in v4.detect_v4(w, xyz, None, v4.V41_CANDIDATES["cum60"]) if e["family"] == "horizontal"]
    assert c60 == ["turn_left"], c60

def test_cumulative_keeps_corners_and_reverse():
    pts = []
    for i in range(10): pts.append((0.01*i, 0, 0.1))
    for i in range(10): pts.append((0.1, 0.01*i, 0.1))
    for i in range(10): pts.append((0.1 - 0.01*i, 0.1, 0.1))
    for i in range(10): pts.append((0.01*i, 0.1, 0.1))
    xyz = np.array(pts); w = np.full(len(pts), 0.08)
    kinds = [e["kind"] for e in v4.detect_v4(w, xyz, None, v4.V41_CANDIDATES["cum60"]) if e["family"] == "horizontal"]
    assert kinds == ["turn_left", "turn_left", "reverse"], kinds

def test_v41_stream_equals_batch():
    pts = arc(120.0, 40) + line((0.05, 0.05, 0.1), (0.15, 0.05, 0.1), 11)
    w, xyz, shown = replay_episode(pts)
    for rule in v4.V41_CANDIDATES.values():
        det = v4.DetectorV4(rule)
        st = []
        for t in range(len(w)):
            st += det.step(t, w[t], xyz[t], "shown" if shown[t] else "done")
        st.sort(key=lambda e: (e["frame"], e["family"]))
        assert st == v4.detect_v4(w, xyz, shown, rule)

def test_button_presses_closed():
    # descend onto a cube with the gripper open (bottom), close on it, lift, put it down, open, lift;
    # then close on nothing, press (bottom) and come back up
    w, xyz = [], []
    x, y, z = 0.0, 0.0, 0.20
    def add(n, wv, dz=0.0):
        nonlocal z
        for _ in range(n):
            z += dz; w.append(wv); xyz.append((x, y, z))
    add(3, 0.08); add(8, 0.08, -0.01); add(3, 0.08)
    for k in range(8): add(1, 0.08 - 0.005 * (k + 1))
    add(4, 0.04); add(8, 0.04, 0.01); add(8, 0.04, -0.01)
    for k in range(8): add(1, 0.04 + 0.005 * (k + 1))
    add(4, 0.08); add(8, 0.08, 0.01)
    for k in range(8): add(1, 0.08 - 0.01 * (k + 1))
    add(4, 0.0); add(6, 0.0, -0.01); add(6, 0.0, 0.01); add(3, 0.0)
    ev = v4.detect_v4(np.array(w), np.array(xyz))
    assert len(v4.button_presses(ev)) >= 2                  # v1's reading also counts the descent before the grasp
    presses = v4.button_presses_closed(ev)
    assert len(presses) == 1 and presses[0]["frame"] > max(e["frame"] for e in ev if e["kind"] == "open"), presses
