"""12-24: the RoboMME sensitivity reading (scripts/robomme/sens_read.py)."""
import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[4] / "scripts" / "robomme" / "sens_read.py"
spec = importlib.util.spec_from_file_location("sens_read", P)
sr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sr)


def rows(base, sens, item):
    out = []
    for t in sr.TASKS:
        out.append({"label": sr.BASE.format(t=t), "episodes": "50", "success": str(base.get(t, 20))})
        if t in sens:
            out.append({"label": sr.SENS.format(t=t, i=item), "episodes": "50", "success": str(sens[t])})
    return out


def test_reads_and_not():
    drop, stay = sr.ITEMS["no_done"]
    base = {t: 30 for t in sr.TASKS}
    sens = {t: 30 for t in sr.TASKS}
    sens.update({t: 20 for t in drop})                       # -20 points on the drop group
    v = sr.read(rows(base, sens, "no_done"))["items"]["no_done"]
    assert v["verdict"] == "READS THIS INPUT" and abs(v["drop_mean_change"] + 20) < 1e-9
    sens.update({stay[0]: 26})                                # stay group mean -8/3 = -2.7: still within 5
    assert sr.read(rows(base, sens, "no_done"))["items"]["no_done"]["verdict"] == "READS THIS INPUT"
    sens.update({t: 22 for t in stay})                        # stay group -16 points: fails
    assert sr.read(rows(base, sens, "no_done"))["items"]["no_done"]["verdict"] == "described only"


def test_incomplete():
    v = sr.read(rows({}, {"PickXtimes": 10}, "no_done"))["items"]["no_done"]
    assert v["verdict"] == "incomplete" and "SwingXtimes" in v["missing"]
