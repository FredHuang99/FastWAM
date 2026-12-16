# H-21 / H-22 RoboMME zero-training audit -- REGISTERED READINGS

Source: Fable's "RoboMME 决定 v2" (MemWAM_RoboMME_Decision_v2_20261217.md) item 12, copied below; Opus's concrete
implementation rules follow it. Committed by Opus 12-17 ~01:3x BJ, BEFORE any of A1-A3 and B1-B5 has been run on any
RoboMME data (the 16 tasks' raw HDF5 are still downloading on the H100; nothing of them has been read). A4 (code
comparison, no data) is reported separately after this commit. Nothing below changes after this commit, except that
an A-check that fails may have its detector fixed and be re-run, as item 12 allows ("不过就停，先修"); each such fix
is committed with its reason before the re-run, and the B readings are not touched.

## Item 12 (verbatim)

**结论：**
- 3 cm 留作备用门槛。主门槛换成"读出的位置离真目标比离任何别的候选都近"。
- 95% 的通过线换成三档：≥ 90% 记"身体可读"，50–90% 记"部分可读"，< 50% 记"读不出"。同时报机会水平。
- 这张表能当论文里的分析图，而且应该当。

**登记版**（跑之前提交；只用官方训练集，每任务 100 回合，CPU）：

**A. 管线对齐（不过就停，先修）**

| 项 | 做什么 | 过线 |
|---|---|---|
| A1 | 指宽读法对指令读法：四个计数任务的执行段，事件逐个配对（种类相同、相差 ≤ 3 步） | 一致率 ≥ 99% |
| A2 | 评测器对 h5：九个视频任务各 10 个训练种子，复位给出的示范段事件序列和 h5 的比 | 种类、顺序一致，位置差 ≤ 1 cm；图像错一帧的偏移记下来 |
| A3 | 各任务"看到的 + 自己做的"事件数的分布 | 99 分位 ≤ 32 记"够"；否则按事先的顺序删，重数 |
| A4 | 镜像 582ab30 对现在 main 分支：环境、评测脚本、种子的差别 | 列清单；有差别就按 main 重建，用一个已评过的格子复核 |

**B. "记忆在哪"审计（每个任务、每个难度档各一行）**

| 路 | 任务 | 读法 |
|---|---|---|
| B1 自己做的记录 | 拿放 N 次 | 夹住物体的合爪次数 = N |
| | 甩动 | 水平折返数 ÷ 2 = N |
| | 往箱里放 | 箱子上方的松爪次数 = 各颜色要求数之和（颜色读不出，预期"部分可读"） |
| B2 看到的记录 | 按序放置 | 指令里的"第 k 个"对应示范段第 k 次松爪的位置；和执行段规划器实际放的位置比 |
| | 按钮前后放置 | 示范段按钮事件之前或之后的松爪位置，按指令取 |
| | 视频重拿 | 示范段抓起的位置，对执行段第一次抓的位置 |
| | MoveCube | 由示范段的事件种类序列判三种方式之一，对执行段的方式（看子目标文字） |
| | 插销 | 示范段抓取位置对执行段抓取位置；插入方向一致 |
| | 图案、路线 | 示范段的转向点序列对执行段的：个数相同、逐点对上、左右一致 |
| B3 一帧画面 | 揭盖两个、高亮；两个换位任务只看初始那一下 | 见下 |
| B4 不靠跟踪的上限 | 两个换位任务；视频重拿的易、中档；两个放置任务的难档 | "答案没被交换改掉"的回合占比 |
| B5 | StopCube | 不做，标"外部时间" |

B3 的做法：
1. 先从训练回合里量出线索看得见的时间窗（盖子抬离、高亮开着），并在画面上核：选中的帧里该颜色的像素数明显多于第 0 帧；每任务人工看 5 张。
2. 对每条候选锚帧规则，算"选中的那一帧落在窗里"的回合占比。候选依次是：首帧；回合第 16 / 32 / 48 步；第一个自己的事件后第 8 帧；最近事件后第 8 帧（对每个目标的抓取时刻分别算）。
3. 选法：三个任务上都 ≥ 95% 的规则里，取排在最前面的。没有的话，取"三个任务里最差的覆盖率"最高的那条，并把没覆盖的任务标出来。

