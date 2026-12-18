# RoboMME "where is the memory" audit, SECOND VERSION -- REGISTERED READINGS

Committed by Opus 12-19 (Beijing time), in the same commit as the code that implements it
(scripts/robomme/robomme_audit16_v2.py, the v4.1 switches of src/fastwam/fullft/robomme_events_v4.py), BEFORE the
second version has read any RoboMME data, and before any 16-task model has been evaluated on the test set.
The first version (H21_H22_AUDIT_REGISTERED.md, commit 3c48cbc; results AUDIT16.json, 12-18) is not re-judged: its
numbers and its outcome (two "body-readable" tasks, so the D table's "<= 4" branch) stay as they are, and both versions
are reported side by side, with the first version's five faults named.

Sources: Fable's answer MemWAM_FableAnswer_v34_20261218.md (12-19 revision), sections 1.11 (the five readings), 2.3 (the
event-rule candidates and the choice), 3 (anchor), 4 (record size); the user's seven decisions of 12-19, of which this
file implements 1-4 (quoted from the user's message, 12-19 01:28):
1. 锚帧取第 16 步。修好的审计并行重跑作核对；重跑选出的不是第 16 步，就以重跑为准。
2. RoboMME 上记录上限统一 64 条，不删事件；万一溢出，按登记的顺序删，示范段的不动。RMBench 不动。
3. 事件规则三处都补：(a) 示范段和执行段之间把检测器清零；(b) 示范结束的位置记一条"示范结束"；(c) 弯路的累计转角规则
   改不改、取 60° 还是 40°，由审计第二版按事先登记的判据选，12-20 12:00 前选不出来就不改。
4. 审计做第二版，五处读法都修。登记早于重跑，也早于任何 16 任务模型的测试集评测，最晚 12-20。

Data: as the first version -- the official training HDF5 (record_dataset_<Task>.h5 of Yinpei/robomme_data_h5), all
episodes (100 per task); truth only from it. CPU, read-only. The subgoal text is used only for MoveCube's and
RouteStick's truth (for RouteStick also to say which rows belong to which subgoal, i.e. the unit of truth), never for a
reading.

## A. Event rule v4.1 (robomme_events_v4.RuleV4 switches; all off = the frozen v4)

- 3a phase_reset: at the first row of a new phase (demonstration -> execution) the height and horizontal detectors
  start afresh from that row: the jump between the two segments is no path and makes no event; their debounce restarts
  as at the episode's start. The gripper detector is not touched. (A gripper event within 2 rows of the switch is
  counted and reported, descriptive only.)
- 3b demo_end: one event "demo_end" (family "marker") at the last demonstration row, xyz = that row's end-effector
  position, confirmed at the first executed row (online: when the first own frame arrives).
