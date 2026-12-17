"""12-12 (Opus; plan v25 = claude/MemWAM_Plan_v25_20261212.md, user approved 14:38): writes the plan v25 A40 tasks into
scripts/memory_v2/jobs/queue5_tasks.yaml, before the diagnostics anchor of plan v23 (new archives' verdict evaluations
come first in the file = first in the A40 order). An id already in the file is never written twice; run a block once.
  c51   card 51 press_dense (new H200): fetch e30, smoke, MAIN e30 on press_button 1-100 (closed_loop/v25), verdict
        v25_verdict.py c51, the pre-set r2 extension (gated; press_fast_e30's r2 episodes exist from card 40's extension)
  c52   card 52 press_evframes (old H200): the same with v25_verdict.py c52
  g53   card 53's data: about 1260 more generated press scenes (press_gen_more_a40.sh: official, render, four
        workers, probe, finish)
  d25   ablation 2 zero-training analysis: record off on press for joint9 e30 / press_fast e30, diag_v25.py d25
  e54   card 54's events: robomme_gen_events_a40.sh per task after its encoding (diag/<Task>_gen400_v3c)
  n54   12-14 re-run: the normalisation (dense_robomme_v1's statistics) + upload per task, then its events again
  r54   12-14: dense_robomme_v1 is no longer on the cache relay (the new H200's copy went with R2): the A40's copy back up
  h02   paper skeleton H-02 (RoboMME by K) + H-13 (1) (RMBench task order), CPU
  h17   paper skeleton H-17 (press: no new decision during a press) + H-03 (a) seed-0 default
  e2    paper prep E2: null events (pause / fidget, visible / hidden) on card 43's three RoboMME arms, robomme_e2_verdict.py
  c54   card 54 robomme_g400_arprop (new H200): fetch e5 / e3, e5 on PickXtimes / BinFill x default / r2 (one
        resident client: a chain), verdict robomme_c54_verdict.py, the pre-set r3 extension when due, e3 described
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


def press_card(run, card_no, where, ep="e30", ref_note="press_fast e30 = 26", extra_ep=None):
    """One plan v25 press card: MAIN e30 against press_fast e30 (26) + the gated r2 extension."""
    card = f"plan v25 card {card_no} {run} ({where}; registered 12-12 above its line)"
    t = "press_button"
    ck = f"{EXP}/{run}_{ep}/export_{ep}.pt"
    V = f"A40-V25-C{card_no}"
    out = ["# " + "-" * 115,
           f"# 12-12 (Opus; plan v25 card {card_no}, user approved 14:38): {run} MAIN on the A40. press_button 1-100, seed-42 bank,",
           "# default noise, execute 8, closed_loop/v25. Verdict v25_verdict.py "
           f"c{card_no} (synthetic-tested before any episode); pre-set r2",
           f"# extension released by v25_verdict.py gate V25_C{card_no} UNCERTAIN (press_fast_e30's r2 episodes exist, card 40).", ""]
    out.append(fetch(run, ep, card))
    out.append(loop(f"A40-v25-{run}-{ep}-smoke", [f"A40-fetch-{run}-{ep}", "A40-prep2-press_button"],
                    f"smoke: {run}_{ep}, press_button scene 1, one episode finishes on the A40 (closed_loop/v25smoke)",
                    ck, f"{run}_{ep}_smoke", t, ["--execute", "8", "--limit", "1"], "closed_loop/v25smoke",
                    timeout=3, smoke=True))
    p_ = f"A40-v25-{run}-{ep}-press"
    out += shards(p_, [f"A40-v25-{run}-{ep}-smoke"], f"{card} MAIN: {run}_{ep} on {t} 1-100", ck, f"{run}_{ep}", t,
                  "closed_loop/v25")
    out.append(shell(f"{V}-verdict", ids(p_),
                     f"plan v25 card {card_no} verdict: v25_verdict.py c{card_no} (against {ref_note}: D >= +0.15 "
                     "and CI lower > 0 -> HELPS PRESS; CI upper < +0.15 -> NO HELP; else UNCERTAIN)",
                     f"{PY} scripts/fullft/v25_verdict.py c{card_no}"))
    out.append(shell(f"{V}-gate-r2", [f"{V}-verdict"],
                     f"card {card_no} pre-set extension gate: exit 0 only if the verdict reads UNCERTAIN at 100 pairs",
                     f"{PY} scripts/fullft/v25_verdict.py gate V25_C{card_no} UNCERTAIN"))
    r2 = f"A40-v25r2-{run}-{ep}-press"
    out += shards(r2, [f"{V}-gate-r2"], f"card {card_no} pre-set extension: {run}_{ep} with r2", ck, f"{run}_{ep}", t,
                  "closed_loop/r2", env={"MWAM_NOISE_SALT": "r2"})
    out.append(shell(f"{V}-ext-verdict", ids(r2), f"card {card_no} verdict after the pre-set extension (200 pairs)",
                     f"{PY} scripts/fullft/v25_verdict.py c{card_no}"))
    if extra_ep:
        ck2 = f"{EXP}/{run}_{extra_ep}/export_{extra_ep}.pt"
        out.append(fetch(run, extra_ep, card))
        d_ = f"A40-v25-{run}-{extra_ep}-press"
        out += shards(d_, [f"A40-fetch-{run}-{extra_ep}", f"A40-v25-{run}-{ep}-smoke"], f"{card} described: {run}_{extra_ep} on {t} 1-100",
                      ck2, f"{run}_{extra_ep}", t, "closed_loop/v25")
    return "\n".join(out) + "\n"


def g53():
    """Card 53's data (plan v25 section 4): about 1260 more generated press_button scenes on the A40 (four workers)."""
    S = "cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES bash scripts/fullft/press_gen_more_a40.sh"
    why = "plan v25 card 53 data (user approved 12-12 14:38): about 1260 more generated press_button scenes (seeds 42M+)"
    out = ["# " + "-" * 115,
           "# 12-12 (Opus; plan v25 section 4, card 53's data): press_gen_more_a40.sh -- the official demos and reader config,",
           "# card 8's render gate, four generation workers (quota 7 per count pair each, seeds 42.0M / 42.2M / 42.4M / 42.6M+),",
           "# the probe set (42.9M+), then the merge, card 40's checks (cards mode, quota 28), the events file, the dense cache",
           "# dense_press_button_g1260_v1 -> the cache relay, diag/press_button_fast_g1260. A check FAIL stops before any cache.", ""]
    out.append(f"""- id: A40-v25-press-official
  lane: a40cpu
  kind: shell
  after: []
  need_mib: 0
  timeout_h: 12
  hypothesis: {g23.q(why + ": the official press_button demos where the checks read them (fetch.py, RMBench at the pinned revision) and the official cache's reader config (cache relay, manifest sha256)")}
  command: {g23.q(S.replace("GPU=$CUDA_VISIBLE_DEVICES ", "") + " official")}
  pass_if: "m['rc'] == 0"
""")
    out.append(f"""- id: A40-v25-press-render
  lane: a40
  kind: shell
  after: [A40-v25-press-official]
  requires_pass: [A40-v25-press-official]
  need_mib: 30000
  timeout_h: 6
  hypothesis: {g23.q(why + ": card 8's render gate on the official seeds 0-2 (FAIL -> nothing generated)")}
  command: {g23.q(S + " render")}
  pass_if: "m['rc'] == 0"
""")
    for k in range(4):
        out.append(f"""- id: A40-v25-press-gen-w{k}
  lane: a40
  kind: shell
  after: [A40-v25-press-render]
  requires_pass: [A40-v25-press-render]
  need_mib: 30000
  timeout_h: 72
  hypothesis: {g23.q(why + f": worker {k}, quota 7 per count pair (315 scenes) from seed {42000000 + k * 200000}")}
  command: {g23.q(S + f" worker {k}")}
  pass_if: "m['rc'] == 0"
""")
    out.append(f"""- id: A40-v25-press-probe
  lane: a40
  kind: shell
  after: [A40-v25-press-render]
  requires_pass: [A40-v25-press-render]
  need_mib: 30000
  timeout_h: 12
  hypothesis: {g23.q(why + ": the 8 probe scenes from 42,900,000 (one per N1 in 1-8; never trained on)")}
  command: {g23.q(S + " probe")}
  pass_if: "m['rc'] == 0"
""")
    out.append(f"""- id: A40-v25-press-finish
  lane: a40
  kind: shell
  after: [A40-v25-press-gen-w0, A40-v25-press-gen-w1, A40-v25-press-gen-w2, A40-v25-press-gen-w3, A40-v25-press-probe]
  requires_pass: [A40-v25-press-gen-w0, A40-v25-press-gen-w1, A40-v25-press-gen-w2, A40-v25-press-gen-w3, A40-v25-press-probe]
  need_mib: 30000
  timeout_h: 48
  hypothesis: {g23.q(why + ": merge, card 40's checks (cards mode, quota 28), events file, dense cache dense_press_button_g1260_v1, readiness part, cache relay and diag/press_button_fast_g1260")}
  command: {g23.q(S + " finish")}
  pass_if: "m['rc'] == 0"
""")
    return "\n".join(out) + "\n"


