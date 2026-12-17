"""12-17 (Opus; RoboMME decision v2, TaskPlan 17): data-parallel training on one node, opt-in through torchrun.

Single-GPU runs are unchanged: with no WORLD_SIZE in the environment (or WORLD_SIZE=1) every helper here is a no-op and
train.py takes exactly its old path.

Under torchrun (WORLD_SIZE = N > 1) the run keeps its single-GPU hyperparameters:
- the same samples per update: each rank runs accumulation / N micro-batches of the same micro size (accumulation must
  be a multiple of N), so micro x accumulation (64 by default) stays the global batch, the update count, the LR
  schedule and the export epochs are those of the single-GPU run;
- the same data order: every rank draws the same permutation (it is seeded by the run seed and the epoch), cuts it to a
  multiple of micro x N and takes every N-th sample starting at its rank, so the ranks see disjoint samples and the
  same number of micro-batches (no rank ever waits on a collective the others skip); the resume position counts
  global samples, as before;
- the same gradient: the objective still divides each micro-batch loss by the GLOBAL accumulation, and the gradients
  are summed over the ranks (not averaged) before clipping, so the update equals the single-GPU update over the same
  64 samples up to float summation order (tests/test_dist.py checks this with two CPU ranks);
- identical weights on every rank: the same seed before the model is built, the weights broadcast from rank 0 after
  building and resuming, and identical summed gradients afterwards; the training noise is then reseeded per rank so
  the ranks do not draw the same diffusion noise for different samples.
Rank 0 alone logs to stdout, evaluates, exports, saves resume.pt and writes SUMMARY.json; the others wait at the next
collective. The STOP file is read by rank 0 and broadcast, so all ranks stop at the same update.
"""
from __future__ import annotations

import os
from datetime import timedelta
from typing import Iterable, List, Sequence, Tuple

import torch
import torch.distributed as dist


def env() -> Tuple[int, int, int]:
    """(world size, rank, local rank) from torchrun's environment; (1, 0, 0) without it."""
    world = int(os.environ.get("WORLD_SIZE", "1") or 1)
    if world <= 1:
        return 1, 0, 0
    return world, int(os.environ.get("RANK", "0")), int(os.environ.get("LOCAL_RANK", "0"))


def init(world: int, local_rank: int, backend: str = "nccl", hours: float = 3.0) -> None:
    """Join the process group (long timeout: rank 0 alone saves resume.pt, about 72 GB, and evaluates)."""
    if world <= 1 or dist.is_initialized():
        return
    if backend == "nccl":
        torch.cuda.set_device(local_rank)
    dist.init_process_group(backend=backend, timeout=timedelta(hours=hours))


def finish(world: int) -> None:
    if world > 1 and dist.is_initialized():
        dist.barrier()
        dist.destroy_process_group()


def rank_accumulation(accumulation: int, world: int) -> int:
    """Micro-batches per rank per update that keep the global batch: accumulation / world."""
    if world <= 1:
        return accumulation
    if accumulation % world:
        raise ValueError(f"schedule.accumulation {accumulation} is not a multiple of the {world} GPUs: the global "
                         "batch (micro x accumulation) would change; set accumulation to a multiple of the GPU count")
    return accumulation // world


def shard(order: Sequence[int], micro: int, world: int, rank: int) -> List[int]:
    """This rank's samples of the remaining epoch order: cut to a multiple of micro x world, then every world-th
    sample from the rank's offset. All ranks get the same length (a multiple of micro), disjoint samples, and together
    exactly the cut order."""
    order = list(order)
    if world <= 1:
        return order
    keep = (len(order) // (micro * world)) * micro * world
    return order[:keep][rank::world]


def sync_grads(params: Iterable[torch.nn.Parameter], world: int) -> None:
    """Sum the gradients over the ranks, in place. A parameter with no gradient on any rank keeps none (as on one GPU:
    AdamW then leaves it alone); one with a gradient on some ranks only gets zeros on the others before the sum (every
    rank must enter the same collectives in the same order)."""
    if world <= 1:
        return
    params = [p for p in params if p.requires_grad]
    if not params:
        return
    has = torch.tensor([0 if p.grad is None else 1 for p in params], dtype=torch.int32, device=params[0].device)
    dist.all_reduce(has, op=dist.ReduceOp.MAX)
    work = []
    for p, h in zip(params, has.tolist()):
        if not h:
            continue
        if p.grad is None:
            p.grad = torch.zeros_like(p)
        work.append(dist.all_reduce(p.grad, op=dist.ReduceOp.SUM, async_op=True))
    for w in work:
        w.wait()


def broadcast_params(module: torch.nn.Module, world: int) -> None:
    """Rank 0's parameters and buffers to every rank (after building and resuming)."""
    if world <= 1:
        return
    with torch.no_grad():
        for t in list(module.parameters()) + list(module.buffers()):
            dist.broadcast(t.data, src=0)


def flag_from_rank0(value: bool, world: int, device) -> bool:
    """A yes / no decided on rank 0 (the STOP file), the same on every rank."""
    if world <= 1:
        return bool(value)
    t = torch.tensor([1 if value else 0], device=device, dtype=torch.int32)
    dist.broadcast(t, src=0)
    return bool(t.item())


def barrier(world: int) -> None:
    if world > 1:
        dist.barrier()
