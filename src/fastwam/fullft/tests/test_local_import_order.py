"""12-27 (Opus): a name imported inside a function is local to the whole function, so using it ABOVE that import
raises UnboundLocalError at run time even when the module imports it too. That is what broke every fullft closed
loop from 86ee699 (12-26: MWAM_DENSE_VERIFY read with os.environ above FullPolicy.__init__'s own `import os`) until
the fix: the A40's 15 B1 shards all ended in a Python exception at policy start (12-27 05:27-06:01). No unit test built
a FullPolicy, so nothing caught it. This test scans the package for the pattern."""
import ast
from pathlib import Path

PKG = Path(__file__).resolve().parents[1]


def _uses_before_local_import(path: Path):
    tree = ast.parse(path.read_text(), str(path))
    found = []
    for fn in ast.walk(tree):
        if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        body = [n for stmt in fn.body for n in ast.walk(stmt)]
        nested = {id(n) for stmt in fn.body for sub in ast.walk(stmt)
                  if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef))
                  for n in ast.walk(sub) if n is not sub}
        first_import = {}
        for n in body:
            if id(n) in nested or not isinstance(n, (ast.Import, ast.ImportFrom)):
                continue
            for a in n.names:
                name = (a.asname or a.name).split(".")[0]
                first_import[name] = min(first_import.get(name, n.lineno), n.lineno)
        for n in body:
            if id(n) in nested:
                continue
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in first_import \
                    and n.lineno < first_import[n.id]:
                found.append(f"{path.name}:{n.lineno} {fn.name}() uses {n.id!r} before its local import "
                             f"(line {first_import[n.id]})")
    return found


def test_no_name_used_before_its_local_import():
    found = []
    for p in sorted(PKG.glob("*.py")):
        found += _uses_before_local_import(p)
    assert not found, "\n".join(found)


def test_the_check_catches_the_12_26_pattern(tmp_path):
    bad = tmp_path / "bad.py"
    bad.write_text("import os\n\nclass P:\n    def __init__(self):\n        a = os.environ.get('X')\n"
                   "        import os\n        b = os.environ.get('Y')\n")
    assert _uses_before_local_import(bad)