def d25():
    """Plan v25 section 3 (ablation 2, zero training): record off at test time on scenes 1-50 for joint9 e30 and
    press_fast e30 (closed_loop/v25off), then diag_v25.py d25."""
    t = "press_button"
    why = "plan v25 3, ablation 2 (described, zero training): does the nine-task model still read its record on press?"
    out = ["# " + "-" * 115,
           "# 12-12 (Opus; plan v25 section 3, ablation 2, zero training): press_button with the record off at test time",
           "# (MWAM_LEDGER=off) on scenes 1-50 for joint9 e30 and press_fast e30 (closed_loop/v25off); report diag_v25.py d25",
           "# (single -> four -> nine tasks with the same v3c writer; cover single vs nine). Described only.", ""]
    allids = []
    for label in ("joint9_e30", "press_fast_e30"):
        pre = f"A40-v25off-{label}-press"
        out += shards(pre, [], f"{why} {label} with the record off, {t} 1-50", f"{EXP}/{label}/export_e30.pt",
                      f"{label}_off", t, "closed_loop/v25off", env={"MWAM_LEDGER": "off"}, n=5, limit=50)
        allids += ids(pre, 5)
    out.append(shell("A40-D25-report", allids, "plan v25 3 ablation 2 report: diag_v25.py d25 (described)",
                     f"{PY} scripts/fullft/diag_v25.py d25"))
    return "\n".join(out) + "\n"


def e54():
    """Card 54's events (plan v25 5.3): the body record's V3C events for each generated RoboMME root, after its encoding."""
    why = "plan v25 card 54 data (user approved 12-12 14:38): events of the generated RoboMME demonstrations"
    out = ["# " + "-" * 115,
           "# 12-13 (Opus; plan v25 card 54's events): robomme_gen_events_a40.sh per task after its encoding -- the V3C events",
           "# of dense_robomme_gen400_<pick|bin>_v1 (robomme_events_v3c.py, check 30 a reading) -> diag/<Task>_gen400_v3c.", ""]
    for task in ("PickXtimes", "BinFill"):
        enc = f"A40-v25-robomme-gen-encode-{task}"
        out.append(f"""- id: A40-v25-robomme-gen-events-{task}
  lane: a40cpu
  kind: shell
  after: [{enc}]
  requires_pass: [{enc}]
  need_mib: 0
  timeout_h: 6
  hypothesis: {g23.q(why + f": {task}'s events file events_{task}_gen400_v3c.json and its check-30 reading, on the diag relay")}
  command: {g23.q(f"cd /workspace/FastWAM-memory2 && bash scripts/robomme/robomme_gen_events_a40.sh {task}")}
  pass_if: "m['rc'] == 0"
""")
    return "\n".join(out) + "\n"


