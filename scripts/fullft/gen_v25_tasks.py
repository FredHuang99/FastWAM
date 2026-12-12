"""12-12 (Opus; plan v25 = claude/MemWAM_Plan_v25_20261212.md, user approved 14:38): writes the plan v25 A40 tasks into
scripts/memory_v2/jobs/queue5_tasks.yaml, before the diagnostics anchor of plan v23 (new archives' verdict evaluations
come first in the file = first in the A40 order). An id already in the file is never written twice; run a block once.
  c51   card 51 press_dense (new H200): fetch e30, smoke, MAIN e30 on press_button 1-100 (closed_loop/v25), verdict
        v25_verdict.py c51, the pre-set r2 extension (gated; press_fast_e30's r2 episodes exist from card 40's extension)
  c52   card 52 press_evframes (old H200): the same with v25_verdict.py c52
  python3 scripts/fullft/gen_v25_tasks.py c51 c52
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gen_v23_tasks", HERE / "gen_v23_tasks.py")
g23 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g23)
fetch, loop, shell, shards, ids = g23.fetch, g23.loop, g23.shell, g23.shards, g23.ids
YAML, EXP, PY, ANCHOR_DIAG = g23.YAML, g23.EXP, g23.PY, g23.ANCHOR_DIAG


def press_card(run, card_no, where):
    """One plan v25 press card: MAIN e30 against press_fast e30 (26) + the gated r2 extension."""
    card = f"plan v25 card {card_no} {run} ({where}; registered 12-12 above its line)"
    t = "press_button"
    ck = f"{EXP}/{run}_e30/export_e30.pt"
    V = f"A40-V25-C{card_no}"
    out = ["# " + "-" * 115,
           f"# 12-12 (Opus; plan v25 card {card_no}, user approved 14:38): {run} MAIN on the A40. press_button 1-100, seed-42 bank,",
           "# default noise, execute 8, closed_loop/v25. Verdict v25_verdict.py "
           f"c{card_no} (synthetic-tested before any episode); pre-set r2",
           f"# extension released by v25_verdict.py gate V25_C{card_no} UNCERTAIN (press_fast_e30's r2 episodes exist, card 40).", ""]
    out.append(fetch(run, "e30", card))
    out.append(loop(f"A40-v25-{run}-e30-smoke", [f"A40-fetch-{run}-e30", "A40-prep2-press_button"],
                    f"smoke: {run}_e30, press_button scene 1, one episode finishes on the A40 (closed_loop/v25smoke)",
                    ck, f"{run}_e30_smoke", t, ["--execute", "8", "--limit", "1"], "closed_loop/v25smoke",
                    timeout=3, smoke=True))
    p_ = f"A40-v25-{run}-e30-press"
    out += shards(p_, [f"A40-v25-{run}-e30-smoke"], f"{card} MAIN: {run}_e30 on {t} 1-100", ck, f"{run}_e30", t,
                  "closed_loop/v25")
    out.append(shell(f"{V}-verdict", ids(p_),
                     f"plan v25 card {card_no} verdict: v25_verdict.py c{card_no} (against press_fast e30 = 26: D >= +0.15 "
                     "and CI lower > 0 -> HELPS PRESS; CI upper < +0.15 -> NO HELP; else UNCERTAIN)",
                     f"{PY} scripts/fullft/v25_verdict.py c{card_no}"))
    out.append(shell(f"{V}-gate-r2", [f"{V}-verdict"],
                     f"card {card_no} pre-set extension gate: exit 0 only if the verdict reads UNCERTAIN at 100 pairs",
                     f"{PY} scripts/fullft/v25_verdict.py gate V25_C{card_no} UNCERTAIN"))
    r2 = f"A40-v25r2-{run}-e30-press"
    out += shards(r2, [f"{V}-gate-r2"], f"card {card_no} pre-set extension: {run}_e30 with r2", ck, f"{run}_e30", t,
                  "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
    out.append(shell(f"{V}-ext-verdict", ids(r2), f"card {card_no} verdict after the pre-set extension (200 pairs)",
                     f"{PY} scripts/fullft/v25_verdict.py c{card_no}"))
    return "\n".join(out) + "\n"


BLOCKS = {"c51": lambda: press_card("press_dense", 51, "new H200, recent frames (4, 8, 12, 16, 32)"),
          "c52": lambda: press_card("press_evframes", 52, "old H200 GPU0, history arev")}


def main():
    text = YAML.read_text()
    if ANCHOR_DIAG not in text:
        raise SystemExit("anchor of the diagnostics block not found")
    for name in sys.argv[1:]:
        blk = BLOCKS[name]()
        new_ids = [ln.split("id: ", 1)[1].strip() for ln in blk.splitlines() if ln.startswith("- id: ")]
        dup = [x for x in new_ids if f"- id: {x}\n" in text]
        if dup:
            raise SystemExit(f"{name}: ids already in the file: {dup[:5]}")
        text = text.replace(ANCHOR_DIAG, blk + "\n" + ANCHOR_DIAG, 1)
        print(f"{name}: {len(new_ids)} tasks")
    YAML.write_text(text)


if __name__ == "__main__":
    main()
