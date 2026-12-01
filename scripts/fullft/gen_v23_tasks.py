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


BLOCKS = {"c39": c39, "c38": c38, "c41": c41}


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