def n54():
    """12-14 (Opus): the 12-13 encodings stopped at the upload (no CACHE.json: the normalisation step was missing from
    robomme_gen_encode_a40.sh). The same script again per task (its encoding is done and skipped), now normalising with
    dense_robomme_v1's statistics and uploading; then that task's events (the e54 tasks were skipped)."""
    why = "plan v25 card 54 data: normalise (dense_robomme_v1's statistics) and upload the generated RoboMME root"
    out = ["# " + "-" * 115,
           "# 12-14 (Opus; plan v25 card 54's data, again): the 12-13 encodings stopped at the upload (no CACHE.json; the",
           "# normalisation step robomme_norm.py was missing). Normalise with dense_robomme_v1's statistics (the A40's evaluation",
           "# de-normalises with them), upload, then the events (the first events tasks were skipped).", ""]
    for task in ("PickXtimes", "BinFill"):
        nid, eid = f"A40-v25-robomme-gen-norm-{task}", f"A40-v25-robomme-gen-events2-{task}"
        out.append(f"""- id: {nid}
  lane: a40cpu
  kind: shell
  after: []
  need_mib: 0
  timeout_h: 24
  hypothesis: {g23.q(why + f": {task}")}
  command: {g23.q(f"cd /workspace/FastWAM-memory2 && bash scripts/robomme/robomme_gen_encode_a40.sh {task}")}
  pass_if: "m['rc'] == 0"
""")
        out.append(f"""- id: {eid}
  lane: a40cpu
  kind: shell
  after: [{nid}]
  requires_pass: [{nid}]
  need_mib: 0
  timeout_h: 6
  hypothesis: {g23.q(f"plan v25 card 54 data: {task}'s events file events_{task}_gen400_v3c.json on the diag relay")}
  command: {g23.q(f"cd /workspace/FastWAM-memory2 && bash scripts/robomme/robomme_gen_events_a40.sh {task}")}
  pass_if: "m['rc'] == 0"
""")
    return "\n".join(out) + "\n"


def r54():
    """12-14 06:3x (Opus): card 54's slot jobs could not fetch dense_robomme_v1 (the cache relay no longer holds it, and
    the new H200's own copy went at the end of R2). The A40's copy (fetched from the relay 12-07 for the evaluations,
    the one R2 trained on) is checked against its own manifest and put back, unchanged."""
    P = "outputs/memory_v2/press/dense_robomme_v1"
    H = "$( [ -x /opt/hf-tools/bin/python ] && echo /opt/hf-tools/bin/python || echo /opt/mwam/bin/python )"
    cmd = (f"cd /workspace/FastWAM-memory2 && H={H} && if $H scripts/fullft/cache_relay.py ls 2>/dev/null | grep -qx "
           f"dense_robomme_v1; then echo dense_robomme_v1 already on the relay; else "
           f"$H scripts/fullft/cache_relay.py verify {P} && ( (while sleep 600; do echo uploading; done) & hb=$!; "
           f"$H scripts/fullft/cache_relay.py put {P}; rc=$?; kill $hb; exit $rc ); fi")
    return "\n".join(["# " + "-" * 115,
        "# 12-14 06:3x (Opus; plan v25 card 54's data): dense_robomme_v1 back on the cache relay from the A40's verified copy.",
        "",
        f"""- id: A40-v25-robomme-v1-reput
  lane: a40cpu
  kind: shell
  after: []
  need_mib: 0
  timeout_h: 12
  hypothesis: {g23.q("plan v25 card 54 data: dense_robomme_v1 (R2's root, the A40's verified copy) back on the cache relay so the new H200 can fetch it")}
  command: {g23.q(cmd)}
  pass_if: "m['rc'] == 0"
"""]) + "\n"


def robomme_eval(tid, after, why, run, tag, task, salt="", cond=None, timeout=8, label_cond="", env=""):
    lab = f"{run}_{tag}_{task}" + (f"_{label_cond}" if label_cond else "") + (f"_{salt}" if salt else "")
    cmd = (f"GPU=$CUDA_VISIBLE_DEVICES RUN={run} TAG={tag} TASK={task} LABEL={lab}"
           + (f" NOISE_SALT={salt}" if salt else "") + (f" {env}" if env else "")
           + " bash scripts/robomme/robomme_eval_5090.sh")
    if cond:
        cmd = f"if {cond}; then {cmd}; else echo not due; fi"
    req = [x for x in after if x.startswith("A40-fetch-")] + ["A40-R2-presence", "A40-robomme-eval-prep"]
    return f"""- id: {tid}
  lane: a40
  kind: shell
  after: [{", ".join(after + ["A40-R2-presence", "A40-robomme-eval-prep"])}]
  requires_pass: [{", ".join(req)}]
  need_mib: 30000
  timeout_h: {timeout}
  hypothesis: {g23.q(why)}
  command: {g23.q("cd /workspace/FastWAM-memory2 && " + cmd)}
  pass_if: "m['rc'] == 0"
"""


def c54(P="A40-v25", V="A40-V25-C54", with_fetch=True, extra=""):
    """Card 54 (plan v25 5.3): robomme_g400_arprop e5 MAIN against R2's body record e20 on the A40 (one resident client:
    every evaluation in one chain), the verdict, the pre-set r3 extension when due, e3 described.
    12-16 21:4x (C2): P / V = id prefixes, with_fetch=False reuses the fetched exports -> "c54b" re-runs the chain with
    new ids: labels that already have a valid SUMMARY.json are skipped at once by robomme_eval_5090.sh; the three lost
    to the presence check (e5 BinFill default / r2, e3 PickXtimes) run; reading unchanged (robomme_c54_verdict.py)."""
    run, card = "robomme_g400_arprop", "plan v25 card 54 robomme_g400_arprop (new H200; registered 12-13 above its line)"
    VPY = f"{PY} scripts/robomme/robomme_c54_verdict.py"
    out = ["# " + "-" * 115,
           "# 12-13 (Opus; plan v25 card 54, user approved 12-12 14:38): robomme_g400_arprop on the A40 through the resident",
           "# RoboMME client (official test set, 50 episodes per task, execute 8, 1300 steps; one client = one chain). Verdict",
           "# robomme_c54_verdict.py against R2's body record e20 (synthetic-tested before any episode); pre-set r3 when due.", ""]
    if with_fetch:
        out.append(fetch(run, "e5", card))
    chain, prev = [], [f"A40-fetch-{run}-e5"]
    for task in ("PickXtimes", "BinFill"):
        for salt in ("", "r2"):
            tid = f"{P}-{run}-e5-{task}" + (f"-{salt}" if salt else "")
            out.append(robomme_eval(tid, prev, f"{card} MAIN: e5 on {task}, noise {salt or 'default'}", run, "e5", task, salt))
            chain.append(tid)
            prev = [f"A40-fetch-{run}-e5", tid]
    out.append(shell(f"{V}-verdict", chain, "plan v25 card 54 verdict: robomme_c54_verdict.py (D >= +0.15 and CI lower > 0 "
                     "-> COVERAGE HELPS; CI upper < +0.15 -> NO HELP; else UNCERTAIN; paper: PickXtimes HELPS and >= 0.45)",
                     f"cd /workspace/FastWAM-memory2 && {VPY}"))
    prev = [f"A40-fetch-{run}-e5", f"{V}-verdict"]
    ext = []
    for task in ("PickXtimes", "BinFill"):
        tid = f"{P}r3-{run}-e5-{task}"
        out.append(robomme_eval(tid, prev, f"card 54 pre-set extension: e5 on {task} with r3 (only when due)", run, "e5",
                                task, "r3", cond=f"{VPY} --due r3 {task}"))
        ext.append(tid)
        prev = [f"A40-fetch-{run}-e5", tid]
    tid = f"{P}r3-robomme_r2_arprop-e20-BinFill"
    out.append(robomme_eval(tid, prev, "card 54 pre-set extension: R2's body record e20 on BinFill with r3 (only when due "
                            "and not there)", "robomme_r2_arprop", "e20", "BinFill", "r3",
                            cond=f"{VPY} --due ref-r3 BinFill"))
    ext.append(tid)
    out.append(shell(f"{V}-ext-verdict", ext, "card 54 verdict after the pre-set extension (150 pairs where due)",
                     f"cd /workspace/FastWAM-memory2 && {VPY}"))
    if with_fetch:
        out.append(fetch(run, "e3", card))
    prev = [f"A40-fetch-{run}-e3", tid]
    for task in ("PickXtimes", "BinFill"):
        d = f"{P}-{run}-e3-{task}"
        out.append(robomme_eval(d, prev, f"{card} described: e3 on {task}, default noise", run, "e3", task))
        prev = [f"A40-fetch-{run}-e3", d]
    out.append(shell(f"{V}-report", [prev[1], f"{V}-ext-verdict"], "card 54 report with e3 described",
                     f"cd /workspace/FastWAM-memory2 && {VPY}"))
    if extra:
        out.append(extra)
    return "\n".join(out) + "\n"


