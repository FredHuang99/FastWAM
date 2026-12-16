# H-39 step one: result (12-17 01:2x BJ, Opus)

Registered decision table: `scripts/fullft/H39_RMBENCH_ALIGN_REGISTERED.txt` (commit 2588754, 00:53, before any check).

## What was checked and found

| Item | Ours | Official | Others |
|---|---|---|---|
| Scene rule | st_seed = 100000 x (1 + evaluation seed), first 100 expert-feasible seeds, demo_clean (official eval_policy.py's rule; scripts/memory_v2/official_scenes.py) | the same rule (RMBench script/eval_policy.py at 87d5cd4 l.164-269; scripts/eval_policy_xpolicylab.py l.308-309 now) | -- |
| Evaluation seed | main table: 42 (scenes from 4,300,000); seed-0 numbers exist for every cell of rows 3, 1, 2 (DIAG_V24_D24 d19/d24b rows; H-03 (a)) | **0**: the released Mem-0 checkpoint's per-task logs (qiuly/Mem-0-m1mix-RMBench, eval_results/<task>/eval_log.txt, all five tasks) list scene seeds starting at 100000 = 100000 x (1 + 0); the old Mem-0 deploy_policy.yml has `seed: 0`; today's multitask script defaults `--seed 0` | EM-WAM: 100000-100099 (= seed 0); MaP-WAM: "global seed 0"; M2-WAM: "official evaluation protocols", 100 episodes, no seed; MemE-WAM, WorldMemory, MemoryWAM, DiM-WAM, RTP: no evaluation seed stated (arXiv HTML read 12-17) |
| Instruction type | "seen" (scripts/memory_s1/sim_eval.py l.139: the scene plan freezes descriptions[0]["seen"]) | "unseen" (Mem-0 deploy_policy.yml; every _result.txt: "Instruction Type: unseen"); the current demo_clean.yml says eval_instruction: seen | none of the seven states it |
| What the policy actually reads | the frozen instruction string | -- | -- |
| RMBench's instruction files | description/task_instruction/<task>.json: **one** "seen" and **one** "unseen" string per task, **byte-identical** in all 13 tasks, no placeholders (unchanged since the first commit d3be26a) | | |
| Step limits | the environment's own step_lim (official _eval_step_limit.yml, unchanged since d3be26a) | same | -- |
| Code version (noted, not in the table) | RMBench 7d1cdfc (09-20) | the Mem-0 logs are from 2026-06-22/23 (before the 11-30 fixes); the 11-30 commits changed press_button's button check, observe_and_pickup's model choice per seed, blocks_ranking_try | most comparisons predate 11-30 |

## Applying the registered table

- Seed: **official = 0** (read from the official checkpoint's evaluation logs, which outrank defaults; defaults agree).
  -> row "种子：官方用 0": the rows compared with others (3 main, 1 no generated scenes, 2 nine tasks one model) use
  the seed-0 numbers; every cell already has one, so **no re-evaluation**; the seed-42 group goes to the appendix.
  Main table: 3 = 92.9 (100 / 100 / 96 / 99 / 99 / 99 / 100 / 92 / 51), 1 = 81.4, 2 = 78.0 (E-02; DIAG_V24_D24; H-03 (a)).
- Instruction type: the labels differ (ours "seen", official "unseen"), but RMBench's seen and unseen instruction are the
  same single string in every task, so the policy's input is identical either way. Opus reads this as
  "指令类型：我们和官方一样 -> 不动" and asks the user to confirm this reading (a literal re-evaluation with the "unseen"
  label would repeat the same inputs, about 220 A40 hours).
- Added check (zero compute, queued on the A40 CPU lane as A40-H39-seedcheck): our seed-0 bank's 100 seeds against the
  official logs' seeds, task by task (scripts/fullft/h39_official_mem0_seeds.json, h39_seedcheck.py -> H39_SEEDS.json).
- FableQueue: not a switch-back ("只是把种子 0 那一组换到主表" is on v2's no-switch list). Noted for the user: three
  cells change their relation to "others' best": battery 96 vs 91 (tie -> ahead), rearrange 99 vs 100 and ranking
  99 vs 100 (tie -> 1 behind); the average gap to MemE-WAM 87.0 becomes +5.9 (was +5.2).