- 3c the horizontal turn rule, three candidates, each with 3a and 3b:
  - adj60 (the status quo): two consecutive 2 cm xy steps' headings differ by >= 60 degrees (v4);
  - cum60 / cum40: the heading has turned by >= 60 / 40 degrees since the reference heading (the heading of the step
    at the last horizontal event; before any, the first step's heading); left / right by the sign of the turn from the
    reference, "reverse" if >= 150 degrees; same 2 cm steps and 1.5 cm debounce as v4.
  Unit tests (src/fastwam/fullft/tests/test_robomme_events_v4.py): the v4 tests unchanged; all switches off = v4; the
  phase switch makes no event; demo_end at the last demonstration row with that row's position; cumulative turns on a
  smooth arc and on a corner straddled by a step; stream = batch.

## B. Readings of the second version

Unchanged from the first version (only the events now come from v4.1): A1 (four counting tasks, executed segment, width
events against command events, pairs of the same kind <= 3 rows apart, agreement >= 99 %), A3 (events per episode), the
counting readings of PickXtimes / BinFill / SwingXtimes, VideoRepick, VideoPlaceOrder; the three bands (>= 90 %
body-readable, 50-90 % partly readable, < 50 % not readable) and the chance levels; B5 (StopCube not done).

The five fixed readings (FableAnswer 1.11):

1. B3 window. Score per row = the first version's pixel rule (robomme_audit16.pixel_score: red / green / blue, or white
   for PickHighlight). Baseline = the median score of rows 36-43 for the four box tasks (VideoUnmask, ButtonUnmask,
   VideoUnmaskSwap, ButtonUnmaskSwap; the box is back from row 32), and of rows 0-2 for PickHighlight (as the first
   version). Excess = score - baseline. The window = the FIRST run, from the episode's start, of >= 5 consecutive rows
   with excess >= 40 pixels (per 256 x 256 frame; scaled by area for another size) -- not the longest run. The six
   candidate anchors, the coverage, the selection rule and its 95 % line are those of the first version, unchanged.
   Event-based candidates use the adj60 events.
   Pre-check (run first, on episodes 0-4 of the five B3 tasks, the 25 episodes of the first version's strips): every
   box-task window must be rows 0-31 exactly, every PickHighlight window must start at row 10 and end at a row in
   90-110. Any other window: STOP, nothing more of the second version runs, the user is told. PickHighlight windows
   that end after row 110 (the white arm joining the highlight) are counted and reported in the full run.
2. PatternLock and RouteStick (the first version's "same number, point by point" comparison is dropped).
   - PatternLock: polyline = the first executed row's position (where the execution starts; the policy knows it), the
     demonstration's horizontal events' positions in order, the demo_end position; readable if every executed row is
     within 3 cm (xy) of the polyline.
   - RouteStick: the demonstration and the execution are cut into the rows of each "move to the nearest <left|right>
     target by circling around the stick <clockwise|counterclockwise>" subgoal; their subgoal sequences must match
     (else not readable, reported). The record's path = its events' positions at their frames plus the start (the first
     executed row's position) at the first demonstration row, linearly interpolated in time. For segment k:
     start = the record's path at its first row, end = at its last row (demo_end for the last). Direction = RoboMME's
     own checker (RouteStick.direction_fail) on the record: the mean of chord x (event - start) over the record's
     horizontal events inside the segment; > 0 = "clockwise" (the path bulges to the left of the chord); no event
     inside = unreadable. Side = RoboMME's _stick_side: "left" if the end's y exceeds the start's. Readable if every
     segment's direction and side match the subgoal. Contingency, fixed now: if the share is < 50 % while the share
     with the two direction words swapped is > 50 %, the swap is taken (a sign convention, reported as such).
   - For both: an episode with no horizontal event in either phase is listed separately and counted as not readable.
3. MoveCube: no grasp in the demonstration -> push; else the finger width on the row just before the demonstration's
   first release after that grasp (no release: the grasp's own width) < 3 cm -> hook, else pick. The two classes' width
   distributions are reported (min / median / max) next to the share.
4. VideoPlaceButton: a button press = a "bottom" event while the gripper is closed on nothing (the last gripper event
   before it is a close without a hold); the descent before a grasp is no press. The rest as the first version.
5. InsertPeg: position (first grasp of each phase, <= 3 cm) and direction reported separately; readable = both. The
   direction is read on paths of equal length: the executed path from its first grasp to the episode's end sets the
   length; the demonstration's path from its first grasp is cut to that length; each one's last 5 cm gives the axis and
   sign, as before.

## C. Choice of the event rule (FableAnswer 2.3; the user's decision 3c)

For each candidate: PatternLock's and RouteStick's shares (B.2); every one of the 1,600 episodes' records must be
<= 64 entries after at most deleting its "top" events (the first step of the registered deletion order); BinFill,
PickXtimes and SwingXtimes must each be no more than 5 points below adj60. Among the candidates meeting both, those with
PatternLock >= 90 % and RouteStick >= 90 %: the one with the fewest events over the 1,600 episodes. If none: the one
with the highest mean of the two shares, if that mean is >= 30 points above adj60's; otherwise adj60 (no change).
If this choice is not out by 12-20 12:00 (Beijing), the RoboMME models start with adj60 (v4 + 3a + 3b), RouteStick is
written as a boundary, and the cumulative rule stays a candidate for the second round. The bands, the body-readable
list and the readable shares used by the score-linked reading (H-24) are those under the chosen rule; all three
candidates' numbers are reported.

## D. Anchor (the user's decision 1)

The models use row 16 now. The second version's B3 (all episodes) is the check: if its selection is not row16, the
models use its selection (a configuration value; samples are re-assembled).

## E. Outputs

V/audit2 on the H100, copied to outputs/fullft (results snapshot): AUDIT16_V2_PRECHECK.json, AUDIT16_V2.json (body:
A1, A3 per candidate with the deletion steps, B per candidate and per difficulty, the choice), AUDIT16_V2_B3.json
(windows, coverage, anchor). Reported to the user as one table: 16 tasks, per difficulty, first and second version
side by side; B3 windows and the six anchors' coverage; the three candidates' PatternLock / RouteStick / counting
readings and event counts (max, p99).

## F. Back to Fable (FableAnswer 7, besides Decision v2's list)

- the pre-check stops, or the second version's B3 selects another rule than row16;
- any of BinFill, PickXtimes, InsertPeg, MoveCube below 0.90 in the second version;
- the official-data model (Y0) fails its release conditions on 12-22.
Not a reason to switch back: PatternLock / RouteStick readable or not, which candidate is chosen, 4 or 7 body-readable.