def e2(P="A40-E2", first_after=()):
    """Paper prep E2 (12-15; registered in scripts/robomme/robomme_e2_verdict.py before any episode): null events on
    card 43's three arms (one chain: one resident client; robomme_eval_5090.sh also takes a lock against card 54's).
    12-16 (E2 fix step 2): P = the id prefix; "A40-E2b" regenerates the whole chain with new ids, the same labels (the
    first chain's 0-episode folders were moved to *_void0; the resident client had lost its renderer)."""
    VPY = f"{PY} scripts/robomme/robomme_e2_verdict.py"
    ev = {"pause": '{"kind": "pause", "at": [48, 160], "steps": 100, "visible": %s}',
          "fidget": '{"kind": "fidget", "at": [48, 160], "steps": 100, "amp": 0.3, "visible": %s}'}
    why0 = "paper prep E2 (user approved the plan 12-15 15:01), registered in robomme_e2_verdict.py"
    out = ["# " + "-" * 115,
           "# 12-15 (Opus; paper prep E2): null events (Zhang & An 2611.14488's protocol) on card 43's three RoboMME arms;",
           "# reading registered in scripts/robomme/robomme_e2_verdict.py before any of these episodes. One chain (one",
           "# resident client); MAIN = PickXtimes x {pause, fidget} x {visible, hidden} x {default, r2}; then the verdict, the",
           "# pre-set r3 extension where due, BinFill described (default noise).", ""]
    prev, chain = list(first_after), []   # 12-16 21:4x: E2c starts after E2b's report

    def add(arm, task, kind, vis, salt="", cond=None, why=""):
        nonlocal prev
        lc = f"{kind}{vis}" if kind else ""
        env = "LOW_PRIORITY=1" + ((" NULL_EVENT='" + ev[kind] % ("true" if vis == "V" else "false") + "'") if kind else "")
        tid = f"{P}-{arm}-{task}-{lc or 'none'}" + (f"-{salt}" if salt else "")
        out.append(robomme_eval(tid, prev, why or f"{why0}: {arm} {task} {lc or 'no event'} noise {salt or 'default'}",
                                f"robomme_r2_{arm}", "e20", task, salt, cond=cond, label_cond=lc, env=env))
        prev = [tid]
        chain.append(tid)
        return tid

    for kind in ("pause", "fidget"):
        for arm in ("clock", "arprop", "ar"):
            for vis in ("V", "H"):
                for salt in ("", "r2"):
                    add(arm, "PickXtimes", kind, vis, salt)
    out.append(shell(f"{P}-verdict", prev, f"{why0}: verdict at 100 pairs", f"cd /workspace/FastWAM-memory2 && {VPY}"))
    prev = [f"{P}-verdict"]
    for kind in ("pause", "fidget"):
        for arm in ("clock", "arprop", "ar"):
            add(arm, "PickXtimes", kind, "V", "r3", cond=f"{VPY} --due {arm} {kind}",
                why=f"{why0}: pre-set extension r3, {arm} {kind} visible (only when due)")
    # 12-15 18:3x fix: one task (the first version added it once per kind -> duplicate ids -> the A40 dispatcher could
    # not read the task file from 15:5x to 18:4x)
    add("clock", "PickXtimes", "", "", "r3",
        cond=f"( {VPY} --due clock pause || {VPY} --due clock fidget ) && "
             "[ ! -s outputs/robomme/closed_loop/robomme_r2_clock_e20_PickXtimes_r3/SUMMARY.json ]",
        why=f"{why0}: pre-set extension, clock no event r3 (only when either clock cell is due and it is missing)")
    out.append(shell(f"{P}-ext-verdict", prev, f"{why0}: verdict after the extension",
                     f"cd /workspace/FastWAM-memory2 && {VPY}"))
    prev = [f"{P}-ext-verdict"]
    for kind, vises in (("pause", ("V", "H")), ("fidget", ("V",))):
        for arm in ("clock", "arprop", "ar"):
            for vis in vises:
                add(arm, "BinFill", kind, vis, why=f"{why0}: BinFill described, {arm} {kind}{vis}")
    out.append(shell(f"{P}-report", prev, f"{why0}: report with BinFill described",
                     f"cd /workspace/FastWAM-memory2 && {VPY}"))
    return "\n".join(out) + "\n"



