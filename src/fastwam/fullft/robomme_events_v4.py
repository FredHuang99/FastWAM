"""RoboMME body events, rule v4 (12-17, Opus; Fable's RoboMME decision v2 items 5 and 12; frozen in
scripts/robomme/H21_H22_AUDIT_REGISTERED.md before any RoboMME data was read). One arm (the Panda). Label-free, no
learnable parameters, thresholds on distances and angles only (holding still or moving slower gives the same events
at the corresponding rows). The same code runs offline (the training events, the audit) and online (the policy), so
the model sees at test time what it was trained on.

Signals per row: end-effector xyz (metres; RoboMME's eef_state[:3]) and the gripper WIDTH w = the sum of the two finger
openings (RoboMME's gripper_state, 0 closed .. 0.08 open). The width, not the gripper command, because the
conditioning demonstration gives no command at test time (only the observation lists), and because the width also
tells a grasp that holds something from a close on nothing.

Events (each {"frame", "confirmed", "kind", "family", "phase", "xyz", ...}):
  gripper    "close" / "open": the width leaves its last plateau by >= width_start (the event's frame) and settles
             >= width_delta away on a new plateau (width within width_stable over width_stable_rows rows; confirmed
             there); a close whose plateau is >= hold_width is a "hold" ("hold": True), else empty.
  height     "bottom" / "top": the end-effector height turns after moving >= z_delta down (up) and coming back >= z_delta
             (the v3c reversal without the provisional write); frame = the turning point.
  horizontal "turn_left" / "turn_right" / "reverse": the xy path is cut into steps of xy_step metres of path; when two
             consecutive steps' headings differ by >= turn_deg (>= reverse_deg: "reverse"; else left / right by the
             sign of the z cross product in the world frame); frame = the row where the second step starts.
  debounce   height and horizontal events closer than min_path metres of end-effector path to the previous event of the
             same family are dropped; gripper events are never dropped (a gripper change needs no path).
Every event carries the phase of its frame ("shown" = the conditioning demonstration, "done" = the policy's own
execution) and the xyz at its frame.

Rule v4.1 (12-19, Opus; FableAnswer v34 approval 3, the user's 12-19 decisions; registered in
scripts/robomme/AUDIT16_V2_REGISTERED.md before the audit's second version ran). Three switches, all off by default, so
RuleV4() and V4 are exactly the frozen v4 above:
  phase_reset (3a) at the first row of a new phase (the conditioning demonstration -> the policy's own execution), the
             height and horizontal detectors start afresh from that row: the jump between the two segments (an
             unrecorded move back to the start) is no path and makes no event; the debounce restarts as at the
             episode's start. The gripper detector is not touched.
  demo_end   (3b) one 'demo_end' event (family 'marker') at the last row of the demonstration, xyz = that row's
             end-effector position; confirmed at the first row of the execution (online: when the first own frame
             arrives).
  turn_mode  (3c) 'adjacent' (v4: two consecutive xy steps' headings differ by >= turn_deg) or 'cumulative': the
             heading has turned by >= turn_deg since the reference heading (the heading of the step at the last
             horizontal event; before any, the first step's heading); left / right / reverse as before, by the
             signed turn from the reference. Which of adjacent 60, cumulative 60 and cumulative 40 the RoboMME models
             use is chosen by the audit's second version under the rule registered there (V41_CANDIDATES).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import List, Optional, Sequence

import numpy as np


@dataclass(frozen=True)
class RuleV4:
    width_start: float = 0.002
    width_delta: float = 0.010
    width_stable: float = 0.0015
    width_stable_rows: int = 3
    hold_width: float = 0.005
    z_delta: float = 0.012
    min_path: float = 0.015
    xy_step: float = 0.02
    turn_deg: float = 60.0
    reverse_deg: float = 150.0
    use_gripper: bool = True
    use_height: bool = True
    use_horizontal: bool = True
    phase_reset: bool = False                 # v4.1 3a
    demo_end: bool = False                    # v4.1 3b
    turn_mode: str = "adjacent"               # v4.1 3c: "adjacent" (v4) | "cumulative"


V4 = RuleV4()
V41 = RuleV4(phase_reset=True, demo_end=True)                     # 3a + 3b, adjacent 60 degrees (the status quo)
V41_CANDIDATES = {"adj60": V41,
                  "cum60": replace(V41, turn_mode="cumulative", turn_deg=60.0),
                  "cum40": replace(V41, turn_mode="cumulative", turn_deg=40.0)}
KINDS_V41 = ("close", "open", "bottom", "top", "turn_left", "turn_right", "reverse", "demo_end")


@dataclass
class _State:
    # gripper
    ref: Optional[float] = None
    start: Optional[int] = None
    recent: List[float] = field(default_factory=list)
    # height
    z_dir: int = 0
    z_ext: Optional[float] = None
    z_ext_frame: int = 0
    z_anchor: Optional[float] = None
    # horizontal
    seg_xy: Optional[np.ndarray] = None
    seg_frame: int = 0
    seg_path: float = 0.0
    heading: Optional[float] = None
    ref_heading: Optional[float] = None       # v4.1 cumulative turns
    # phases (v4.1)
    last_phase: Optional[str] = None
    last_frame: Optional[int] = None
    # path and debounce
    last_xyz: Optional[np.ndarray] = None
    path_h: float = float("inf")       # path since the last height event
    path_xy: float = float("inf")      # path since the last horizontal event
    xyz_at: dict = field(default_factory=dict)
    phase_at: dict = field(default_factory=dict)


class DetectorV4:
    """Streaming detector: step(frame, width, xyz, phase) once per row, in order; returns the events confirmed now."""

    def __init__(self, rule: RuleV4 = V4):
        self.rule = rule
        self.s = _State()

    def _event(self, frame: int, confirmed: int, kind: str, family: str, **extra) -> dict:
        xyz = self.s.xyz_at.get(frame)
        e = {"frame": int(frame), "confirmed": int(confirmed), "kind": kind, "family": family,
             "phase": self.s.phase_at.get(frame, "done"),
             "xyz": [round(float(v), 5) for v in xyz] if xyz is not None else None}
        e.update(extra)
        return e

    def step(self, frame: int, width: float, xyz: Sequence[float], phase: str = "done") -> List[dict]:
        r, s = self.rule, self.s
        p = np.asarray(xyz, dtype=np.float64)[:3]
        frame = int(frame)
        s.xyz_at[frame] = p.copy()
        s.phase_at[frame] = phase
        out: List[dict] = []
        if s.last_phase is not None and phase != s.last_phase:        # v4.1: a new phase starts at this row
            if r.demo_end and s.last_phase == "shown" and s.last_frame is not None:
                out.append(self._event(s.last_frame, frame, "demo_end", "marker"))
            if r.phase_reset:
                s.z_dir, s.z_ext, s.z_ext_frame, s.z_anchor = 0, None, 0, None
                s.seg_xy, s.seg_frame, s.seg_path, s.heading, s.ref_heading = None, 0, 0.0, None, None
                s.last_xyz, s.path_h, s.path_xy = None, float("inf"), float("inf")
        s.last_phase, s.last_frame = phase, frame
        d = 0.0
        if s.last_xyz is not None:
            d = float(np.linalg.norm(p - s.last_xyz))
            s.path_h += d
            s.path_xy += d
        dxy = float(np.linalg.norm(p[:2] - s.last_xyz[:2])) if s.last_xyz is not None else 0.0
        s.last_xyz = p.copy()

        if r.use_gripper:
            w = float(width)
            if s.ref is None:
                s.ref = w
            elif s.start is None:
                if abs(w - s.ref) >= r.width_start:
                    s.start, s.recent = frame, [w]
            else:
                s.recent = (s.recent + [w])[-r.width_stable_rows:]
                if abs(w - s.ref) < r.width_start:
                    s.start, s.recent = None, []                       # came back: no event
                elif (abs(w - s.ref) >= r.width_delta and len(s.recent) == r.width_stable_rows
                      and max(s.recent) - min(s.recent) <= r.width_stable):
                    if w < s.ref:
                        out.append(self._event(s.start, frame, "close", "gripper", hold=bool(w >= r.hold_width),
                                               width=round(w, 5)))
                    else:
                        out.append(self._event(s.start, frame, "open", "gripper", width=round(w, 5)))
                    s.ref, s.start, s.recent = w, None, []

        if r.use_height:
            z = float(p[2])
            if s.z_ext is None:
                s.z_ext, s.z_ext_frame, s.z_anchor = z, frame, z
            elif s.z_dir == 0:
                if z <= s.z_anchor - r.z_delta:
                    s.z_dir, s.z_ext, s.z_ext_frame = -1, z, frame
                elif z >= s.z_anchor + r.z_delta:
                    s.z_dir, s.z_ext, s.z_ext_frame = 1, z, frame
            elif s.z_dir < 0:
                if z < s.z_ext:
                    s.z_ext, s.z_ext_frame = z, frame
                elif z >= s.z_ext + r.z_delta:
                    if s.path_h >= r.min_path:
                        out.append(self._event(s.z_ext_frame, frame, "bottom", "height"))
                        s.path_h = 0.0
                    s.z_dir, s.z_ext, s.z_ext_frame = 1, z, frame
            else:
                if z > s.z_ext:
                    s.z_ext, s.z_ext_frame = z, frame
                elif z <= s.z_ext - r.z_delta:
                    if s.path_h >= r.min_path:
                        out.append(self._event(s.z_ext_frame, frame, "top", "height"))
                        s.path_h = 0.0
                    s.z_dir, s.z_ext, s.z_ext_frame = -1, z, frame

        if r.use_horizontal:
            if s.seg_xy is None:
                s.seg_xy, s.seg_frame, s.seg_path = p[:2].copy(), frame, 0.0
            else:
                s.seg_path += dxy
                if s.seg_path >= r.xy_step:
                    v = p[:2] - s.seg_xy
                    if float(np.linalg.norm(v)) > 1e-9:
                        h = math.atan2(float(v[1]), float(v[0]))
                        if r.turn_mode == "cumulative":                  # v4.1 3c
                            if s.ref_heading is None:
                                s.ref_heading = h
                            else:
                                diff = math.degrees((h - s.ref_heading + math.pi) % (2 * math.pi) - math.pi)
                                if abs(diff) >= r.turn_deg and s.path_xy >= r.min_path:
                                    kind = "reverse" if abs(diff) >= r.reverse_deg else ("turn_left" if diff > 0 else "turn_right")
                                    out.append(self._event(s.seg_frame, frame, kind, "horizontal", angle=round(diff, 1)))
                                    s.path_xy = 0.0
                                    s.ref_heading = h
                        elif s.heading is not None:
                            diff = math.degrees((h - s.heading + math.pi) % (2 * math.pi) - math.pi)
                            if abs(diff) >= r.turn_deg and s.path_xy >= r.min_path:
                                kind = "reverse" if abs(diff) >= r.reverse_deg else ("turn_left" if diff > 0 else "turn_right")
                                out.append(self._event(s.seg_frame, frame, kind, "horizontal", angle=round(diff, 1)))
                                s.path_xy = 0.0
                        s.heading = h
                    s.seg_xy, s.seg_frame, s.seg_path = p[:2].copy(), frame, 0.0
        return out


def detect_v4(width: Sequence[float], xyz: np.ndarray, shown: Optional[Sequence[bool]] = None,
              rule: RuleV4 = V4) -> List[dict]:
    """Batch form over a whole episode (identical to feeding DetectorV4 row by row)."""
    det = DetectorV4(rule)
    xyz = np.asarray(xyz, dtype=np.float64)
    events = []
    for t in range(len(width)):
        phase = "shown" if (shown is not None and bool(shown[t])) else "done"
        events.extend(det.step(t, float(width[t]), xyz[t], phase))
    events.sort(key=lambda e: (e["frame"], e["family"]))
    return events


def width_of(gripper_state: np.ndarray) -> np.ndarray:
    """RoboMME gripper_state [n, 2] (each finger 0..0.04) -> width [n] (0..0.08)."""
    g = np.asarray(gripper_state, dtype=np.float64).reshape(len(gripper_state), -1)
    return g[:, :2].sum(axis=1)


def grasps(events: Sequence[dict], phase: Optional[str] = None) -> List[dict]:
    return [e for e in events if e["kind"] == "close" and e.get("hold") and (phase is None or e["phase"] == phase)]


def releases(events: Sequence[dict], phase: Optional[str] = None) -> List[dict]:
    """'open' events that follow a holding close (the next open after each hold)."""
    out, holding = [], False
    for e in sorted(events, key=lambda e: e["frame"]):
        if e["family"] != "gripper":
            continue
        if e["kind"] == "close":
            holding = bool(e.get("hold"))
        elif e["kind"] == "open":
            if holding and (phase is None or e["phase"] == phase):
                out.append(e)
            holding = False
    return out


def button_presses_closed(events: Sequence[dict], phase: Optional[str] = None) -> List[dict]:
    """Audit v2 (12-19, FableAnswer v34 1.11 item 4): 'bottom' events while the gripper is CLOSED ON NOTHING (the last
    gripper event before it is a close without a hold). The descent before a grasp (gripper still open) is no press."""
    out, state = [], "open"
    for e in sorted(events, key=lambda e: (e["frame"], e["family"] != "gripper")):
        if e["family"] == "gripper":
            state = ("holding" if e.get("hold") else "closed_empty") if e["kind"] == "close" else "open"
        elif e["kind"] == "bottom" and state == "closed_empty" and (phase is None or e["phase"] == phase):
            out.append(e)
    return out


def button_presses(events: Sequence[dict], phase: Optional[str] = None) -> List[dict]:
    """'bottom' events while nothing is held."""
    out, holding = [], False
    for e in sorted(events, key=lambda e: (e["frame"], e["family"] != "gripper")):
        if e["family"] == "gripper":
            holding = e["kind"] == "close" and bool(e.get("hold"))
        elif e["kind"] == "bottom" and not holding and (phase is None or e["phase"] == phase):
            out.append(e)
    return out
