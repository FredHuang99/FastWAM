"""12-01 (Opus; plan v23): writes the plan v23 A40 tasks into scripts/memory_v2/jobs/queue5_tasks.yaml. The queue takes
the FIRST runnable task of the file, so the place in the file is the priority (plan v23b part 5, 1.2, the A40 order):
  ① new archives' verdict evaluations     -> inserted before the diagnostics 16-18 block (ANCHOR_DIAG)
  ③ diagnostics (19 after 16-18)           -> inserted before ANCHOR_DESC (right after diagnostic 18's report)
  ④ described e10 / e20 evaluations        -> inserted after ANCHOR_DESC
Blocks (an id already in the file is never written twice; run a block once):
  c39   card 39 joint4p: fetch e10 / e20 / e30, smoke, MAIN e30 on press / rearrange / put_back / swap 1-100
        (closed_loop/v23), verdict v23_verdict.py c39, the pre-set r2 extension per part (gated), e10 / e20 described (④)
  c38   card 38 rearr_pw_h100_wa19..22: raw e30 and avg10 (smoke each: the averaged file must load strictly and finish
        one episode), rearrange 1-100, verdict c38; avg3 only if not NO GAIN (gated); r2 extension (gated)
  python3 scripts/fullft/gen_v23_tasks.py c39 c38
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gen_v21_tasks", HERE / "gen_v21_tasks.py")
g21 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g21)
fetch, loop, shell, q = g21.fetch, g21.loop, g21.shell, g21.q
YAML = g21.YAML
EXP = g21.EXP
PY = g21.PY
ANCHOR_DIAG = "# 12-01 (Opus; plan v23 tonight-doc 6.5, diagnostics 16-18(a)"
ANCHOR_DESC = "# 12-01 (Opus; plan v23): below this line, described evaluations of 10 / 20-epoch archives (A40 order item 4)"
SHORT = {"press_button": "press", "rearrange_blocks": "rearr", "put_back_block": "put", "swap_blocks": "swap"}


def shards(prefix, after, why, ckpt, label, task, output, env=None, n=10, limit=100):
    return [loop(f"{prefix}-s{k}", after, f"{why}; shard {k} of {n}", ckpt, label, task,
                 ["--execute", "8", "--limit", str(limit), "--shard", f"{k}/{n}"], output, env=env) for k in range(n)]


def ids(prefix, n=10):
    return [f"{prefix}-s{k}" for k in range(n)]


def c39():
    run, card = "joint4p", "plan v23 card 39 (registered 12-01 in gaas_queue.txt above joint4p, 5f61d2c)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    main = ["# " + "-" * 115,
            "# 12-01 (Opus; plan v23 card 39, user 16:08 item A): joint4p MAIN on the A40 (new archive: first in the file).",
            "# press_button / rearrange / put_back / swap 1-100, seed-42 banks, default noise, execute 8, nothing privileged,",
            "# closed_loop/v23. Verdict: v23_verdict.py c39 (written and synthetic-tested before any episode). Pre-set r2",
            "# extension per part, released by v23_verdict.py gate c39 <part> UNCERTAIN.", ""]
    for tag in ("e30", "e10", "e20"):
        main.append(fetch(run, tag, card))
    main.append(loop(f"A40-v23-{run}-e30-smoke", [f"A40-fetch-{run}-e30", "A40-prep2-press_button"],
                     f"smoke: {run}_e30, press_button scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e30"), f"{run}_e30_smoke", "press_button", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke",
                     timeout=3, smoke=True))
    after = {"press_button": [f"A40-v23-{run}-e30-smoke"],
             "rearrange_blocks": [f"A40-v23-{run}-e30-smoke", "A40-prep2-rearrange_blocks"],
             "put_back_block": [f"A40-v23-{run}-e30-smoke"], "swap_blocks": [f"A40-v23-{run}-e30-smoke"]}
    allmain = []
    for t, s in SHORT.items():
        p = f"A40-v23-{run}-e30-{s}"
        main += shards(p, after[t], f"{card} MAIN: {run}_e30 on {t} 1-100", ck("e30"), f"{run}_e30", t, "closed_loop/v23")
        allmain += ids(p)
    main.append(shell("A40-V23-C39-verdict", allmain,
                      "plan v23 card 39 verdict: v23_verdict.py c39 (press MAIN SESOI +0.15; rearrange HOLDS / LOSES -0.10; "
                      "put_back / swap NO HARM / HARM -0.05; condition 1 of the switch-back list -> tell the user)",
                      f"{PY} scripts/fullft/v23_verdict.py c39"))
    refs = {"press_button": ("press_v3c_e30", f"{EXP}/press_v3c_e30/export_e30.pt"),
            "rearrange_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "put_back_block": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "swap_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt")}
    part = {"press_button": "press", "rearrange_blocks": "rearrange", "put_back_block": "put_back", "swap_blocks": "swap"}
    for t, s in SHORT.items():
        gid = f"A40-V23-C39-gate-r2-{s}"
        main.append(shell(gid, ["A40-V23-C39-verdict"],
                          f"card 39 pre-set extension gate ({part[t]}): exit 0 only if that part reads UNCERTAIN at 100 pairs",
                          f"{PY} scripts/fullft/v23_verdict.py gate c39 {part[t]} UNCERTAIN"))
        a = ids(f"A40-v23r2-{run}-e30-{s}") + ids(f"A40-v23r2-c39ref-{refs[t][0]}-{s}")
        main += shards(f"A40-v23r2-{run}-e30-{s}", [gid], f"card 39 pre-set extension: {run}_e30 on {t} with r2",
                       ck("e30"), f"{run}_e30", t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main += shards(f"A40-v23r2-c39ref-{refs[t][0]}-{s}", [gid], f"card 39 pre-set extension: {refs[t][0]} on {t} with r2",
                       refs[t][1], refs[t][0], t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main.append(shell(f"A40-V23-C39-ext-verdict-{s}", a, f"card 39 verdict after the {part[t]} extension (200 pairs)",
                          f"{PY} scripts/fullft/v23_verdict.py c39"))
    desc = ["# 12-01 (Opus; plan v23 card 39, described): joint4p e10 / e20 on press_button and rearrange_blocks 1-100.", ""]
    for tag in ("e10", "e20"):
        sm = f"A40-v23-{run}-{tag}-smoke"
        desc.append(loop(sm, [f"A40-fetch-{run}-{tag}", "A40-prep2-press_button"],
                         f"smoke: {run}_{tag}, press_button scene 1 (closed_loop/v23smoke)", ck(tag), f"{run}_{tag}_smoke",
                         "press_button", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke", timeout=3, smoke=True))
        for t in ("press_button", "rearrange_blocks"):
            desc += shards(f"A40-v23-{run}-{tag}-{SHORT[t]}", [sm] + (["A40-prep2-rearrange_blocks"] if t == "rearrange_blocks" else []),
                           f"{card} described: {run}_{tag} on {t} 1-100", ck(tag), f"{run}_{tag}", t, "closed_loop/v23")
    desc.append(shell("A40-V23-C39-report-e10e20", ids(f"A40-v23-{run}-e10-press") + ids(f"A40-v23-{run}-e20-press")
                      + ids(f"A40-v23-{run}-e10-rearr") + ids(f"A40-v23-{run}-e20-rearr"),
                      "card 39 report with the e10 / e20 cells (described)", f"{PY} scripts/fullft/v23_verdict.py c39"))
    return "\n".join(main) + "\n", "\n".join(desc) + "\n"


def c38():
    card = "plan v23 card 38 (registered 12-01 in h100_queue.txt above rearr_pw_h100_wa19, 77ddc51)"
    t = "rearrange_blocks"
    main = ["# " + "-" * 115,
            "# 12-01 (Opus; plan v23 card 38): weight averaging on the H100 class, four runs rearr_pw_h100_wa19..22. Per run the",
            "# raw e30 and avg10 on rearrange 1-100 (closed_loop/v23); avg10 / avg3 come from the side process (export_avg*",
            "# on the relay). Verdict v23_verdict.py c38; avg3 only if the verdict is not NO GAIN; pre-set r2 extension gated.", ""]
    allmain, avg3, r2 = [], [], []
    for sd in (19, 20, 21, 22):
        run = f"rearr_pw_h100_wa{sd}"
        for tag in ("e30", "avg10"):
            main.append(fetch(run, tag, card))
            sm = f"A40-v23-{run}-{tag}-smoke"
            main.append(loop(sm, [f"A40-fetch-{run}-{tag}", "A40-prep2-rearrange_blocks"],
                             f"smoke: {run}_{tag}, rearrange_blocks scene 1, one episode (strict load; closed_loop/v23smoke)",
                             f"{EXP}/{run}_{tag}/export_{tag}.pt", f"{run}_{tag}_smoke", t, ["--execute", "8", "--limit", "1"],
                             "closed_loop/v23smoke", timeout=3, smoke=True))
            p = f"A40-v23-{run}-{tag}-rearr"
            main += shards(p, [sm], f"{card} MAIN: {run}_{tag} on {t} 1-100", f"{EXP}/{run}_{tag}/export_{tag}.pt",
                           f"{run}_{tag}", t, "closed_loop/v23")
            allmain += ids(p)
    main.append(shell("A40-V23-C38-verdict", allmain,
                      "plan v23 card 38 verdict: v23_verdict.py c38 (pooled avg10 - raw over four runs, SESOI +0.05 -> "
                      "AVERAGING HELPS / NO GAIN / UNCERTAIN)", f"{PY} scripts/fullft/v23_verdict.py c38"))
    main.append(shell("A40-V23-C38-gate-avg3", ["A40-V23-C38-verdict"],
                      "card 38: avg3 is evaluated only if the verdict is not NO GAIN (exit 0 releases it)",
                      f"{PY} scripts/fullft/v23_verdict.py gate c38 - NOT_NO_GAIN"))
    main.append(shell("A40-V23-C38-gate-r2", ["A40-V23-C38-verdict"],
                      "card 38 pre-set extension gate: exit 0 only if the verdict reads UNCERTAIN at 100 pairs per run",
                      f"{PY} scripts/fullft/v23_verdict.py gate c38 - UNCERTAIN"))
    for sd in (19, 20, 21, 22):
        run = f"rearr_pw_h100_wa{sd}"
        main.append(fetch(run, "avg3", card).replace("  kind: shell\n", "  kind: shell\n  after: [A40-V23-C38-gate-avg3]\n  requires_pass: [A40-V23-C38-gate-avg3]\n", 1))
        sm = f"A40-v23-{run}-avg3-smoke"
        main.append(loop(sm, [f"A40-fetch-{run}-avg3"], f"smoke: {run}_avg3 (closed_loop/v23smoke)",
                         f"{EXP}/{run}_avg3/export_avg3.pt", f"{run}_avg3_smoke", t, ["--execute", "8", "--limit", "1"],
                         "closed_loop/v23smoke", timeout=3, smoke=True))
        main += shards(f"A40-v23-{run}-avg3-rearr", [sm], f"{card} described: {run}_avg3 on {t} 1-100",
                       f"{EXP}/{run}_avg3/export_avg3.pt", f"{run}_avg3", t, "closed_loop/v23")
        avg3 += ids(f"A40-v23-{run}-avg3-rearr")
        for tag in ("e30", "avg10"):
            p = f"A40-v23r2-{run}-{tag}-rearr"
            main += shards(p, ["A40-V23-C38-gate-r2"], f"card 38 pre-set extension: {run}_{tag} on {t} with r2",
                           f"{EXP}/{run}_{tag}/export_{tag}.pt", f"{run}_{tag}", t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
            r2 += ids(p)
    main.append(shell("A40-V23-C38-report-avg3", avg3, "card 38 report with avg3 (described)", f"{PY} scripts/fullft/v23_verdict.py c38"))
    main.append(shell("A40-V23-C38-ext-verdict", r2, "card 38 verdict after the pre-set extension (200 pairs per run)",
                      f"{PY} scripts/fullft/v23_verdict.py c38"))
    return "\n".join(main) + "\n", ""


def c41():
    run, card = "joint4", "plan v23 card 41 (registered 12-01 in gaas_queue.txt above joint4)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    short = {"swap_T": "swapT", "rearrange_blocks": "rearr", "put_back_block": "put", "swap_blocks": "swap"}
    part = {"swap_T": "swap_T", "rearrange_blocks": "rearrange", "put_back_block": "put_back", "swap_blocks": "swap"}
    refs = {"swap_T": ("swapT_joint3_e30", f"{EXP}/swapT_joint3_e30/export_e30.pt"),
            "rearrange_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "put_back_block": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "swap_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt")}
    main = ["# " + "-" * 115,
            "# 12-01 (Opus; plan v23 card 41): joint4 MAIN on the A40 (new archive). swap_T / rearrange / put_back / swap 1-100,",
            "# seed-42 banks, default noise, execute 8, closed_loop/v23. Verdict v23_verdict.py c41; pre-set r2 extension per part.", ""]
    for tag in ("e30", "e10", "e20"):
        main.append(fetch(run, tag, card))
    main.append(loop(f"A40-v23-{run}-e30-smoke", [f"A40-fetch-{run}-e30", "A40-prep2-swap_T"],
                     f"smoke: {run}_e30, swap_T scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e30"), f"{run}_e30_smoke", "swap_T", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke",
                     timeout=3, smoke=True))
    allmain = []
    for tk, s in short.items():
        after = [f"A40-v23-{run}-e30-smoke"] + (["A40-prep2-rearrange_blocks"] if tk == "rearrange_blocks" else [])
        p_ = f"A40-v23-{run}-e30-{s}"
        main += shards(p_, after, f"{card} MAIN: {run}_e30 on {tk} 1-100", ck("e30"), f"{run}_e30", tk, "closed_loop/v23")
        allmain += ids(p_)
    main.append(shell("A40-V23-C41-verdict", allmain,
                      "plan v23 card 41 verdict: v23_verdict.py c41 (swap_T / rearrange HOLDS / LOSES -0.10 -> ONE MODEL HOLDS "
                      "BOTH / LOSES <task> / UNCERTAIN; put_back / swap -0.05; rearrange LOSES or HARM -> tell the user)",
                      f"{PY} scripts/fullft/v23_verdict.py c41"))
    for tk, s in short.items():
        gid = f"A40-V23-C41-gate-r2-{s}"
        main.append(shell(gid, ["A40-V23-C41-verdict"],
                          f"card 41 pre-set extension gate ({part[tk]}): exit 0 only if that part reads UNCERTAIN at 100 pairs",
                          f"{PY} scripts/fullft/v23_verdict.py gate c41 {part[tk]} UNCERTAIN"))
        a = ids(f"A40-v23r2-{run}-e30-{s}") + ids(f"A40-v23r2-c41ref-{refs[tk][0]}-{s}")
        main += shards(f"A40-v23r2-{run}-e30-{s}", [gid], f"card 41 pre-set extension: {run}_e30 on {tk} with r2",
                       ck("e30"), f"{run}_e30", tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main += shards(f"A40-v23r2-c41ref-{refs[tk][0]}-{s}", [gid], f"card 41 pre-set extension: {refs[tk][0]} on {tk} with r2",
                       refs[tk][1], refs[tk][0], tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main.append(shell(f"A40-V23-C41-ext-verdict-{s}", a, f"card 41 verdict after the {part[tk]} extension (200 pairs)",
                          f"{PY} scripts/fullft/v23_verdict.py c41"))
    desc = ["# 12-01 (Opus; plan v23 card 41, described): joint4 e10 / e20 on swap_T and rearrange_blocks 1-100.", ""]
    for tag in ("e10", "e20"):
        sm = f"A40-v23-{run}-{tag}-smoke"
        desc.append(loop(sm, [f"A40-fetch-{run}-{tag}", "A40-prep2-swap_T"],
                         f"smoke: {run}_{tag}, swap_T scene 1 (closed_loop/v23smoke)", ck(tag), f"{run}_{tag}_smoke",
                         "swap_T", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke", timeout=3, smoke=True))
        for tk in ("swap_T", "rearrange_blocks"):
            desc += shards(f"A40-v23-{run}-{tag}-{short[tk]}", [sm] + (["A40-prep2-rearrange_blocks"] if tk == "rearrange_blocks" else []),
                           f"{card} described: {run}_{tag} on {tk} 1-100", ck(tag), f"{run}_{tag}", tk, "closed_loop/v23")
    desc.append(shell("A40-V23-C41-report-e10e20", sum([ids(f"A40-v23-{run}-{tg}-{x}") for tg in ("e10", "e20") for x in ("swapT", "rearr")], []),
                      "card 41 report with the e10 / e20 cells (described)", f"{PY} scripts/fullft/v23_verdict.py c41"))
    return "\n".join(main) + "\n", "\n".join(desc) + "\n"


def c40():
    """Card 40 press_g400 (new H200, about 12-02 17:00 -> e5 about 12-03 19:30, e10 about 12-04 22:00). MAIN e10 on
    press_button 1-100 (closed_loop/v23); verdict c40; pre-set r2 extension (gated); described e5 and record off at test
    time on scenes 1-50 (MWAM_LEDGER=off, closed_loop/v23off, label press_g400_e10_off)."""
    run, card, t = "press_g400", "plan v23 card 40 (registered 12-01 in gaas_queue.txt above press_g400)", "press_button"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    main = ["# " + "-" * 115,
            "# 12-01 (Opus; plan v23 card 40, user 16:08 item A): press_g400 MAIN on the A40 (new archive). press_button 1-100,",
            "# seed-42 bank, default noise, execute 8, nothing privileged, closed_loop/v23. Verdict v23_verdict.py c40 (written and",
            "# synthetic-tested before any episode); pre-set r2 extension released by v23_verdict.py gate c40 - UNCERTAIN.", ""]
    for tag in ("e10", "e5"):
        main.append(fetch(run, tag, card))
    main.append(loop(f"A40-v23-{run}-e10-smoke", [f"A40-fetch-{run}-e10", "A40-prep2-press_button"],
                     f"smoke: {run}_e10, press_button scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e10"), f"{run}_e10_smoke", t, ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke",
                     timeout=3, smoke=True))
    p_ = f"A40-v23-{run}-e10-press"
    main += shards(p_, [f"A40-v23-{run}-e10-smoke"], f"{card} MAIN: {run}_e10 on {t} 1-100", ck("e10"), f"{run}_e10", t,
                   "closed_loop/v23")
    main.append(shell("A40-V23-C40-verdict", ids(p_),
                      "plan v23 card 40 verdict: v23_verdict.py c40 (SESOI +0.15 against press_fast e30 = 26 -> COVERAGE HELPS "
                      "PRESS / NOT COVERAGE-LIMITED AT 400 / UNCERTAIN)", f"{PY} scripts/fullft/v23_verdict.py c40"))
    main.append(shell("A40-V23-C40-gate-r2", ["A40-V23-C40-verdict"],
                      "card 40 pre-set extension gate: exit 0 only if the verdict reads UNCERTAIN at 100 pairs",
                      f"{PY} scripts/fullft/v23_verdict.py gate c40 - UNCERTAIN"))
    a = ids(f"A40-v23r2-{run}-e10-press") + ids("A40-v23r2-c40ref-press_fast_e30-press")
    main += shards(f"A40-v23r2-{run}-e10-press", ["A40-V23-C40-gate-r2"], f"card 40 pre-set extension: {run}_e10 with r2",
                   ck("e10"), f"{run}_e10", t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
    main += shards("A40-v23r2-c40ref-press_fast_e30-press", ["A40-V23-C40-gate-r2"],
                   "card 40 pre-set extension: press_fast_e30 with r2", f"{EXP}/press_fast_e30/export_e30.pt", "press_fast_e30", t,
                   "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
    main.append(shell("A40-V23-C40-ext-verdict", a, "card 40 verdict after the pre-set extension (200 pairs)",
                      f"{PY} scripts/fullft/v23_verdict.py c40"))
    desc = ["# 12-01 (Opus; plan v23 card 40, described): press_g400 e5 on press_button 1-100; e10 with the record off at test",
            "# time (MWAM_LEDGER=off) on scenes 1-50 (closed_loop/v23off).", ""]
    desc.append(loop(f"A40-v23-{run}-e5-smoke", [f"A40-fetch-{run}-e5", "A40-prep2-press_button"],
                     f"smoke: {run}_e5, press_button scene 1 (closed_loop/v23smoke)", ck("e5"), f"{run}_e5_smoke", t,
                     ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke", timeout=3, smoke=True))
    desc += shards(f"A40-v23-{run}-e5-press", [f"A40-v23-{run}-e5-smoke"], f"{card} described: {run}_e5 on {t} 1-100", ck("e5"),
                   f"{run}_e5", t, "closed_loop/v23")
    desc += shards(f"A40-v23off-{run}-e10-press", [f"A40-v23-{run}-e10-smoke"],
                   f"{card} described: {run}_e10 with the record off at test time, {t} 1-50", ck("e10"), f"{run}_e10_off", t,
                   "closed_loop/v23off", env={"MWAM_LEDGER": "off"}, n=5, limit=50)
    desc.append(shell("A40-V23-C40-report-e5-off", ids(f"A40-v23-{run}-e5-press") + ids(f"A40-v23off-{run}-e10-press", 5),
                      "card 40 report with e5 and the record-off cells (described)", f"{PY} scripts/fullft/v23_verdict.py c40"))
    return "\n".join(main) + "\n", "\n".join(desc) + "\n"


C42_SHORT = {"put_back_block": "put", "swap_blocks": "swap", "cover_blocks": "cover", "battery_try": "batt",
             "rearrange_blocks": "rearr", "swap_T": "swapT", "blocks_ranking_try": "rank", "press_button": "press",
             "observe_and_pickup": "obs"}
C42_REF = {"put_back_block": "ar2_prop_e30", "swap_blocks": "ar2_prop_e30", "cover_blocks": "cover_arprop_e30",
           "battery_try": "battery_arprop_e30", "rearrange_blocks": "rearr_joint3_e30", "swap_T": "swapT_joint3_e30",
           "blocks_ranking_try": "ranking_v3a_e30", "press_button": "press_fast_e30", "observe_and_pickup": "obs_arprop_e30"}
C42_ALARM = ("put_back_block", "swap_blocks", "cover_blocks", "battery_try")
PREP2 = {"rearrange_blocks", "press_button", "blocks_ranking_try", "cover_blocks", "observe_and_pickup", "battery_try", "swap_T"}


def c42():
    """Card 42 joint9 (old H200, after R1; e10 about 12-05, e30 about 12-12). MAIN e30 nine tasks and the e20 interference
    alarm (put_back / swap / cover / battery) go first (verdict evaluations); the other e20 cells and e10 are described
    (after ANCHOR_DESC). Smokes: put_back scene 1 per archive; blocks_ranking_try scene 1 on e30 as well (the per-task
    record size 69 runs only there) gates the ranking shards."""
    run, card = "joint9", "plan v23 card 42 (registered 12-01 in h200_queue.txt above smoke_joint9, eea765d)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731

    def smoke(tag, task):
        s = C42_SHORT[task]
        return loop(f"A40-v23-{run}-{tag}-smoke-{s}", [f"A40-fetch-{run}-{tag}"] + ([f"A40-prep2-{task}"] if task in PREP2 else []),
                    f"smoke: {run}_{tag}, {task} scene 1, one episode finishes on the A40 (closed_loop/v23smoke)", ck(tag),
                    f"{run}_{tag}_smoke", task, ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke", timeout=4, smoke=True)

    def after_of(tag, task):
        sm = f"A40-v23-{run}-{tag}-smoke-" + ("rank" if (tag == "e30" and task == "blocks_ranking_try") else "put")
        return [sm] + ([f"A40-prep2-{task}"] if task in PREP2 else [])

    main = ["# " + "-" * 115,
            "# 12-01 (Opus; plan v23 card 42, user 16:08 item C): joint9 (one model, nine tasks) on the A40. MAIN e30 on the",
            "# nine tasks 1-100 and the e20 interference alarm (put_back / swap / cover / battery below 80 -> switch-back",
            "# condition 7) first; seed-42 banks, default noise, execute 8, closed_loop/v23. Verdict v23_verdict.py c42 (written",
            "# and synthetic-tested before any episode); pre-set r2 extension per task, released by v23_verdict.py gate c42.", ""]
    for tag in ("e30", "e20", "e10"):
        main.append(fetch(run, tag, card))
    main.append(smoke("e30", "put_back_block"))
    main.append(smoke("e30", "blocks_ranking_try"))
    allmain = []
    for t, s in C42_SHORT.items():
        p_ = f"A40-v23-{run}-e30-{s}"
        main += shards(p_, after_of("e30", t), f"{card} MAIN: {run}_e30 on {t} 1-100", ck("e30"), f"{run}_e30", t, "closed_loop/v23")
        allmain += ids(p_)
    main.append(shell("A40-V23-C42-verdict", allmain,
                      "plan v23 card 42 verdict: v23_verdict.py c42 (seven tasks HOLDS / LOSES at -0.05 / -0.10 -> UNIFIED MODEL "
                      "HOLDS / LOSES <tasks>; press / find-same beside with card 39's MAIN rule; switch-back conditions 7 and 9)",
                      f"{PY} scripts/fullft/v23_verdict.py c42"))
    for t, s in C42_SHORT.items():
        gid = f"A40-V23-C42-gate-r2-{s}"
        ref = C42_REF[t]
        main.append(shell(gid, ["A40-V23-C42-verdict"],
                          f"card 42 pre-set extension gate ({t}): exit 0 only if that task reads UNCERTAIN at 100 pairs",
                          f"{PY} scripts/fullft/v23_verdict.py gate c42 {t} UNCERTAIN"))
        a = ids(f"A40-v23r2-{run}-e30-{s}") + ids(f"A40-v23r2-c42ref-{ref}-{s}")
        main += shards(f"A40-v23r2-{run}-e30-{s}", [gid], f"card 42 pre-set extension: {run}_e30 on {t} with r2",
                       ck("e30"), f"{run}_e30", t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main += shards(f"A40-v23r2-c42ref-{ref}-{s}", [gid], f"card 42 pre-set extension: {ref} on {t} with r2",
                       f"{EXP}/{ref}/export_e30.pt", ref, t, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main.append(shell(f"A40-V23-C42-ext-verdict-{s}", a, f"card 42 verdict after the {t} extension (200 pairs)",
                          f"{PY} scripts/fullft/v23_verdict.py c42"))
    main.append(smoke("e20", "put_back_block"))
    alarm = []
    for t in C42_ALARM:
        p_ = f"A40-v23-{run}-e20-{C42_SHORT[t]}"
        main += shards(p_, after_of("e20", t), f"{card} interference alarm: {run}_e20 on {t} 1-100", ck("e20"), f"{run}_e20", t,
                       "closed_loop/v23")
        alarm += ids(p_)
    main.append(shell("A40-V23-C42-alarm-e20", alarm,
                      "card 42 interference alarm (registered before the run): e20 put_back / swap / cover / battery below 80 "
                      "-> switch-back condition 7, tell the user (v23_verdict.py c42, interference_alarm_e20)",
                      f"{PY} scripts/fullft/v23_verdict.py c42"))
    desc = ["# 12-01 (Opus; plan v23 card 42, described): joint9 e20 on the other five tasks and e10 on the nine tasks, 1-100.", ""]
    rest = []
    for t in C42_SHORT:
        if t in C42_ALARM:
            continue
        p_ = f"A40-v23-{run}-e20-{C42_SHORT[t]}"
        desc += shards(p_, after_of("e20", t), f"{card} described: {run}_e20 on {t} 1-100", ck("e20"), f"{run}_e20", t, "closed_loop/v23")
        rest += ids(p_)
    desc.append(smoke("e10", "put_back_block"))
    for t, s in C42_SHORT.items():
        p_ = f"A40-v23-{run}-e10-{s}"
        desc += shards(p_, after_of("e10", t), f"{card} described: {run}_e10 on {t} 1-100", ck("e10"), f"{run}_e10", t, "closed_loop/v23")
        rest += ids(p_)
    desc.append(shell("A40-V23-C42-report-e10e20", rest, "card 42 report with the e10 / e20 cells (described)",
                      f"{PY} scripts/fullft/v23_verdict.py c42"))
    return "\n".join(main) + "\n", "\n".join(desc) + "\n"

D19 = [("rearrange_blocks", "rearr_joint3_e30", "e30"), ("swap_T", "swapT_joint3_e30", "e30"),
       ("observe_and_pickup", "obs_s1600_e10", "e10"), ("observe_and_pickup", "obs_ar_e30", "e30")]
D19_SHORT = {"rearr_joint3_e30": "rearr", "swapT_joint3_e30": "swapT", "obs_s1600_e10": "obs1600", "obs_ar_e30": "obsar"}


def d19():
    """Diagnostic 19 (plan v23 tonight-doc 6.5; user 16:08 item D): the evaluation-seed-0 bank (official rule, seed 0 ->
    scene seeds from 100,000; the first 100 expert-feasible) for rearrange / swap_T / observe_and_pickup, check 32
    (check32.py bank; any overlap holds the evaluations), then the four cells 1-100 at each one's main-table setting
    (execute 8) -> closed_loop/d19, labels <label>_s0; report diag_v23.py d19. Placed at the end of the diagnostics
    (after diagnostic 18), before the described e10 / e20 evaluations. Returns the block for ANCHOR_DESC (inserted
    BEFORE it)."""
    out = ["# " + "-" * 115,
           "# 12-01 (Opus; plan v23 diagnostic 19, user 16:08 item D; described only): the evaluation-seed-0 bank and four",
           "# cells on it. The bank is only reported, never used to choose anything (automation item 9). Check 32 first.", ""]
    banks = []
    for t in sorted({x[0] for x in D19}):
        bid = f"A40-BANK-seed0-{t}"
        banks.append(bid)
        out.append(f"""- id: {bid}
  lane: a40
  kind: shell
  after: [A40-d18-report100]
  need_mib: 8000
  timeout_h: 10
  hypothesis: {q(f"plan v23 diagnostic 19: the evaluation-seed-0 bank of {t} (official eval_policy rule, st_seed = 100000 x (1 + 0); the first 100 expert-feasible seeds; a seed whose expert raises is skipped as the official evaluation does) -> closed_loop/scenes_seed0_n100_{t}; only reported, never used to choose")}
  command: "C={{O}}/closed_loop; P=/opt/mwam/bin/python; S=/workspace/FastWAM-memory2/scripts/memory_v2/official_scenes.py; t={t}; B=$C/scenes_seed0_n100_$t; cd /workspace/FastWAM-memory2; for i in $(seq 1 60); do $P $S complete $B $t 100 && break; PYTHONPATH=src CUDA_VISIBLE_DEVICES={{GPU}} $P -m fastwam.memory_v2.online plan --seed 0 --episodes 100 --tasks $t --output $B && continue; $P $S skip-expert-error $B $t; rc=$?; [ $rc -eq 1 ] && exit 1; done; $P $S complete $B $t 100"
  pass_if: "m['rc'] == 0"
