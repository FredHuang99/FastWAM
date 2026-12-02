"""RoboMME body events for one arm (12-02, Opus; plan v23 card 43 / RoboMME R2, the record arm). One reading, used both
offline (scripts/robomme/robomme_events_v3c.py -> the training events files) and online (robomme_policy.py), so the
model sees at test time exactly the entries it was trained on.

The signal (the RMBench reading carried over to the single Panda arm):
  gripper  = the gripper COMMAND in force at frame i: the gripper value of the last valid action executed BEFORE frame i
             (RoboMME's ee_pose action, last column, -1 close / +1 open, mapped (a + 1) / 2 to [0, 1]); 1.0 (open) at
             frame 0; rows the recorder left invalid (action_valid False) keep the command in force. This mirrors
             RMBench, where the events read the commanded gripper in the proprio state (columns 6 / 13), i.e. the
             commands already executed. robomme_convert.py (11-23) read the action AT frame i instead, one frame
             earlier -- online that command is what the policy is about to choose, so the record arm uses the shifted
             reading (decided 12-02 before card 43's registration; the 11-23 rule-A files are not changed).
  height   = the end-effector z (eef_state, proprio_raw columns 0-2 = x y z).
  arm 1    = a still dummy (gripper open, position 0): it never yields an event.
The detector and its thresholds are fullft.events (EventDetector / detect, rule_for); V3C = the timely writer of the
RMBench final candidate (delta 0.012 m, min_path 0.015 m, provisional 0.002 m).
"""
from __future__ import annotations

from typing import Dict, List, Optional, Sequence

import numpy as np

from .events import EventDetector, EventRule, detect

V3C = EventRule(delta=0.012, min_path=0.015, provisional=0.002)


def command01(a: float) -> float:
    """RoboMME gripper action (-1 close / +1 open) -> [0, 1] (0 closed, 1 open), as robomme_convert.py."""
    return (float(a) + 1.0) / 2.0


def gripper_in_force(gripper_action: Sequence[float], action_valid: Sequence[bool]) -> np.ndarray:
    """[L] the commanded gripper in [0, 1] in force at each frame (the last valid command executed before it; 1.0 at
    frame 0 and until the first valid action has been executed)."""
    out = np.ones(len(gripper_action), dtype=np.float64)
    last = 1.0
    for i in range(len(gripper_action)):
        out[i] = last
        a = gripper_action[i]
        if bool(action_valid[i]) and np.isfinite(a):
            last = command01(a)
    return out


def arm_inputs(gripper: float, eef_xyz: Sequence[float]):
    """One frame's detector inputs: gripper [2] (arm 1 open), positions [2, 3] (arm 1 at the origin)."""
    pos = np.zeros((2, 3), dtype=np.float64)
    pos[0] = np.asarray(eef_xyz, dtype=np.float64)[:3]
    return [float(gripper), 1.0], pos


def episode_events(gripper_action: Sequence[float], action_valid: Sequence[bool], eef_xyz: np.ndarray,
                   rule: EventRule = V3C) -> List[dict]:
    """The events of a recorded episode (fullft.events.detect over the signal above)."""
    g = gripper_in_force(gripper_action, action_valid)
    eef_xyz = np.asarray(eef_xyz, dtype=np.float64)
    grip = np.stack([g, np.ones_like(g)], axis=1)
    pos = np.zeros((len(g), 2, 3), dtype=np.float64)
    pos[:, 0] = eef_xyz[:, :3]
    return detect(grip, pos, rule)


class EventStream:
    """Online form for the closed loop: frames arrive in order with their end-effector pose; the policy reports the
    actions it hands out (executed one per frame from the decision frame on). step(frame, eef_xyz) feeds the detector
    with the command in force at that frame. Same events as episode_events on the same episode (tested)."""

    def __init__(self, rule: EventRule = V3C):
        self.detector = EventDetector(rule)
        self.events: List[dict] = []
        self.commands: Dict[int, float] = {}      # frame -> gripper action (-1..1) executed at that frame
        self.upto = -1
        self.last = 1.0                           # command in force before the first action

    def executed(self, first_frame: int, gripper_actions: Sequence[float]) -> None:
        """The policy handed out actions for frames first_frame, first_frame + 1, ... (gripper column, -1..1)."""
        for k, a in enumerate(gripper_actions):
            self.commands[int(first_frame) + k] = float(a)

    def step(self, frame: int, eef_xyz: Sequence[float]) -> List[dict]:
        frame = int(frame)
        if frame != self.upto + 1:
            raise ValueError(f"event stream: frame {frame} after {self.upto}")
        if frame > 0 and (frame - 1) in self.commands:
            self.last = command01(self.commands[frame - 1])
        grip, pos = arm_inputs(self.last, eef_xyz)
        new = []
        for e in self.detector.step(frame, grip, pos):
            e["confirmed"] = e.pop("visible", frame)       # the provisional write's visible frame (online.py)
            new.append(e)
        self.events.extend(new)
        self.upto = frame
        return new

    def pending(self) -> List[dict]:
        return self.detector.pending()


def check30(records: Sequence[dict], events: Dict[str, List[dict]]) -> dict:
    """Plan v23 check 30 (registered 12-02 before any count): per task, closes / opens / bottoms / tops of arm 0 per
    demo against the demo's count N. 'matches' when the closes are N + c for one constant c (the task's most common
    offset) in at least 95 % of the demos; the table N -> counts is always reported."""
    from collections import Counter, defaultdict
    out = {}
    for task in sorted({r["task"] for r in records}):
        rows = [r for r in records if r["task"] == task]
        per_n = defaultdict(lambda: defaultdict(Counter))
        offsets = Counter()
        for r in rows:
            ev = [e for e in events.get(r["episode_id"], []) if int(e["arm"]) == 0]
            k = Counter(e["kind"] for e in ev)
            n = int(r["N"]) if r.get("N") is not None else -1
            for kind in ("close", "open", "bottom", "top"):
                per_n[n][kind][k.get(kind, 0)] += 1
            offsets[k.get("close", 0) - n] += 1
        c, hit = offsets.most_common(1)[0] if offsets else (None, 0)
        out[task] = {"demos": len(rows), "close_minus_N": dict(sorted(offsets.items())), "offset": c,
                     "share_at_offset": round(hit / max(1, len(rows)), 4),
                     "matches": bool(rows) and hit >= 0.95 * len(rows),
                     "by_N": {str(n): {kind: dict(sorted(v.items())) for kind, v in kinds.items()}
                              for n, kinds in sorted(per_n.items())}}
    return out