def h02():
    """Paper skeleton v1.3 (12-15 18:36): H-02 RoboMME successes by K (robomme_k_strata.py, reading in its docstring)
    and H-13 (1) the RMBench evaluation task order on this machine (rmbench_task_list.py). Both CPU, read-only."""
    why = "paper skeleton v1.3 (user 12-15 18:36)"
    out = ["# " + "-" * 115,
           "# 12-15 (Opus; paper skeleton v1.3, user 18:36): H-02 RoboMME by the count K (reading registered in",
           "# scripts/robomme/robomme_k_strata.py) and H-13 (1) the RMBench task order (scripts/fullft/rmbench_task_list.py).", ""]
    out.append(shell("A40-H02-k-strata", [], f"{why} H-02: RoboMME successes by K, card 43's three arms (no null events)",
                     f"{PY} scripts/robomme/robomme_k_strata.py"))
    out.append(shell("A40-H13-rmbench-list", [], f"{why} H-13 (1): RMBench evaluation task order (RTP's R01-R09)",
                     f"{PY} scripts/fullft/rmbench_task_list.py"))
    return "\n".join(out) + "\n"


def h17():
    """Paper skeleton v1.3 H-17 (12-15; registered in scripts/fullft/h17_verdict.py before any episode): press_g400_s18
    e10 with ReplanDriver mode 'hold' (src/fastwam/memory_v2/online.py), A40, closed_loop/h17; + H-03 (a) the default
    on the seed-0 bank; + the described x16 r2 run."""
    run, ep, t = "press_g400_s18", "e10", "press_button"
    ck = f"{EXP}/{run}_{ep}/export_{ep}.pt"
    lab = f"{run}_{ep}_hold"
    why = "paper skeleton H-17 (user 12-15 18:36; registered in h17_verdict.py)"
    VPY = f"{PY} scripts/fullft/h17_verdict.py"
    base = [f"A40-fetch-{run}-{ep}", "A40-prep2-press_button"]
    hold = ["--execute", "8", "--replan", "hold"]
    s0 = lambda x: x.replace("scenes_seed42_n100_press_button", "scenes_seed0_n100_press_button")   # noqa: E731
    out = ["# " + "-" * 115,
           "# 12-15 (Opus; paper skeleton v1.3 H-17, user 18:36): no new decision during a press (zero training). Reading",
           "# registered in scripts/fullft/h17_verdict.py; driver mode 'hold' (tests test_replan_hold.py). Dev batch 1-50",
           "# first; held-out 51-100 / the seed-0 bank only after gate dev; the no-harm check only after gate rule.", ""]
    out.append(loop("A40-H17-smoke", base, f"{why}: smoke, scene 1 under 'hold' (closed_loop/h17smoke)", ck,
                    lab + "_smoke", t, hold + ["--limit", "1"], "closed_loop/h17smoke", timeout=4, smoke=True))
    out.append(loop("A40-H17-off-1-10", ["A40-H17-smoke"], f"{why}: described check, the driver in 'off' mode on "
                    "scenes 1-10 reproduces the default rows", ck, f"{run}_{ep}_off", t,
                    ["--execute", "8", "--replan", "off", "--limit", "10"], "closed_loop/h17"))
    dev = [f"A40-H17-dev-s{k}" for k in range(5)]
    for k in range(5):
        out.append(loop(dev[k], ["A40-H17-smoke"], f"{why}: development batch scenes 1-50 under 'hold'; shard {k} of 5",
                        ck, lab, t, hold + ["--limit", "50", "--shard", f"{k}/5"], "closed_loop/h17"))
    out.append(shell("A40-H17-verdict-dev", dev, f"{why}: development verdict (net >= 8 passes)",
                     f"{VPY}"))
    out.append(shell("A40-H17-gate-dev", ["A40-H17-verdict-dev"], f"{why}: gate, exit 0 only if the development batch passed",
                     f"{VPY} gate dev"))
    held = [f"A40-H17-held-s{k}" for k in range(5)]
    for k in range(5):
        out.append(loop(held[k], ["A40-H17-gate-dev"], f"{why}: held-out scenes 51-100 under 'hold'; shard {k} of 5",
                        ck, lab, t, hold + ["--from-scene", "51", "--limit", "50", "--shard", f"{k}/5"], "closed_loop/h17"))
    for k in range(10):
        out.append(s0(loop(f"A40-H17-seed0-s{k}", ["A40-H17-gate-dev"], f"{why}: the seed-0 bank under 'hold' "
                           f"(described); shard {k} of 10", ck, lab + "_s0", t, hold + ["--limit", "100", "--shard", f"{k}/10"],
                           "closed_loop/h17")))
        out.append(s0(loop(f"A40-H03a-{run}-{ep}-seed0-s{k}", base, "paper skeleton H-03 (a): the main row's press "
                           f"training on the seed-0 bank, default execution (described); shard {k} of 10", ck, f"{run}_{ep}_s0",
                           t, ["--execute", "8", "--limit", "100", "--shard", f"{k}/10"], "closed_loop/d24")))
    out.append(shell("A40-H17-verdict-held", held, f"{why}: verdict with 1-100 (net >= 10 -> execution rule)", f"{VPY}"))
    out.append(shell("A40-H17-gate-rule", ["A40-H17-verdict-held"], f"{why}: gate, exit 0 only if 1-100 net >= 10",
                     f"{VPY} gate rule"))
    harm = []
    for task, short in (("put_back_block", "put"), ("swap_blocks", "swap")):
        for k in range(2):
            tid = f"A40-H17-harm-{short}-s{k}"
            harm.append(tid)
            out.append(loop(tid, ["A40-H17-gate-rule", "A40-fetch-joint4-e30"], f"{why}: no-harm check, joint4 e30 under "
                            f"'hold' on {task} 1-50; shard {k} of 2", f"{EXP}/joint4_e30/export_e30.pt", "joint4_e30_hold",
                            task, hold + ["--limit", "50", "--shard", f"{k}/2"], "closed_loop/h17"))
    out.append(shell("A40-H17-verdict-final", harm, f"{why}: final verdict with the no-harm check", f"{VPY}"))
    for k in range(5):
        out.append(loop(f"A40-H17-x16r2-s{k}", ["A40-fetch-press_g400-e10", "A40-prep2-press_button"],
                        f"{why}: described, press_g400 e10 executing 16, noise r2, scenes 1-50; shard {k} of 5",
                        f"{EXP}/press_g400_e10/export_e10.pt", "press_g400_e10_x16_r2", t,
                        ["--execute", "16", "--limit", "50", "--shard", f"{k}/5"], "closed_loop/h17",
                        env={"MWAM_NOISE_SALT": "r2"}))
    out.append(shell("A40-H17-report", [f"A40-H17-x16r2-s{k}" for k in range(5)] + ["A40-H17-off-1-10"],
                     f"{why}: report with the described runs", f"{VPY}"))
    return "\n".join(out) + "\n"