""")
    out.append(shell("A40-check32", banks,
                     "plan v23 check 32: the seed-0 banks against the official demos' seeds (seed.txt where present; the 5090 "
                     "reports the rest), every other bank here and every generated seed (>= 10M); exit 0 only without overlap "
                     "(1-10 overlapping: drop and refill by hand; > 10: ask the user)",
                     f"{PY} scripts/fullft/check32.py bank " + " ".join(sorted({x[0] for x in D19}))))
    alls = []
    for t, lab, tag in D19:
        p_ = f"A40-d19-{D19_SHORT[lab]}"
        for k in range(10):
            txt = loop(f"{p_}-s{k}", ["A40-check32", f"A40-prep2-{t}"],
                       f"plan v23 diagnostic 19 (described): {lab} on {t}, evaluation-seed-0 bank 1-100, execute 8 (its "
                       f"main-table setting); shard {k} of 10", f"{EXP}/{lab}/export_{tag}.pt", f"{lab}_s0", t,
                       ["--execute", "8", "--limit", "100", "--shard", f"{k}/10"], "closed_loop/d19")
            out.append(txt.replace(f"closed_loop/scenes_seed42_n100_{t}", f"closed_loop/scenes_seed0_n100_{t}"))
        alls += ids(p_)
    out.append(shell("A40-d19-report", alls,
                     "plan v23 diagnostic 19 report: diag_v23.py d19 (each cell beside its seed-42 number; any cell 10 or more "
                     "points apart -> switch-back condition 6, tell the user)", f"{PY} scripts/fullft/diag_v23.py d19"))
    return "\n".join(out) + "\n"


def c46():
    run, card = "rank_joint4", "card 46 (registered 12-03 in gaas_queue.txt above rank_joint4; user 12-03 09:1x)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    short = {"blocks_ranking_try": "rank", "rearrange_blocks": "rearr", "put_back_block": "put", "swap_blocks": "swap"}
    part = {"blocks_ranking_try": "ranking", "rearrange_blocks": "rearrange", "put_back_block": "put_back", "swap_blocks": "swap"}
    refs = {"blocks_ranking_try": ("ranking_v3a_e30", f"{EXP}/ranking_v3a_e30/export_e30.pt"),
            "rearrange_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "put_back_block": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt"),
            "swap_blocks": ("rearr_joint3_e30", f"{EXP}/rearr_joint3_e30/export_e30.pt")}
    prep = {"blocks_ranking_try": ["A40-prep2-blocks_ranking_try"], "rearrange_blocks": ["A40-prep2-rearrange_blocks"]}
    main = ["# " + "-" * 115,
            "# 12-03 (Opus; card 46, user 09:1x): rank_joint4 MAIN on the A40 (new archive). ranking / rearrange / put_back /",
            "# swap 1-100, seed-42 banks, default noise, execute 8, closed_loop/v23. Verdict v23_verdict.py c46; pre-set r2 per part.", ""]
    for tag in ("e30", "e10", "e20"):
        main.append(fetch(run, tag, card))
    main.append(loop(f"A40-v23-{run}-e30-smoke", [f"A40-fetch-{run}-e30"] + prep["blocks_ranking_try"],
                     f"smoke: {run}_e30, blocks_ranking_try scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e30"), f"{run}_e30_smoke", "blocks_ranking_try", ["--execute", "8", "--limit", "1"],
                     "closed_loop/v23smoke", timeout=4, smoke=True))
    allmain = []
    for tk, s in short.items():
        p_ = f"A40-v23-{run}-e30-{s}"
        main += shards(p_, [f"A40-v23-{run}-e30-smoke"] + prep.get(tk, []), f"{card} MAIN: {run}_e30 on {tk} 1-100",
                       ck("e30"), f"{run}_e30", tk, "closed_loop/v23")
        allmain += ids(p_)
    main.append(shell("A40-V23-C46-verdict", allmain,
                      "card 46 verdict: v23_verdict.py c46 (ranking HELPS / NO HELP, SESOI +0.05; rearrange HOLDS / LOSES "
                      "-0.10; put_back / swap NO HARM / HARM -0.05; rearrange LOSES or HARM -> tell the user)",
                      f"{PY} scripts/fullft/v23_verdict.py c46"))
    for tk, s in short.items():
        gid = f"A40-V23-C46-gate-r2-{s}"
        main.append(shell(gid, ["A40-V23-C46-verdict"],
                          f"card 46 pre-set extension gate ({part[tk]}): exit 0 only if that part reads UNCERTAIN at 100 pairs",
                          f"{PY} scripts/fullft/v23_verdict.py gate c46 {part[tk]} UNCERTAIN"))
        a = ids(f"A40-v23r2-{run}-e30-{s}") + ids(f"A40-v23r2-c46ref-{refs[tk][0]}-{s}")
        main += shards(f"A40-v23r2-{run}-e30-{s}", [gid] + prep.get(tk, []), f"card 46 pre-set extension: {run}_e30 on {tk} with r2",
                       ck("e30"), f"{run}_e30", tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main += shards(f"A40-v23r2-c46ref-{refs[tk][0]}-{s}", [gid] + prep.get(tk, []),
                       f"card 46 pre-set extension: {refs[tk][0]} on {tk} with r2",
                       refs[tk][1], refs[tk][0], tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main.append(shell(f"A40-V23-C46-ext-verdict-{s}", a, f"card 46 verdict after the {part[tk]} extension (200 pairs)",
                          f"{PY} scripts/fullft/v23_verdict.py c46"))
    desc = ["# 12-03 (Opus; card 46, described): rank_joint4 e10 / e20 on blocks_ranking_try and rearrange_blocks 1-100.", ""]
    for tag in ("e10", "e20"):
        sm = f"A40-v23-{run}-{tag}-smoke"
        desc.append(loop(sm, [f"A40-fetch-{run}-{tag}"] + prep["blocks_ranking_try"],
                         f"smoke: {run}_{tag}, blocks_ranking_try scene 1 (closed_loop/v23smoke)", ck(tag), f"{run}_{tag}_smoke",
                         "blocks_ranking_try", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke", timeout=4, smoke=True))
        for tk in ("blocks_ranking_try", "rearrange_blocks"):
            desc += shards(f"A40-v23-{run}-{tag}-{short[tk]}", [sm] + prep.get(tk, []),
                           f"{card} described: {run}_{tag} on {tk} 1-100", ck(tag), f"{run}_{tag}", tk, "closed_loop/v23")
    desc.append(shell("A40-V23-C46-report-e10e20", sum([ids(f"A40-v23-{run}-{tg}-{x}") for tg in ("e10", "e20") for x in ("rank", "rearr")], []),
                      "card 46 report with the e10 / e20 cells (described)", f"{PY} scripts/fullft/v23_verdict.py c46"))
    return "\n".join(main) + "\n", "\n".join(desc) + "\n"


def c44():
    """12-05 (Opus): card 44 ar_joint4 MAIN (rearrange / swap_T / swap; put_back described) against joint4 e30, both in
    closed_loop/v23; verdict v23_verdict.py c44; pre-set r2 extension per part, both arms (gated)."""
    run, card = "ar_joint4", "plan v23 card 44 (registered 12-05 in gaas_queue.txt above ar_joint4)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    short = {"rearrange_blocks": "rearr", "swap_T": "swapT", "swap_blocks": "swap", "put_back_block": "put"}
    part = {"rearrange_blocks": "rearrange", "swap_T": "swap_T", "swap_blocks": "swap"}
    main = ["# " + "-" * 115,
            "# 12-05 (Opus; plan v23 card 44, card 41 read ONE MODEL HOLDS BOTH): ar_joint4 MAIN on the A40 (new archive).",
            "# rearrange / swap_T / swap (MAIN) and put_back (described) 1-100, seed-42 banks, default noise, execute 8,",
            "# closed_loop/v23 beside joint4_e30. Verdict v23_verdict.py c44 (written and synthetic-tested before any episode).", ""]
    main.append(fetch(run, "e30", card))
    main.append(loop(f"A40-v23-{run}-e30-smoke", [f"A40-fetch-{run}-e30", "A40-prep2-swap_T"],
                     f"smoke: {run}_e30, swap_T scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e30"), f"{run}_e30_smoke", "swap_T", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke",
                     timeout=3, smoke=True))
    allmain = []
    for tk, s_ in short.items():
        after = [f"A40-v23-{run}-e30-smoke"] + (["A40-prep2-rearrange_blocks"] if tk == "rearrange_blocks" else [])
        p_ = f"A40-v23-{run}-e30-{s_}"
        main += shards(p_, after, f"{card} {'MAIN' if tk in part else 'described'}: {run}_e30 on {tk} 1-100", ck("e30"),
                       f"{run}_e30", tk, "closed_loop/v23")
        allmain += ids(p_)
    main.append(shell("A40-V23-C44-verdict", allmain,
                      "plan v23 card 44 verdict: v23_verdict.py c44 (per task RECORD NEEDED UNDER CO-TRAINING / RECORD NOT NEEDED / "
                      "UNCERTAIN, SESOI +0.15; all three NOT NEEDED -> back-to-Fable condition 8)",
                      f"{PY} scripts/fullft/v23_verdict.py c44"))
    for tk, pt in part.items():
        s_ = short[tk]
        gid = f"A40-V23-C44-gate-r2-{s_}"
        main.append(shell(gid, ["A40-V23-C44-verdict"],
                          f"card 44 pre-set extension gate ({pt}): exit 0 only if that part reads UNCERTAIN at 100 pairs",
                          f"{PY} scripts/fullft/v23_verdict.py gate c44 {pt} UNCERTAIN"))
        a = ids(f"A40-v23r2-{run}-e30-{s_}") + ids(f"A40-v23r2-c44ref-joint4_e30-{s_}")
        main += shards(f"A40-v23r2-{run}-e30-{s_}", [gid], f"card 44 pre-set extension: {run}_e30 on {tk} with r2",
                       ck("e30"), f"{run}_e30", tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main += shards(f"A40-v23r2-c44ref-joint4_e30-{s_}", [gid], f"card 44 pre-set extension: joint4_e30 on {tk} with r2",
                       f"{EXP}/joint4_e30/export_e30.pt", "joint4_e30", tk, "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
        main.append(shell(f"A40-V23-C44-ext-verdict-{s_}", a, f"card 44 verdict after the {pt} extension (200 pairs)",
                          f"{PY} scripts/fullft/v23_verdict.py c44"))
    return "\n".join(main) + "\n", ""


def j4s18():
    """12-05 (Opus): joint4_s18 (card 41's registered seed extension) e30 on the four tasks 1-100, closed_loop/v23, execute
    8 (the protocol of card 41's verdict); the c41 report then carries it beside joint4 (described)."""
    run, card = "joint4_s18", "card 41 seed extension (registered 12-01 above joint4; line added 12-05 above joint4_s18)"
    ck = lambda tag: f"{EXP}/{run}_{tag}/export_{tag}.pt"                       # noqa: E731
    short = {"swap_T": "swapT", "rearrange_blocks": "rearr", "put_back_block": "put", "swap_blocks": "swap"}
    main = ["# " + "-" * 115,
            "# 12-05 (Opus; card 41 read ONE MODEL HOLDS BOTH -> joint4_s18 into the slot lists): joint4_s18 e30 on the A40,",
            "# swap_T / rearrange / put_back / swap 1-100, seed-42 banks, default noise, execute 8, closed_loop/v23.", ""]
    main.append(fetch(run, "e30", card))
    main.append(loop(f"A40-v23-{run}-e30-smoke", [f"A40-fetch-{run}-e30", "A40-prep2-swap_T"],
                     f"smoke: {run}_e30, swap_T scene 1, one episode finishes on the A40 (closed_loop/v23smoke)",
                     ck("e30"), f"{run}_e30_smoke", "swap_T", ["--execute", "8", "--limit", "1"], "closed_loop/v23smoke",
                     timeout=3, smoke=True))
    allx = []
    for tk, s_ in short.items():
        after = [f"A40-v23-{run}-e30-smoke"] + (["A40-prep2-rearrange_blocks"] if tk == "rearrange_blocks" else [])
        p_ = f"A40-v23-{run}-e30-{s_}"
        main += shards(p_, after, f"{card}: {run}_e30 on {tk} 1-100", ck("e30"), f"{run}_e30", tk, "closed_loop/v23")
        allx += ids(p_)
    main.append(shell("A40-V23-C41-report-s18", allx, "card 41 report with joint4_s18 beside joint4 (seed extension, described)",
                      f"{PY} scripts/fullft/v23_verdict.py c41"))
    return "\n".join(main) + "\n", ""


BLOCKS = {"c39": c39, "c38": c38, "c41": c41, "c42": c42, "c40": c40, "c46": c46, "c44": c44, "j4s18": j4s18}


def main():
    names = sys.argv[1:]
    text = YAML.read_text()
    if ANCHOR_DIAG not in text:
        raise SystemExit("anchor of the diagnostics block not found")
    if ANCHOR_DESC not in text:
        i = text.index("- id: A40-d18-report100")
        j = text.index("\n\n", i) + 2
        text = text[:j] + ANCHOR_DESC + "\n\n" + text[j:]
    for name in names:
        if name == "d19":
            blk = d19()
            new_ids = [ln.split("id: ", 1)[1].strip() for ln in blk.splitlines() if ln.startswith("- id: ")]
            dup = [x for x in new_ids if f"- id: {x}\n" in text]
            if dup:
                raise SystemExit(f"d19: ids already in the file: {dup[:5]}")
            text = text.replace(ANCHOR_DESC, blk + "\n" + ANCHOR_DESC, 1)
            print(f"d19: {len(new_ids)} tasks")
            continue
        main_txt, desc_txt = BLOCKS[name]()
        new_ids = [ln.split("id: ", 1)[1].strip() for ln in (main_txt + desc_txt).splitlines() if ln.startswith("- id: ")]
        dup = [x for x in new_ids if f"- id: {x}\n" in text]
        if dup:
            raise SystemExit(f"{name}: ids already in the file: {dup[:5]}")
        text = text.replace(ANCHOR_DIAG, main_txt + "\n" + ANCHOR_DIAG, 1)
        if desc_txt:
            j = text.index(ANCHOR_DESC) + len(ANCHOR_DESC) + 1
            text = text[:j] + "\n" + desc_txt + text[j:]
        print(f"{name}: {len(new_ids)} tasks")
    YAML.write_text(text)


if __name__ == "__main__":
    main()
