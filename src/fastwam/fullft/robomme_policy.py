"""RoboMME closed loop, policy side (plan v22 6.6 step 4; Status 11-28 12.10), 11-28 17:28 Opus. Runs in mwam5090 on one
GPU; the simulator side (scripts/robomme/robomme_client.py) runs in RoboMME's own image. The two talk over an AF_UNIX
socket in a folder both containers mount (multiprocessing.connection with an authkey read from a key file). Every
message is bytes: a 4-byte big-endian header length, a JSON header, then raw uint8 image bytes -- neither side
unpickles the other's numpy (the two images pin different numpy versions).
  request {"cmd": "reset", "task", "episode", "goal"}                         -> {"ok": true, "demo": "keep" | "skip"}
          (12-19 Y0: "keep" = a model trained with data.shown=keep; the client then sends the conditioning
          demonstration's frames first, as frames 0.. with "shown": true, then its own frames)
  request {"cmd": "decide", "frames": [{"frame", "eef" [6], "grip" [2], "shape" [H, W, 3]}, ...]} + per frame the
          front then the wrist image bytes (every frame since the last decision, contiguous from 0)
                                                                              -> {"ok": true, "actions": [[7] x execute]}
  request {"cmd": "close"}                                                     -> {"ok": true}; the server exits
  12-01 (plan v23 automation item 7: a resident client, started once by the user, scripts/robomme/robomme_daemon.py):
  request {"cmd": "job"}  -> {"ok": true, "job": the --job spec or null, "client_py": scripts/robomme/robomme_client.py's
          source (the resident stub runs the current client code of this checkout)}
  request {"cmd": "result", "row": {...}} -> {"ok": true}; the row is appended to <log>/episodes.jsonl; at "close" with a
          job, <log>/SUMMARY.json (task, dataset, episodes, success, errors, status counts, max_steps).
  --accept-timeout S: no client connects within S seconds -> exit 4 ("no RoboMME client: is the resident container up?").
Per frame the training path (scripts/robomme/robomme_encode.py): libero_image (224 x 448, [-1, 1]) -> the eager
single-frame VAE (memory_s1.encode_latent); proprio = eef_state (6) + gripper_state (2) normalised with the dense root's
NORM_STATS.json (robomme_norm.py: min/max -> [-1, 1], clamp +-5). Text: the training cache's T5 features of a demo with
the same goal string (goal from the conversion's episode json, text from the dense root: exactly what training saw);
a goal no demo has -> T5 (memory_s1.encode_text, the training call) on the GPU (T5 is kept on the CPU and moved over
for the call, so the 32 GB card holds the model and the VAE between calls); memoised per goal. One decision = fullft.online.decide_encoded (the export's history
selection, frame cache and sampling; --steps, default the export's sample_steps); the 32 actions are denormalised with
the inverse min/max map, the gripper clipped to [-1, 1], and the first --execute returned (absolute ee_pose: position 3
+ RPY 3 + gripper 1, RoboMME's ee_pose action space).
Noise: per decision, torch.Generator seeded from (episode, frame[, MWAM_NOISE_SALT]) -> [1, 32, action_dim] standard
normal (the same draws for every checkpoint on the same episode and frame).
Variants: none / ar (no events needed); 12-02 (plan v23 card 43, R2): arprop (the body record) and arclk (the clock).
arprop streams fullft.robomme_events.EventStream -- the same reading as the training events files
(scripts/robomme/robomme_events_v3c.py): the gripper command in force at a frame = the gripper of the last action this
policy handed out for an earlier frame, the height = the frame's end-effector z, the model's own thresholds
(events.rule_for) -- and builds the record exactly as fullft.online.FullSession does (history.ledger_entries with the
model's lag, provisional entries from the detector's pending(), data.ledger_tensor with the 8-number proprio).
arclk: history.clock_frames / data.clock_tensor. Per-frame proprio is kept for the whole episode (the record and the
clock read it at past frames). MWAM_LEDGER=off: no entry (diagnostics only). prop / event / arev stay refused.
  CUDA_VISIBLE_DEVICES=<g> PYTHONPATH=src /opt/mwam/bin/python -m fastwam.fullft.robomme_policy --checkpoint X \\
      --root outputs/robomme/dense_robomme_v1 --socket DIR/rpc.sock --key-file DIR/rpc.key --execute 8 --log DIR
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import struct
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import torch

HORIZON = 32
_ENCODE = None


def libero_image(front, wrist):
    """scripts/robomme/robomme_encode.py's libero_image (the training cache's image path), loaded from the repo."""
    global _ENCODE
    if _ENCODE is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "robomme_encode", Path(__file__).resolve().parents[3] / "scripts/robomme/robomme_encode.py")
        _ENCODE = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_ENCODE)
    return _ENCODE.libero_image(front, wrist)


# ----------------------------------------------------------------------------- framing (shared with the client)
def pack(header: dict, payload: bytes = b"") -> bytes:
    h = json.dumps(header).encode()
    return struct.pack(">I", len(h)) + h + payload


def unpack(message: bytes) -> Tuple[dict, bytes]:
    (n,) = struct.unpack(">I", message[:4])
    return json.loads(message[4:4 + n].decode()), message[4 + n:]


def split_images(frames: List[dict], payload: bytes):
    """[(frame dict, front uint8 [H, W, 3], wrist uint8 [H, W, 3])] from a decide request."""
    import numpy as np
    out, at = [], 0
    for f in frames:
        h, w, c = (int(x) for x in f["shape"])
        size = h * w * c
        front = np.frombuffer(payload[at:at + size], dtype=np.uint8).reshape(h, w, c)
        wrist = np.frombuffer(payload[at + size:at + 2 * size], dtype=np.uint8).reshape(h, w, c)
        at += 2 * size
        out.append((f, front, wrist))
    if at != len(payload):
        raise ValueError(f"payload holds {len(payload)} bytes, the frames describe {at}")
    return out


# ----------------------------------------------------------------------------- normalisation
class Norm:
    """NORM_STATS.json of the dense root (robomme_norm.py)."""

    def __init__(self, path: Path):
        doc = json.loads(Path(path).read_text())
        st = doc["stats"]
        self.sha = doc.get("sha256", "")
        self.p_scale, self.p_offset = torch.tensor(st["proprio"]["scale"]), torch.tensor(st["proprio"]["offset"])
        self.a_scale, self.a_offset = torch.tensor(st["actions"]["scale"]), torch.tensor(st["actions"]["offset"])

    def proprio(self, raw: torch.Tensor) -> torch.Tensor:
        return torch.clamp(raw.float() * self.p_scale + self.p_offset, -5.0, 5.0)

    def actions(self, normalised: torch.Tensor) -> torch.Tensor:
        a = (normalised.float().cpu() - self.a_offset) / self.a_scale
        a[..., -1] = a[..., -1].clamp(-1.0, 1.0)
        return a


def frame_fingerprint(img) -> dict:
    """12-19 (FableAnswer v34 2.6 item 3(a): the first frame's picture on two machines): one camera's uint8 image [H, W, 3]
    -> its shape, sha256, per-channel mean / std and an 8 x 8 average-pooled thumbnail (uint8, base64), so two machines'
    pictures of the same episode can be compared without moving the images."""
    import base64
    import numpy as np
    a = np.ascontiguousarray(np.asarray(img, dtype=np.uint8))
    h, w = (a.shape[0] // 8) * 8, (a.shape[1] // 8) * 8
    thumb = a[:h, :w].reshape(h // 8, 8, w // 8, 8, -1).mean(axis=(1, 3)).round().astype(np.uint8)
    f = a.reshape(-1, a.shape[-1]).astype(np.float64)
    return {"shape": list(a.shape), "sha256": hashlib.sha256(a.tobytes()).hexdigest(),
            "mean": [round(float(x), 3) for x in f.mean(0)], "std": [round(float(x), 3) for x in f.std(0)],
            "thumb_shape": list(thumb.shape), "thumb_b64": base64.b64encode(thumb.tobytes()).decode()}


def noise_for(episode: int, frame: int, action_dim: int, salt: str = "") -> torch.Tensor:
    key = f"robomme-closed-loop|{int(episode)}|{int(frame)}" + (f"|{salt}" if salt else "")
    seed = int(hashlib.sha256(key.encode()).hexdigest()[:15], 16)
    g = torch.Generator().manual_seed(seed)
    return torch.randn(1, HORIZON, int(action_dim), generator=g)


# ----------------------------------------------------------------------------- the policy
# 12-24 (Opus; H24_ROBOMME16_REGISTERED.md section 4 = Decision v2 item 11 / H-30 / E-48, sensitivity at evaluation):
# MWAM_SENS selects ONE change of the chosen model's inputs; unset = exactly as before.
#   no_shown     the demonstration's record entries removed (events of phase "shown", the demo_end marker included)
#   no_done      the executed record entries removed (events of phase "done")
#   no_newkinds  turn and reverse entries not written (kinds turn_left / turn_right / reverse)
#   anchor48 / anchor0   the anchor frame taken from history row 48 / 0 instead of the trained row
# Only the record's entries (and the anchor row) change; the event frames that pick history images do not.
SENS_MODES = ("no_shown", "no_done", "no_newkinds", "anchor48", "anchor0")
NEW_KINDS = ("turn_left", "turn_right", "reverse")


def sens_mode() -> str:
    m = os.environ.get("MWAM_SENS", "").strip()
    if m and m not in SENS_MODES:
        raise ValueError(f"MWAM_SENS={m!r}: one of {SENS_MODES} or unset")
    return m


def sens_events(events, mode: str):
    """The events the record is written from under sensitivity mode `mode` (others unchanged)."""
    if mode == "no_shown":
        return [e for e in events if e.get("phase", "done") != "shown"]
    if mode == "no_done":
        return [e for e in events if e.get("phase", "done") == "shown"]
    if mode == "no_newkinds":
        return [e for e in events if e.get("kind") not in NEW_KINDS]
    return list(events)


class RoboMMEPolicy:
    EVENT_VARIANTS = ("prop", "event", "arev")       # 12-02: arprop and arclk are supported (card 43)

    def __init__(self, checkpoint: str, root: str, device: str = "cuda", steps: int = 0, execute: int = 8):
        from fastwam.models.wan22.helpers.loader import _load_registered_model
        from fastwam.models.wan22.wan_video_text_encoder import HuggingfaceTokenizer
        from .online import load_export
        self.device = torch.device(device)
        self.model, self.cfg, _ = load_export(checkpoint, device)
        self.rule = self.cfg.rule
        self.sens = sens_mode()
        if self.sens in ("anchor48", "anchor0"):
            import dataclasses
            if not getattr(self.rule, "anchor", False):
                raise ValueError(f"MWAM_SENS={self.sens}: this model has no anchor frame")
            self.rule = dataclasses.replace(self.rule, anchor_row=48 if self.sens == "anchor48" else 0)
        if self.sens:
            print(f"[robomme-policy] sensitivity MWAM_SENS={self.sens} (anchor_row {self.rule.anchor_row})", flush=True)
        if self.rule.variant in self.EVENT_VARIANTS:
            raise ValueError(f"history '{self.rule.variant}' is not supported on RoboMME (none / ar / arprop / arclk)")
        self.action_dim = None
        self.steps = int(steps or getattr(self.cfg.model, "sample_steps", 10) or 10)
        self.execute = int(execute)
        root = Path(root)
        self.norm = Norm(root / "NORM_STATS.json")
        self.action_dim = int(self.norm.a_scale.numel())
        enc = getattr(self.model.mot.mixtures["action"], "action_encoder", None)
        if enc is not None and int(enc.in_features) != self.action_dim:
            raise ValueError(f"the export's action width {enc.in_features} != NORM_STATS actions {self.action_dim}")
        if int(self.model.proprio_encoder.in_features) != int(self.norm.p_scale.numel()):
            raise ValueError("the export's proprio width does not match NORM_STATS proprio")
        paths = json.loads((root / "IDENTITY.json").read_text())["config"]["paths"]
        self.vae = _load_registered_model(paths["vae"], "wan_video_vae", torch.bfloat16, str(self.device))
        self.vae.eval().requires_grad_(False)
        self.t5 = _load_registered_model(paths["t5"], "wan_video_text_encoder", torch.bfloat16, "cpu")
        self.t5.eval().requires_grad_(False)
        self.tokenizer = HuggingfaceTokenizer(paths["tokenizer"], seq_len=128, clean="whitespace", local_files_only=True)
        self.text_memo: Dict[str, torch.Tensor] = {}
        self.text_source: Dict[str, str] = {}
        self.cache_goals = self._cache_goals(root)
        self.salt = os.environ.get("MWAM_NOISE_SALT", "").strip()
        # 12-21 (Opus; H-24, the test set's three inference seeds 7 / 42 / 0 "as the official evaluation script sets
        # them": torch, numpy and random at the start of the process that draws the sampling noise -- this server):
        # MWAM_INFER_SEED=N seeds the three here and enters the noise key ("seed<N>"), so seed 7 / 42 / 0 give three
        # different, reproducible noise streams. Unset -> exactly as before (validation, earlier runs).
        sd = os.environ.get("MWAM_INFER_SEED", "").strip()
        self.infer_seed = int(sd) if sd else None
        if self.infer_seed is not None:
            import random
            import numpy as _np
            random.seed(self.infer_seed); _np.random.seed(self.infer_seed); torch.manual_seed(self.infer_seed)
            self.salt = (self.salt + "|" if self.salt else "") + f"seed{self.infer_seed}"
        self.reset("", -1, "")

    @staticmethod
    def _cache_goals(root: Path) -> Dict[str, str]:
        """goal string -> a dense episode folder whose demo carries it (conversion RECORDS / episode json)."""
        out: Dict[str, str] = {}
        try:
            convert = Path(json.loads((root / "IDENTITY.json").read_text())["convert"])
            for r in json.loads((convert / "RECORDS.json").read_text()):
                meta = json.loads((convert / r["file"]).with_suffix(".json").read_text())
                folder = root / "cache" / r["episode_id"].replace("/", "_")
                if (folder / "encodings.pt").exists():
                    out.setdefault(meta["goal"], str(folder))
        except (OSError, KeyError, ValueError) as e:
            print(f"[robomme-policy] no goal map from the conversion ({type(e).__name__}: {e}); T5 for every goal", flush=True)
        return out

    def _text(self, goal: str) -> torch.Tensor:
        if goal not in self.text_memo:
            if goal in self.cache_goals:
                e = torch.load(Path(self.cache_goals[goal]) / "encodings.pt", map_location="cpu", weights_only=True, mmap=True)
                self.text_memo[goal] = e["text"][None].to(torch.bfloat16).clone()
                self.text_source[goal] = "cache " + Path(self.cache_goals[goal]).name
            else:
                from fastwam.memory_s1.model import encode_text
                self.t5.to(self.device)
                try:
                    f, _ = encode_text(self.t5, self.tokenizer, goal, self.device)
                finally:
                    self.t5.to("cpu")
                    torch.cuda.empty_cache()
                self.text_memo[goal] = f.to(torch.bfloat16).cpu()
                self.text_source[goal] = "t5"
            print(f"[robomme-policy] text for {goal!r}: {self.text_source[goal]}", flush=True)
        return self.text_memo[goal]

    def reset(self, task: str, episode: int, goal: str):
        from .online import FrameCache
        self.task, self.episode, self.goal = task, int(episode), goal
        self.raw: Dict[int, tuple] = {}
        self.encoded: Dict[int, tuple] = {}
        self.cache = FrameCache()
        self.text = None
        self.decisions = 0
        self.seen_upto = -1
        self._frame0_done = False                      # 12-19 item 3(a): the episode's own first frame, fingerprinted once
        self.prop: Dict[int, "np.ndarray"] = {}         # frame -> raw eef (6) + gripper widths (2), whole episode
        self.stream = None
        self.v41, self.v41_events = None, []            # 12-19 Y0: rule v4.1 online (data.events_rule)
        key = str(getattr(self.cfg.data, "events_rule", "") or "")
        if self.rule.variant == "arprop" and key:
            from .robomme_events_v4 import V41_CANDIDATES, DetectorV4
            self.v41 = DetectorV4(V41_CANDIDATES[key[len("v41_"):]])
        elif self.rule.variant == "arprop":
            from .events import rule_for
            from .robomme_events import EventStream
            self.stream = EventStream(rule_for(self.rule))
        if goal:
            self.text = self._text(goal).to(self.device)

    @torch.no_grad()
    def _encode(self, ids):
        import numpy as np
        from fastwam.memory_s1.model import encode_latent
        todo = [i for i in ids if i not in self.encoded]
        for i in todo:
            front, wrist, eef, grip = self.raw[i]
            image = libero_image(front[None], wrist[None])                     # [1, 3, 224, 448] in [-1, 1]
            latent = encode_latent(self.vae, image.to(self.device))[0]          # [48, 1, 14, 28]
            proprio = self.norm.proprio(torch.tensor(np.concatenate([eef, grip]), dtype=torch.float32))
            self.encoded[i] = (latent, proprio.to(self.device))

    @torch.no_grad()
    def decide(self, frames) -> List[List[float]]:
        import numpy as np
        from .history import select
        from .online import decide_encoded, keep_set, prefetch_on
        if self.text is None:
            raise ValueError("decide before reset")
        got = [int(f["frame"]) for f, _, _ in frames]
        if not got or got != list(range(self.seen_upto + 1, self.seen_upto + 1 + len(got))):
            raise ValueError(f"frames {got[:3]}... do not continue from {self.seen_upto} contiguously")
        for f, front, wrist in frames:
            j = int(f["frame"])
            eef, grip = np.asarray(f["eef"], np.float64), np.asarray(f["grip"], np.float64)
            if not bool(f.get("shown", False)) and not getattr(self, "_frame0_done", True):
                self._frame0_done = True
                out0 = getattr(self, "frame0_path", None)
                if out0 is not None:
                    try:
                        with open(out0, "a") as fh:
                            fh.write(json.dumps({"task": self.task, "episode": self.episode, "frame": j,
                                                 "front": frame_fingerprint(front), "wrist": frame_fingerprint(wrist)}) + "\n")
                    except OSError as e:                # a fingerprint never stops an evaluation
                        print(f"[robomme-policy] frame0 fingerprint not written: {e}", flush=True)
            self.raw[j] = (np.array(front), np.array(wrist), eef, grip)
            self.prop[j] = np.concatenate([eef, grip])
            if getattr(self, "v41", None) is not None:  # 12-19 Y0: the same detector as data.robomme_v41_events
                phase = "shown" if bool(f.get("shown", False)) else "done"
                self.v41_events += [dict(e, arm=0) for e in self.v41.step(j, float(grip[:2].sum()), eef[:3], phase)]
            elif self.stream is not None:
                self.stream.step(j, eef[:3])
        self.seen_upto = current = got[-1]
        known, ledger, entries = self._memory(current)
        ids, _ = select(self.rule, current, known)
        self._encode(sorted(set(ids) | {current}))
        noise = noise_for(self.episode, current, self.action_dim, self.salt).to(torch.bfloat16).float()
        out = decide_encoded(self.model, self.rule, self.cache, self.encoded, current, self.text, noise, self.steps,
                             known, ledger, prefetch_next=(current + int(self.execute)) if prefetch_on() else None)
                                                       # 12-17 W-04: MWAM_PREFETCH=1 batches the next decision's new
                                                       # history frame into this prefill; unset = exactly as before
        actions = self.norm.actions(out["normalised"])
        if not bool(torch.isfinite(actions).all()):
            raise ValueError("Non-finite action")
        handed = actions[: self.execute]
        if self.stream is not None:                    # the commands executed from this frame on (card 43 reading)
            self.stream.executed(current, [float(a[-1]) for a in handed])
        keep = keep_set(self.rule, current, known)
        for i in [i for i in self.raw if i not in keep and i != current]:
            del self.raw[i]
            self.encoded.pop(i, None)
        self.last = {"frame": current, "history_ids": list(out["ids"]), "normalised": out["normalised"].float().cpu().tolist(),
                     "ledger": [[int(e["frame"]), int(e["arm"]), e["kind"], int(e.get("confirmed", e["frame"]))]
                                for e in entries]}
        self.decisions += 1
        return handed.tolist()

    def _proprio_of(self, frame: int) -> torch.Tensor:
        """Normalised 8-number proprio of an observed frame (as the dense root's 'proprio' key)."""
        return self.norm.proprio(torch.tensor(self.prop[int(frame)], dtype=torch.float32))

    def _memory(self, current: int):
        """(known event frames, ledger tensors or None, entries) for this decision; fullft.online.FullSession's arprop
        and arclk paths with the RoboMME event stream and proprio."""
        from .data import check_ledger_slots, clock_tensor, ledger_tensor
        from .events import event_frames
        from .history import clock_frames, ledger_entries
        rule, dim = self.rule, int(self.model.proprio_encoder.in_features)
        if rule.variant == "arprop" and getattr(self, "v41", None) is not None:   # 12-19 Y0 (v4.1 events, data.record_tensors)
            from .data import record_tensors
            seen = list(self.v41_events)
            known = event_frames(seen, before=current, known_by=current - int(rule.lag))
            entries = ledger_entries(rule, current, sens_events(seen, getattr(self, "sens", "")), self._proprio_of)
            if os.environ.get("MWAM_LEDGER", "").strip().lower() == "off":
                entries = []
            elif os.environ.get("MWAM_LEDGER", "").strip():
                raise ValueError("RoboMME closed loop: MWAM_LEDGER supports only 'off'")
            r = record_tensors(rule, entries, self._proprio_of, dim)
            used = int(r["ledger_slots"].sum()) if "ledger_slots" in r else int(rule.event_max)
            if used:
                check_ledger_slots(self.text[0], used, "(online instruction + record)")
            return known, (r["ledger"], r["ledger_valid"], r.get("ledger_slots")), entries
        if rule.variant == "arprop":
            import dataclasses
            if getattr(rule, "count_mode", ""):
                raise ValueError("RoboMME closed loop: history count_mode is not supported")
            per_task = bool(getattr(rule, "entries_by_task", ()))         # card 42 record sizes, as FullSession
            cap = rule.cap(self.task) if per_task else None
            rule_e = dataclasses.replace(rule, event_max=cap) if per_task else rule
            if self.decisions == 0:
                check_ledger_slots(self.text[0], cap if per_task else int(rule.event_max), "(online instruction)")
            seen = list(self.stream.events)
            known = event_frames(seen, before=current, known_by=current - int(rule.lag))
            evs = sens_events(seen + self.stream.pending(), getattr(self, "sens", ""))
            entries = ledger_entries(rule_e, current, evs, self._proprio_of)
            if os.environ.get("MWAM_LEDGER", "").strip().lower() == "off":
                entries = []
            elif os.environ.get("MWAM_LEDGER", "").strip():
                raise ValueError("RoboMME closed loop: MWAM_LEDGER supports only 'off'")
            ledger = ledger_tensor(rule, entries, self._proprio_of, proprio_dim=dim, cap=cap)
            if per_task:
                from .data import ledger_slot_mask
                ledger = ledger + (ledger_slot_mask(rule, cap),)
            return known, ledger, entries
        if rule.variant == "arclk":
            if self.decisions == 0:
                check_ledger_slots(self.text[0], int(rule.event_max), "(online instruction)")
            fr = clock_frames(rule, current)
            entries = [{"frame": f, "arm": -1, "kind": "clock", "confirmed": f} for f in fr]
            return [], clock_tensor(rule, fr, self._proprio_of, 1.0, mode="", current=current, proprio_dim=dim), entries
        return [], None, []


# ----------------------------------------------------------------------------- server
def endpoint(where: str):
    """'host:port' -> (AF_INET address, family); anything else = an AF_UNIX socket path. 11-28 20:47: the 5090 launcher
    uses TCP on 127.0.0.1 with the client joining mwam5090's network namespace (no shared folder needed)."""
    host, sep, port = str(where).rpartition(":")
    if sep and port.isdigit() and "/" not in where:
        return (host or "127.0.0.1", int(port)), "AF_INET"
    return str(where), "AF_UNIX"


def summary_of(rows, job):
    from collections import Counter
    return {"task": job.get("task"), "dataset": job.get("dataset", "test"), "episodes": len(rows),
            "success": sum(bool(r.get("success")) for r in rows), "errors": sum(r.get("status") == "error" for r in rows),
            "status": dict(Counter(str(r.get("status")) for r in rows)), "max_steps": job.get("max_steps"),
            "label": job.get("label")}


def serve(policy, socket: str, key: bytes, log_dir: Path, job: Optional[dict] = None, accept_timeout: float = 0):
    from multiprocessing.connection import Listener
    log_dir.mkdir(parents=True, exist_ok=True)
    dec = (log_dir / "decisions.jsonl").open("a")
    policy.frame0_path = log_dir / "frame0.jsonl"        # 12-19: item 3(a), one line per episode
    address, family = endpoint(socket)
    if family == "AF_UNIX" and os.path.exists(address):
        os.unlink(address)
    rows = []
    with Listener(address, family=family, authkey=key) as listener:
        print(f"[robomme-policy] {time.strftime('%F %T')} listening on {socket}", flush=True)
        if accept_timeout:
            import threading

            def _watchdog():
                time.sleep(accept_timeout)
                if not rows and not getattr(policy, "_connected", False):
                    print(f"[robomme-policy] {time.strftime('%F %T')} no RoboMME client connected within "
                          f"{accept_timeout:.0f} s: is the resident container (robomme_daemon.py) up? exit 4", flush=True)
                    os._exit(4)
            threading.Thread(target=_watchdog, daemon=True).start()
        with listener.accept() as conn:
            policy._connected = True
            print(f"[robomme-policy] {time.strftime('%F %T')} client connected", flush=True)
            while True:
                header, payload = unpack(conn.recv_bytes())
                cmd = header.get("cmd")
                try:
                    if cmd == "reset":
                        policy.reset(header["task"], int(header["episode"]), header["goal"])
                        # 12-19 Y0 (data.shown=keep): the client sends the conditioning demonstration's frames first
                        shown = getattr(getattr(getattr(policy, "cfg", None), "data", None), "shown", "")
                        reply = {"ok": True, "demo": "keep" if shown == "keep" else "skip"}
                    elif cmd == "decide":
                        t0 = time.monotonic()
                        acts = policy.decide(split_images(header["frames"], payload))
                        dec.write(json.dumps({"task": policy.task, "episode": policy.episode, **policy.last,
                                              "seconds": round(time.monotonic() - t0, 3), "actions": acts}) + "\n")
                        dec.flush()
                        reply = {"ok": True, "actions": acts}
                    elif cmd == "job":
                        src = Path(__file__).resolve().parents[3] / "scripts/robomme/robomme_client.py"
                        reply = {"ok": True, "job": job, "client_py": src.read_text() if job else ""}
                    elif cmd == "result":
                        rows.append(dict(header["row"]))
                        with (log_dir / "episodes.jsonl").open("a") as f:
                            f.write(json.dumps(header["row"]) + "\n")
                        r = header["row"]
                        print(f"[robomme-policy] {time.strftime('%F %T')} {r.get('task')} episode {r.get('episode')}: "
                              f"{r.get('status')} after {r.get('steps')} steps ({r.get('seconds')} s)", flush=True)
                        reply = {"ok": True}
                    elif cmd == "close":
                        if job is not None:
                            sm = summary_of(rows, job)
                            (log_dir / "SUMMARY.json").write_text(json.dumps(sm, indent=1) + "\n")
                            print(f"[robomme-policy] SUMMARY {json.dumps(sm)}", flush=True)
                        conn.send_bytes(pack({"ok": True}))
                        print(f"[robomme-policy] {time.strftime('%F %T')} close", flush=True)
                        return 0
                    else:
                        reply = {"ok": False, "error": f"unknown cmd {cmd!r}"}
                except Exception as e:                                      # noqa: BLE001 (reported to the client)
                    import traceback
                    traceback.print_exc()
                    reply = {"ok": False, "error": f"{type(e).__name__}: {e}"[:500]}
                conn.send_bytes(pack(reply))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--root", default="/workspace/FastWAM-memory2/outputs/robomme/dense_robomme_v1")
    ap.add_argument("--socket", required=True, help="an AF_UNIX path, or host:port (TCP)")
    ap.add_argument("--key-file", default="", help="default: the key in $MWAM_RPC_KEY")
    ap.add_argument("--execute", type=int, default=8)
    ap.add_argument("--steps", type=int, default=0)
    ap.add_argument("--log", required=True)
    ap.add_argument("--job", default="", help="12-01: JSON job spec handed to a resident client ({task, dataset, "
                    "episodes (list or null = all), max_steps, label})")
    ap.add_argument("--accept-timeout", type=float, default=0, help="12-01: exit 4 if no client connects within S s")
    a = ap.parse_args()
    job = json.loads(a.job) if a.job else None
    # 12-23 19:0x (Opus): MWAM_GPU_RESERVE_MIB=N reserves N MiB on the GPU before anything is loaded (allocated and freed
    # at once, so it stays in PyTorch's cache and the model and activations are carved out of it): another user's job
    # cannot land on our GPU while the model loads (A40 12-23). Memory only; unset or 0 -> exactly as before.
    reserve = int(os.environ.get("MWAM_GPU_RESERVE_MIB", "0") or 0)
    if reserve > 0 and torch.cuda.is_available():
        try:
            blk = torch.empty(reserve << 20, dtype=torch.uint8, device="cuda")
            del blk
            print(f"[robomme-policy] reserved {reserve} MiB on the GPU before loading", flush=True)
        except RuntimeError as e:   # torch.cuda.OutOfMemoryError is a RuntimeError
            print(f"[robomme-policy] could not reserve {reserve} MiB ({type(e).__name__}); loading without it", flush=True)
    policy = RoboMMEPolicy(a.checkpoint, a.root, "cuda", a.steps, a.execute)
    print(f"[robomme-policy] {a.checkpoint}: history {policy.rule.variant}, action dim {policy.action_dim}, "
          f"steps {policy.steps}, execute {policy.execute}, norm {policy.norm.sha[:16]}, "
          f"inference seed {policy.infer_seed}, noise salt {policy.salt!r}", flush=True)
    key = Path(a.key_file).read_bytes().strip() if a.key_file else os.environ.get("MWAM_RPC_KEY", "").encode()
    if not key:
        raise SystemExit("no key (--key-file or MWAM_RPC_KEY)")
    return serve(policy, a.socket, key, Path(a.log), job=job, accept_timeout=a.accept_timeout)


if __name__ == "__main__":
    raise SystemExit(main())