def h11():
    """Paper skeleton H-11 (12-15): frames per dense cache (CPU) for the card-hour table."""
    return shell("A40-H11-cache-frames", [], "paper skeleton H-11: episodes / frames per dense cache, task and split",
                 f"{PY} scripts/fullft/cache_frames.py") + "\n"


def o18():
    """12-15 (user 20:28 / 20:37): obs_s1600_s18 (old H200 GPU0) e10 on the A40, observe_and_pickup 1-100, described."""
    run, ep, t = "obs_s1600_s18", "e10", "observe_and_pickup"
    why = "find-same second training (old H200, seed 18; described, mean and best for the user)"
    ck = f"{EXP}/{run}_{ep}/export_{ep}.pt"
    out = ["# " + "-" * 115, "# 12-15 20:4x (Opus): obs_s1600_s18 e10 described on the A40 (closed_loop/v25).", ""]
    out.append(fetch(run, ep, why))
    sh = [f"A40-o18-{run}-{ep}-s{k}" for k in range(10)]
    for k in range(10):
        out.append(loop(sh[k], [f"A40-fetch-{run}-{ep}", "A40-prep2-observe_and_pickup"], f"{why}; shard {k} of 10", ck,
                        f"{run}_{ep}", t, ["--execute", "8", "--limit", "100", "--shard", f"{k}/10"], "closed_loop/v25"))
    out.append(shell("A40-o18-describe", sh, f"{why}: paired with obs_s1600 e10 (89)",
                     f"{PY} scripts/fullft/describe_pair.py obs_s1600_s18_e10 {t} v25:{run}_{ep} v21:obs_s1600_e10"))
    return "\n".join(out) + "\n"


def e2diag():
    """12-15 22:3x: E2 runs wrote 0 episodes; collect logs + relay listing (CPU, read-only)."""
    return shell("A40-E2-diag", [], "check-in 12-15 22:3x: E2 evaluations returned 0 episodes; policy.log tails + relay listing",
                 "bash scripts/robomme/e2_diag.sh") + "\n"


def e2fix():
    """12-16 07:2x: E2's evaluations returned 0 episodes. Void them (rename), then two one-/two-episode smokes with the
    client now reporting any failure as a row; collect."""
    why = "E2 fix (12-16): the resident client closed before any episode"
    out = ["# " + "-" * 115, "# 12-16 07:2x (Opus): E2 fix -- void the 0-episode folders, two smokes, collect.", ""]
    out.append(shell("A40-E2fix-void", [], f"{why}: rename 0-episode closed_loop folders to *_void0", "bash scripts/robomme/e2_void.sh"))
    base = ("cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES RUN=robomme_r2_arprop TAG=e20 TASK=PickXtimes ")
    for tid, extra in (("A40-E2fix-smoke-none", "LABEL=robomme_e2fix_arprop_none_ep0 EPISODES=0"),
                       ("A40-E2fix-smoke-pause", "LABEL=robomme_e2fix_arprop_pauseV_ep01 EPISODES='0 1' "
                        "NULL_EVENT='{\\\"kind\\\": \\\"pause\\\", \\\"at\\\": [48, 160], \\\"steps\\\": 100, \\\"visible\\\": true}'")):
        out.append("\n".join([f"- id: {tid}", "  lane: a40", "  kind: shell",
                              "  after: [A40-E2fix-void, A40-R2-presence, A40-robomme-eval-prep]",
                              "  requires_pass: [A40-E2fix-void, A40-R2-presence, A40-robomme-eval-prep]",
                              "  need_mib: 30000", "  timeout_h: 2",
                              f"  hypothesis: \"{why}: smoke\"",
                              f"  command: \"{base}{extra} bash scripts/robomme/robomme_eval_5090.sh\"",
                              "  pass_if: \"m['rc'] == 0\"", ""]))
    out.append(shell("A40-E2fix-collect", ["A40-E2fix-smoke-none", "A40-E2fix-smoke-pause"], f"{why}: collect",
                     "bash scripts/robomme/e2_diag2.sh"))
    return "\n".join(out) + "\n"


def h12():
    """Paper skeleton H-12 (12-16): joint9g_s17 e5 on the A40: nine tasks, official 1-100 (T block at 50 denoising steps
    as the joint9 cell), record-off on press / T (50 scenes, described), pairs for press / find-same (describe_pair)."""
    run, ep = "joint9g_s17", "e5"
    ck = f"{EXP}/{run}_{ep}/export_{ep}.pt"
    why = "paper skeleton H-12 (registered in gaas_queue.txt above joint9g_s17)"
    out = ["# " + "-" * 115, "# 12-16 (Opus; paper skeleton H-12): joint9g_s17 e5 on the A40 (closed_loop/h12).", ""]
    out.append(fetch(run, ep, why))
    tasks = ["put_back_block", "swap_blocks", "rearrange_blocks", "press_button", "blocks_ranking_try", "cover_blocks",
             "battery_try", "swap_T", "observe_and_pickup"]
    allids = []
    for t in tasks:
        pre = [f"A40-fetch-{run}-{ep}"] + ([f"A40-prep2-{t}"] if t not in ("put_back_block", "swap_blocks") else [])
        steps = ["--steps", "50"] if t == "swap_T" else []
        for k in range(5):
            tid = f"A40-H12-{t}-s{k}"
            allids.append(tid)
            out.append(loop(tid, pre, f"{why}: {t} 1-100; shard {k} of 5", ck, f"{run}_{ep}", t,
                            ["--execute", "8"] + steps + ["--limit", "100", "--shard", f"{k}/5"], "closed_loop/h12"))
    for t in ("press_button", "swap_T"):
        pre = [f"A40-fetch-{run}-{ep}", f"A40-prep2-{t}"]
        steps = ["--steps", "50"] if t == "swap_T" else []
        out.append(loop(f"A40-H12-recordoff-{t}", pre, f"{why}: record off (MWAM_LEDGER=off), {t} 1-50, described", ck,
                        f"{run}_{ep}_ledgeroff", t, ["--execute", "8"] + steps + ["--limit", "50"], "closed_loop/h12",
                        env={"MWAM_LEDGER": "off"}))
    out.append(shell("A40-H12-describe", allids, f"{why}: press / find-same against their dagger runs",
                     f"{PY} scripts/fullft/describe_pair.py h12_press press_button h12:{run}_{ep} v24:press_g400_s18_e10 && "
                     f"{PY} scripts/fullft/describe_pair.py h12_find observe_and_pickup h12:{run}_{ep} v21:obs_s1600_e10"))
    return "\n".join(out) + "\n"