**C. 读法**
- 每个任务取它最好的一路的可读比例，按三档分。100 个回合时，90% 附近的区间约 ±6 分，写在表注里。
- 事先写下的预期【推断】："身体可读"8–10 个；"一帧可读"3 个；"读不出"3 个。
- 和成绩挂钩的读法（阶梯三行的测试集成绩出来后）：16 个任务上，"可读比例"和"Y₀ − X"的秩相关 ≥ 0.5；可读档任务的平均涨分，比读不出档高 ≥ 15 分。两条都过，写"审计能事先指出范式在哪起作用"；否则只描述。

**D. 审计结果怎么走**

| "身体可读"的任务数 | 怎么走 |
|---|---|
| ≥ 8 | 照计划；insight 按第 4 条升格 |
| 5–7 | 照计划；insight 降为实验节里的分析发现 |
| ≤ 4 | 第一段照开（它不贵），但 † 主模型先不开，切回 Fable |

## Opus's implementation rules (frozen with this commit)

Data and phases. The official training HDF5 (record_dataset_<Task>.h5 of Yinpei/robomme_data_h5, image 582ab30), all
episodes (100 per task); rows ordered by timestep (i, dup k). "shown" = rows with info/is_video_demo True (the
conditioning demonstration), "done" = the rest. Signals per row: end-effector xyz = obs/eef_state[:3] (metres, world
frame); gripper width w = obs/gripper_state[0] + obs/gripper_state[1] (metres, 0 closed .. 0.08 open). The command
reading (A1 only) = the gripper action in force (fullft/robomme_events.py gripper_in_force over action/joint_action[7]).

