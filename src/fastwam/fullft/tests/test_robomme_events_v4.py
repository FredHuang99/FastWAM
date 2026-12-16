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