def h39b():
    """H-39 step two (registered scripts/fullft/H39_STEP2_REGISTERED.txt, ed8957c; user 12-17 02:09 '可以补平'): the official
    Mem-0 seeds our seed-0 bank lacks (3 + 8 + 6) for the six cells of rows 3 / 1 / 2, same checkpoints and settings as
    their original seed-0 runs, A40, closed_loop/h39b, label <original label>off; report h39_step2.py report."""
    why = "H-39 step two (registered ed8957c)"
    cells = [("swap_blocks", "joint9_e30", "e30", "joint9_e30_s0", []),
             ("swap_T", "swapT_g400_e10", "e10", "swapT_g400_e10_s0", []),
             ("swap_T", "joint9_e30", "e30", "joint9_e30_s50_s0", ["--steps", "50"]),
             ("observe_and_pickup", "obs_s1600_e10", "e10", "obs_s1600_e10_s0", []),
             ("observe_and_pickup", "obs_arprop_e30", "e30", "obs_arprop_e30_s0", []),
             ("observe_and_pickup", "joint9_e30", "e30", "joint9_e30_s0", [])]
    out = ["# " + "-" * 115,
           "# 12-17 (Opus; H-39 step two, registered ed8957c): the official Mem-0 scene list for swap_blocks / swap_T /",
           "# observe_and_pickup; only the missing official seeds are run, the shared ones reuse closed_loop/d24 and d19.", ""]
    out.append(shell("A40-H39b-bank", [], f"{why}: bank of the official seeds our seed-0 bank lacks (h39_step2.py bank)",
                     "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/h39_step2.py bank"))
    runs = []
    for task, model, ep, label, extra in cells:
        tid = f"A40-H39b-{label}-{task}"
        runs.append(tid)
        txt = loop(tid, ["A40-H39b-bank"], f"{why}: {model} on {task}, official seeds missing from our seed-0 bank, "
                   f"execute 8{' and 50 denoising steps' if extra else ''} (as its original seed-0 run {label})",
                   f"{EXP}/{model}/export_{ep}.pt", label + "off", task, ["--execute", "8"] + extra + ["--limit", "100"],
                   "closed_loop/h39b", timeout=6)
        out.append(txt.replace(f"closed_loop/scenes_seed42_n100_{task}", f"closed_loop/scenes_seed0_offextra_{task}"))
    out.append(shell("A40-H39b-report", runs, f"{why}: report (rows 3 / 1 / 2 on the official list; FableQueue rule)",
                     "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/h39_step2.py report"))
    return "\n".join(out) + "\n"


def w05():
    """W-05 (registered scripts/fullft/W05_SELECTION_RULE_REGISTERED.txt, 9f967c9; user 12-17 02:42): seed-0 evaluations
    of the new candidates (closed_loop/w05s0, labels <run>_<ep>_s0), blind to the choice, which is made on seed 42 only
    (w05_report.py). The official seed-0 bank for swap_blocks / swap_T / observe_and_pickup first (h39_step2.py
    officialbank); card 53's e3 only if it beats e5 on seed 42 (rule 6)."""
    why = "W-05 (registered 9f967c9): seed-0 evaluation, never used to choose"
    official = {"swap_blocks", "swap_T", "observe_and_pickup"}
    bank = lambda t: (f"closed_loop/scenes_seed0_official_{t}" if t in official else f"closed_loop/scenes_seed0_n100_{t}")  # noqa: E731
    out = ["# " + "-" * 115,
           "# 12-17 (Opus; W-05, registered 9f967c9): new candidates on the seed-0 bank (official list where one exists).", ""]
    out.append(shell("A40-W05-officialbank", ["A40-H39b-bank"], f"{why}: official seed-0 banks (h39_step2.py officialbank)",
                     "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/h39_step2.py officialbank"))

    def runs(prefix, after, run, ep, task, extra, n):
        ck = f"{EXP}/{run}_{ep}/export_{ep}.pt"
        tids = []
        for k in range(n):
            tid = f"{prefix}-s{k}"
            tids.append(tid)
            txt = loop(tid, after, f"{why}: {run}_{ep} on {task}, seed-0 bank 1-100; shard {k} of {n}", ck, f"{run}_{ep}_s0",
                       task, ["--execute", "8"] + extra + ["--limit", "100", "--shard", f"{k}/{n}"], "closed_loop/w05s0")
            out.append(txt.replace(f"closed_loop/scenes_seed42_n100_{task}", bank(task)))
        return tids

    allids = []
    allids += runs("A40-W05-press_g1600-e5", ["A40-fetch-press_g1600-e5", "A40-prep2-press_button"], "press_g1600", "e5",
                   "press_button", [], 10)
    allids += runs("A40-W05-obs_s1600_s18-e10", ["A40-fetch-obs_s1600_s18-e10", "A40-prep2-observe_and_pickup",
                   "A40-W05-officialbank"], "obs_s1600_s18", "e10", "observe_and_pickup", [], 10)
    for t in ["put_back_block", "swap_blocks", "rearrange_blocks", "press_button", "blocks_ranking_try", "cover_blocks",
              "battery_try", "swap_T", "observe_and_pickup"]:
        pre = ["A40-fetch-joint9g_s17-e5", "A40-W05-officialbank"] + ([f"A40-prep2-{t}"] if t not in ("put_back_block", "swap_blocks") else [])
        allids += runs(f"A40-W05-joint9g_s17-e5-{t}", pre, "joint9g_s17", "e5", t, ["--steps", "50"] if t == "swap_T" else [], 5)
    out.append(shell("A40-W05-report", allids, f"{why}: report (w05_report.py report)",
                     "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/w05_report.py report"))
    e3_42 = [f"A40-v25-press_g1600-e3-press-s{k}" for k in range(10)] + [f"A40-v25-press_g1600-e5-press-s{k}" for k in range(10)]
    out.append(shell("A40-W05-gate-press_g1600-e3", e3_42, f"{why}: rule 6, exit 0 only if press_g1600 e3 beats e5 on seed 42",
                     "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/w05_report.py gate-e3 press_g1600"))
    e3 = runs("A40-W05-press_g1600-e3", ["A40-W05-gate-press_g1600-e3", "A40-fetch-press_g1600-e3"], "press_g1600", "e3",
              "press_button", [], 10)
    out.append(shell("A40-W05-report-e3", e3, f"{why}: report with card 53 e3", "cd /workspace/FastWAM-memory2 && " + PY +
                     " scripts/fullft/w05_report.py report"))
    return "\n".join(out) + "\n"

