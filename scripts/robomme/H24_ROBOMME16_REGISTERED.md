# H-24 RoboMME 16-task models -- REGISTERED READINGS of the test-set numbers

Committed by Opus 12-19 (Beijing time), BEFORE any 16-task RoboMME model has run a single test-set episode (the
three-frame control X and the official-data model Y0 are training; no test-set task exists). Sources: Fable's RoboMME
decision v2 (MemWAM_RoboMME_Decision_v2_20261217.md) items 3, 8, 10, 11 and H-24 / H-25 / H-26 / H-33 / H-35 (the
user approved its plan 12-16 / 12-17); Fable's answer v34 (MemWAM_FableAnswer_v34_20261218.md, 12-19 revision)
sections 2.5, 2.6, 3.3, 5.3, 7.6; the user's 12-19 decisions 4 ("和成绩挂钩的读法改用第二版的可读比例"), 5, 6, 7.
Nothing below changes after this commit; a change is a deviation that the user approves, recorded with its reason.

## 1. What goes to the test set, and how

- The official test set: 50 episodes per task, at most 1,300 steps, one model for the 16 tasks, three inference seeds
  7 / 42 / 0 (RoboMME's evaluation script). Every row is evaluated on the same episodes and seeds, so rows are paired
  per (task, episode, seed).
- Everything else -- checkpoints, evaluation settings (steps, executed actions per decision), trends, probes -- is
  decided on the validation set only. The test set evaluates only these rows: X at 60,000 updates; Y0 at 60,000
  updates (FableAnswer 2.5: "X 和 Y₀ 在测试集上只比 6 万次那一对"; this is also Y0's ablation row -- it replaces H-25's
  "the last checkpoint before the switch", which may lie past 60,000); the dagger model (†) at the checkpoint chosen
  on the validation set (H-33: the best validation mean of its at most 4 rounds); Y0 continued on official data to
  twice the updates (H-35); the clock branch only after its validation gate (section 5); the four sensitivity items
  on the chosen † (section 4).
- Machine: all test-set numbers of these rows come from ONE machine -- the user's 8-GPU 5090 if its four acceptance
  checks pass (FableAnswer 2.6), else the A40. Every row records its machine. A comparison on the validation set also
  uses one machine. RMBench is unaffected (main table and verdicts on the A40 only).
- Paired difference D (rows A - B) = the mean over all paired outcomes (success 1 / failure 0) of A - B; its 95 %
  interval: paired bootstrap over the (task, episode) units, resampled within each task, the three seeds of a unit kept
  together, 10,000 resamples, percentile interval (seed 20261219).

## 2. Writing the main row (Decision v2 item 3, verbatim)

| † 主行的平均（三个种子） | 正文怎么写 |
|---|---|
| ≥ 71.3 | 带记忆的 WAM 里平均最高（†）。同时给不加生成场景的 Y₀ 和它在别人里的位置；注明 CodecMem、MemE-WAM 是自报、都只用官方训练集〔新 14〕 |
| 48.6–71.3 | X → Y₀ → Y；高于 RTP、LingBot-VA，低于 CodecMem、MemE-WAM。四组里领先的如实列，没有就不写 |
| < 48.6 | RoboMME 写成"刻画加边界"：审计图进正文，成绩表缩成一行或进附录 |

The 12-26 stop-loss (the user's decision 5): if † has not started training by 12-26, RoboMME is written as the last
row ("X vs Y0 + the audit figure"), the score table shrunk to one row.

## 3. The ladder (Decision v2 item 11; H-26, H-33, H-35 verbatim)

- X -> Y0 (H-26): "和 Y₀ 在同一更新次数（4.8 万或 6 万）上比，测试集同样三个种子。读法：Y₀ − X ≥ 15 分且区间不含 0".
  Here at 60,000 updates (section 1).
- Y0 -> † (H-33): "对 Y₀，800 个回合 × 3 个种子配对，差 ≥ 10 分且区间不含 0；对 71.3 只描述".
- New scenes or more training (H-35): "† 比它高 ≥ 10 分记'涨分来自新场景'".
- Per difficulty (FableAnswer 5.3, new): over VideoPlaceOrder, VideoPlaceButton and VideoRepick, (Y0 - X) on the
  difficulties without a swap (VideoPlaceOrder and VideoPlaceButton easy and medium; VideoRepick hard) minus
  (Y0 - X) on those with one (VideoPlaceOrder and VideoPlaceButton hard; VideoRepick easy and medium) >= 20 points
  and its 95 % interval (the bootstrap of section 1 within each of the two groups) excludes 0 -> "the gain is where
  nobody else moved the scene"; else described only.

## 4. Sensitivity (Decision v2 item 11; the anchor item rewritten by FableAnswer 3.3)

On the chosen †, the test set, seed 42 only, each item against the unmodified † on the same episodes:

| item | change at evaluation | expected to drop | expected not to move |
|---|---|---|---|
| no "shown" record | the demonstration's entries removed | VideoRepick, VideoPlaceButton, VideoPlaceOrder (指代组的三个视频任务); MoveCube, InsertPeg, PatternLock, RouteStick (模仿组四个) | BinFill, PickXtimes, SwingXtimes, StopCube (计数组); VideoUnmask, ButtonUnmask (揭盖两个); PickHighlight (高亮) |
| no "done" record | the executed entries removed | PickXtimes, SwingXtimes | VideoUnmask, ButtonUnmask, PickHighlight |
| anchor 16 -> 48 | the anchor row 48 | VideoUnmask, ButtonUnmask | PickHighlight; BinFill, PickXtimes, SwingXtimes, StopCube; MoveCube, InsertPeg, PatternLock, RouteStick |
| anchor 16 -> 0 | the anchor row 0 | PickHighlight | VideoUnmask, ButtonUnmask; BinFill, PickXtimes, SwingXtimes, StopCube; MoveCube, InsertPeg, PatternLock, RouteStick |
| no new kinds | turn and reverse entries not written | SwingXtimes, PatternLock, RouteStick | PickXtimes, VideoPlaceOrder |

Reading (verbatim): "每项在'预期掉分'的任务上平均掉 ≥ 15 分，在'预期不动'的任务上平均变化在 ±5 分以内，记'读的是这一
路'". If the audit's second version selects another anchor than row 16 (AUDIT16_V2_REGISTERED.md D), the two anchor
items move the anchor from that row to 48 and to 0 with the same expectations.

## 5. The clock branch (Decision v2 item 8, verbatim)

Validation first; to the test set only if StopCube rises >= 15 points on the validation set. Reading: "StopCube 涨
≥ 15 分，其余 15 个任务的平均变化在 ±2 分以内，记'时间只在该读的地方被读'". The three outcomes are written as item 8 says.

## 6. Score-linked reading of the audit (registration C of H21_H22, with the second version's shares)

- Each task's readable share = the audit's second version (AUDIT16_V2.json) under the chosen event rule: the B share
  of the ten B1 / B2 tasks; for the five image tasks the coverage of the anchor the models use (AUDIT16_V2_B3.json).
  StopCube has none and is left out (15 tasks).
- Gain per task = Y0 - X on the test set (three seeds, 50 episodes).
- Reading (verbatim from the first registration): "16 个任务上，'可读比例'和'Y₀ − X'的秩相关 ≥ 0.5；可读档任务的平均涨
  分，比读不出档高 ≥ 15 分。两条都过，写'审计能事先指出范式在哪起作用'；否则只描述。" (Spearman over the 15 tasks;
  bands >= 0.90 and < 0.50.)
- The "who moved the scene" paragraph of the experiments section (the user's decision 7: the record's place 100 / 100
  right where nobody moved the scene, 43 / 100 where a swap happened in the video) is description from the audit; it
  does not claim that the audit predicted the gains unless this reading passes.

## 7. Not readings

The two probes (H-29) and every validation number are described only. The first version of the audit (AUDIT16.json)
and its outcome stay as they are; both versions are reported side by side.
