"""12-24: the H-24 RoboMME test-set reading (scripts/robomme/h24_verdict.py)."""
import importlib.util
import pathlib

import numpy as np

P = pathlib.Path(__file__).resolve().parents[4] / "scripts" / "robomme" / "h24_verdict.py"
spec = importlib.util.spec_from_file_location("h24_verdict", P)
hv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hv)


def fill(rate_by_row, seed=0):
    rng = np.random.default_rng(seed)
    out = {}
    base = rng.random((16, 50, 3))
    for key, rate in rate_by_row.items():
        for i, t in enumerate(hv.TASKS):
            for j in range(50):
                for k, s in enumerate(hv.SEEDS):
                    out[(key, t, s, j)] = int(base[i, j, k] < rate)   # nested outcomes: higher rate = superset
    return out


def test_ladder():
    r = hv.read(fill({"X": 0.17, "Y0": 0.21, "D": 0.36}))
    assert r["rows"]["D"]["complete"] and abs(r["rows"]["D"]["mean"] - 36) < 4
    x2y = r["ladder"]["X->Y0 (H-26)"]
    assert x2y["verdict"] != "PASS" and x2y["ci95"][0] > 0          # +4 points: interval clear of 0, but < 15
    y2d = r["ladder"]["Y0->dagger (H-33)"]
    assert y2d["verdict"] == "PASS" and y2d["D_points"] >= 10
    assert r["main_row_band"].startswith("< 48.6")


def test_incomplete():
    out = fill({"X": 0.2, "Y0": 0.2, "D": 0.2})
    del out[("D", "BinFill", 7, 3)]
    r = hv.read(out)
    assert r["ladder"]["Y0->dagger (H-33)"]["verdict"] == "incomplete" and r["main_row_band"] is None