BLOCKS = {"h02": h02, "h12": h12, "e2b": lambda: e2("A40-E2b"),
          "c54b": lambda: c54("A40-v25b", "A40-V25b-C54", with_fetch=False, extra=shell("A40-C2-k-strata-c54b", ["A40-V25b-C54-report"], "paper skeleton H-02 table re-run with card 54's run (robomme_g400_arprop e3 / e5, described beside the three R2 arms)", "cd /workspace/FastWAM-memory2 && " + PY + " scripts/robomme/robomme_k_strata.py")),
          "e2c": lambda: e2("A40-E2c", first_after=["A40-E2b-report"]),
          "hfloop5": lambda: shell("A40-HF-autoprune-loop5", [], "hourly until 01-22 23:59: hf_usage.py then hf_prune_auto.py --finals (user 12-03 08:25; re-armed with the user's 12-17 01:13 OK to make room for RoboMME's caches); log outputs/fullft/HF_PRUNE_AUTO.log", "PRUNE_FINALS=1 PRUNE_END='2027-01-22 23:59' bash /workspace/FastWAM-memory2/scripts/fullft/hf_prune_auto_loop.sh", timeout=900) + "\n",
          "h39b": h39b, "w05": w05, "e2bdiag": lambda: shell("A40-E2b-errors-diag", [], "12-17: why four E2b evaluations ended in ERROR within ~30 s (task log tails, label folders; read-only)", "bash scripts/robomme/e2b_errors_diag.sh") + "\n", "w04t": lambda: shell("A40-W04-prefetch-check", [], "12-17 W-04: unit tests of the batched prefill (test_prefetch.py) and the decision tests it touches, CPU", "set -o pipefail; cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python -m pytest -q -p no:cacheprovider src/fastwam/fullft/tests/test_prefetch.py src/fastwam/fullft/tests/test_fullft.py src/fastwam/fullft/tests/test_ledger.py src/fastwam/fullft/tests/test_deed.py src/fastwam/fullft/tests/test_entries_by_task.py src/fastwam/fullft/tests/test_robomme_loop.py 2>&1 | tail -n 40", timeout=1) + "\n", "ddptest": lambda: shell("A40-DDP-tests-check", [], "12-17: data-parallel training helpers (dist.py, train.py under torchrun): the full fullft unit tests on CPU, incl. test_dist.py's two gloo ranks (the new-H200 jobs run the same tests before training)", "set -o pipefail; cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python -m pytest -q -p no:cacheprovider src/fastwam/fullft/tests 2>&1 | tail -n 25", timeout=1) + "\n", "h39berr": lambda: shell("A40-H39b-errors-check", [], "12-17: why four official observe_and_pickup scenes ended in ERROR.json in H-39 step two (ERROR.json copies; read-only; scoring fixed by registered rule 4)", "cd /workspace/FastWAM-memory2 && /opt/mwam/bin/python scripts/fullft/h39b_errors_check.py", timeout=1) + "\n", "w11": lambda: shell("A40-W11-press-corner-check", [], "12-17 W-11: press_button successes through 7d1cdfc's check-button corner (last executed_actions row of every success; read-only)", "cd /workspace/FastWAM-memory2 && /opt/mwam/bin/python scripts/fullft/press_corner_audit.py", timeout=2) + "\n", "rmbv": lambda: shell("A40-RMB-version", [], "W-02 (4) / W-06: which RMBench code the A40 runs (sha256 of the task files against 06-xx / 7d1cdfc / 11-30 / HEAD), read-only", "cd /workspace/FastWAM-memory2 && /opt/mwam/bin/python scripts/fullft/rmbench_version_check.py") + "\n", "h39s": lambda: shell("A40-H39-seedcheck", [], "H-39 step one: our evaluation-seed-0 banks vs the official Mem-0 evaluation's scene seeds (registered 2588754)", "cd /workspace/FastWAM-memory2 && " + PY + " scripts/fullft/h39_seedcheck.py") + "\n",
          "c2k": lambda: shell("A40-C2-k-strata-now", [], "paper skeleton H-02 table re-run now (card 54 e5 PickXtimes in)", "cd /workspace/FastWAM-memory2 && " + PY + " scripts/robomme/robomme_k_strata.py") + "\n", "e2fix": e2fix, "e2diag": e2diag, "o18": o18, "h11": h11, "h17": h17, "g53": g53, "d25": d25, "e54": e54, "c54": c54, "n54": n54, "r54": r54, "e2": e2,
          "c53": lambda: press_card("press_g1600", 53, "new H200, 45 + 360 + 1260 scenes, 5 frame-epochs", ep="e5", ref_note="press_g400 e10 = 50", extra_ep="e3"),
          "c51": lambda: press_card("press_dense", 51, "new H200, recent frames (4, 8, 12, 16, 32)"),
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
        inner = sorted({x for x in new_ids if new_ids.count(x) > 1})       # 12-15: the e2 slip (duplicate inside a block)
        if inner:
            raise SystemExit(f"{name}: duplicate ids inside the block: {inner[:5]}")
        text = text.replace(ANCHOR_DIAG, blk + "\n" + ANCHOR_DIAG, 1)
        print(f"{name}: {len(new_ids)} tasks")
    YAML.write_text(text)
    sys.path.insert(0, str(YAML.parents[1]))                              # 12-15: load it as the A40 dispatcher does
    import queue5
    queue5.load_tasks(YAML)


if __name__ == "__main__":
    main()