Events (rule v4, src/fastwam/fullft/robomme_events_v4.py; one arm; thresholds are distances and angles only):
- gripper from the width: a reference level ref (the first row's w; then each new plateau). A change starts at the
  first row with |w - ref| >= 0.002 and becomes an event once |w - ref| >= 0.010 and w then stays within 0.0015 for 3
  consecutive rows (the new plateau, = ref from then on); the event's frame = the start row, its confirmed frame = the
  plateau's last row. Kind "close" when w went down, "open" when up. A close whose plateau width is >= 0.005 is a
  "hold" (something between the fingers), otherwise "empty".
- height turns: the v3c reversal (delta 0.012, min_path 0.015, no provisional write): kinds "bottom" / "top".
- horizontal turns: the xy path cut into steps of 0.02 m of path; heading = direction of each step. When two
  consecutive steps differ by >= 60 degrees: >= 150 -> "reverse", otherwise "turn_left" / "turn_right" (sign of the
  z cross product, world frame); the event's frame = the row where the second step starts.
- debounce: two events of the same family (gripper / height / horizontal) closer than 0.015 m of path: the later is
  dropped (gripper events are never dropped by the debounce: a gripper change needs no path).
- every event carries its phase ("shown" / "done"), frame, confirmed frame and xyz at its frame.
Releases = "open" events that follow a "close"-"hold" (the next open after a hold). Grasps = "close"-"hold" events.
Button presses = "bottom" events while the gripper is not holding (between an "empty" close or no close and the next
open, or with no hold in force).

Goal parsing: the episode's setup/task_goal[0]; number words one..ten -> 1..10, "once"/"twice" -> 1/2, ordinal words
first..tenth -> 1..10; colour counts from "N <colour> cube(s)" phrases (one/two/...). No other field of the HDF5 is used
for a reading; the subgoal texts are used ONLY for B2 MoveCube's truth (which manner the planner executed).

A1: per episode of BinFill, PickXtimes, SwingXtimes, StopCube, done phase only: width events (close / open, either
hold or empty) against command events (close / open of the command in force); greedy one-to-one pairing in time
order, same kind, |frame difference| <= 3. Agreement = 2 x pairs / (width events + command events), summed over all
episodes of the four tasks. Pass >= 99 %.
A2: (runs on the H100 with the renderer) the nine video tasks (VideoUnmask, VideoUnmaskSwap, VideoRepick,
VideoPlaceButton, VideoPlaceOrder, MoveCube, InsertPeg, PatternLock, RouteStick), training episodes 0-9 each:
BenchmarkEnvBuilder(task, dataset="train").make_env_for_episode(k).reset() -> the reset observation lists; v4 events
over the shown part (rows whose index < the length of the HDF5 episode's shown phase; the one-frame image shift is
measured as the lag maximising the front-image correlation, reported) against the HDF5 episode k's shown-phase events.
Pass: in >= 9 of 10 episodes per task the kinds are equal in order and every pair is within 0.01 m.
A3: per task, events per episode (shown + done) under v4: 99th percentile <= 32 -> "enough"; otherwise the deletion
order is: "top" events first, then horizontal turns of the done phase, then "bottom" events of the done phase; the
count is redone after each step until the 99th percentile is <= 32 (reported which step was needed).

B (reading per episode; share of episodes read correctly per task and per difficulty; three bands >= 90 / 50-90 /
< 50; the chance level is reported next to each):
- B1 PickXtimes: number of done-phase grasps = N (from the goal). Chance: the share of the most common N.
- B1 SwingXtimes: R = number of done-phase "reverse" events between the first grasp and the release after it;
  read N' = (R + 1) / 2 (rounded half up); correct when N' = N. Chance: most common N.
- B1 BinFill: number of done-phase releases = the sum of the colour counts in the goal. Chance: most common sum.
- B2 VideoPlaceOrder: k from the goal's ordinal; the shown-phase releases in time order are the candidates; the
  done phase's first release is the truth; correct when the candidate nearest (xy) to the truth is the k-th.
  Backup reading: the k-th candidate within 0.03 m of the truth. Chance: 1 / number of candidates.
- B2 VideoPlaceButton: the shown-phase button press splits the shown releases into before / after; the goal selects
  the last release before ("before" / "last placed before") or the first after ("after" / "first placed after");
  correct as for VideoPlaceOrder (nearest candidate = the selected one; backup 0.03 m). Chance: 1 / candidates.
- B2 VideoRepick: the shown phase's first grasp position against the done phase's first grasp; correct when within
  0.03 m (no other candidate positions are in the HDF5; the median and 95th percentile of the distance are
  reported). The count (done grasps = N from the goal) is reported as a B1-style row of its own.
- B2 MoveCube: from the shown phase: no hold at all -> "push"; a hold followed by a release inside the shown phase ->
  "pick"; a hold with no release before the shown phase ends -> "hook". Truth: the done phase's subgoal texts ("peg"
  -> hook, "push" -> push, otherwise pick). Chance: the most common manner's share.
- B2 InsertPeg: shown first grasp within 0.03 m of the done first grasp, AND the insertion direction agrees (the sign
  of the larger of the x / y displacements over the last 0.05 m of path before the release after that grasp, shown
  vs done). Both must hold.
- B2 PatternLock, RouteStick: the horizontal-turn sequences (turn_left / turn_right / reverse) of the shown and done
  phases: equal length, equal kinds in order, every pair within 0.03 m.
- B3 VideoUnmask, ButtonUnmask, PickHighlight (VideoUnmaskSwap, ButtonUnmaskSwap: the first window only): the cue
  window per episode from the front images: per row, the number of pixels of the cube colours (R, G, B channel
  > 150 and both others < 90) -- for PickHighlight, near-white pixels (all channels > 220) -- minus the median of rows
  0-2; the window = the rows where this excess is >= 40 pixels (the longest run). Five episodes per task are saved as
  image strips for a human look. Candidate anchor rules, in this order: the episode's first row; rows 16 / 32 / 48 of
  the episode (counted from the first row, the shown phase included); the first own (done-phase) event + 8 rows; the
  latest event + 8 rows, evaluated at each grasp of the done phase. Coverage = share of episodes whose selected row
  lies in the window. Selection exactly as item 12 B3 step 3.
- B4: B2's reading split by difficulty for VideoRepick (easy / medium vs hard) and for the two placing tasks (hard
  vs the rest); for the two swap tasks: the share of episodes whose B3 window holds a row where the cube is visible
  before any lid has moved (reported only).
- B5: not run.
