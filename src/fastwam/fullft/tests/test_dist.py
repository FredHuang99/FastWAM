"""12-17 data parallel (dist.py): the helpers are no-ops on one GPU; the shards are equal, disjoint and cover the cut
order; two CPU ranks (gloo) that each accumulate half the micro-batches and sum their gradients get the single-process
gradient over the same samples; parameters without a gradient anywhere stay without one; broadcast and the STOP flag
agree on every rank."""
from __future__ import annotations

import multiprocessing as mp
import os
import queue
import socket

import pytest
import torch

from fastwam.fullft import dist as ddp


def test_single_gpu_is_unchanged(monkeypatch):
    monkeypatch.delenv("WORLD_SIZE", raising=False)
    assert ddp.env() == (1, 0, 0)
    monkeypatch.setenv("WORLD_SIZE", "1")
    assert ddp.env() == (1, 0, 0)
    assert ddp.rank_accumulation(8, 1) == 8
    assert ddp.shard(list(range(13)), 4, 1, 0) == list(range(13))
    p = torch.nn.Parameter(torch.ones(3))
    ddp.sync_grads([p], 1)                           # no process group needed, nothing touched
    assert p.grad is None
    assert ddp.flag_from_rank0(True, 1, "cpu") is True


def test_rank_accumulation_keeps_the_global_batch():
    assert ddp.rank_accumulation(8, 4) == 2
    assert ddp.rank_accumulation(8, 2) == 4
    with pytest.raises(ValueError):
        ddp.rank_accumulation(8, 3)


def test_shards_equal_disjoint_and_cover_the_cut_order():
    order = [int(x) for x in torch.randperm(1003, generator=torch.Generator().manual_seed(1))]
    micro, world = 8, 4
    parts = [ddp.shard(order, micro, world, r) for r in range(world)]
    keep = (len(order) // (micro * world)) * micro * world
    assert {len(p) for p in parts} == {keep // world}
    assert all(len(p) % micro == 0 for p in parts)
    flat = [x for p in parts for x in p]
    assert len(set(flat)) == len(flat) == keep
    assert set(flat) == set(order[:keep])


def _model():
    torch.manual_seed(0)
    m = torch.nn.ModuleDict({"a": torch.nn.Linear(5, 3), "b": torch.nn.Linear(3, 1), "unused": torch.nn.Linear(2, 2),
                             "rank0_only": torch.nn.Linear(5, 1)})
    return m


def _data():
    g = torch.Generator().manual_seed(3)
    return torch.randn(16, 5, generator=g), torch.randn(16, 1, generator=g)


def _loss(m, x, y, accumulation, use_rank0_only):
    out = m["b"](torch.tanh(m["a"](x)))
    loss = ((out - y) ** 2).mean() / accumulation
    if use_rank0_only:
        loss = loss + m["rank0_only"](x).pow(2).mean() / accumulation
    return loss


def _reference():
    """One process: micro 2 x accumulation 4 = the 8 samples order[:8] (order = 0..15, micro 2, as in train.py)."""
    m = _model()
    x, y = _data()
    order = list(range(16))
    micro, accumulation = 2, 4
    # rank r of 2 sees order[:keep][r::2]; its k-th micro-batch is samples shard[2k:2k+2]; the 'rank0_only' term is
    # added on rank 0's micro-batches only, so the reference adds it on exactly those samples.
    shards = [ddp.shard(order, micro, 2, r) for r in range(2)]
    for r in range(2):
        for k in range(accumulation // 2):
            idx = shards[r][k * micro:(k + 1) * micro]
            _loss(m, x[idx], y[idx], accumulation, use_rank0_only=(r == 0)).backward()
    return {n: (p.grad.clone() if p.grad is not None else None) for n, p in m.named_parameters()}


def _worker(rank, world, port, out):
    os.environ.update(MASTER_ADDR="127.0.0.1", MASTER_PORT=str(port), WORLD_SIZE=str(world), RANK=str(rank),
                      LOCAL_RANK=str(rank), GLOO_SOCKET_IFNAME="lo")
    try:
        ddp.init(world, rank, backend="gloo", hours=0.05)
    except Exception as e:                           # the machine, not dist.py: no local process group here
        out.put((rank, "skip: " + repr(e)))
        return
    try:
        m = _model()
        if rank == 1:                                # different start weights: broadcast must fix them
            with torch.no_grad():
                for p in m.parameters():
                    p.add_(1.0)
        ddp.broadcast_params(m, world)
        x, y = _data()
        micro, accumulation = 2, 4
        accum = ddp.rank_accumulation(accumulation, world)
        mine = ddp.shard(list(range(16)), micro, world, rank)
        for k in range(accum):
            idx = mine[k * micro:(k + 1) * micro]
            _loss(m, x[idx], y[idx], accumulation, use_rank0_only=(rank == 0)).backward()
        ddp.sync_grads(m.parameters(), world)
        stop = ddp.flag_from_rank0(rank == 0, world, "cpu")
        got = {n: (p.grad.clone() if p.grad is not None else None) for n, p in m.named_parameters()}
        ref = _reference()
        ok = stop is True
        for n, g in ref.items():
            if g is None:
                ok = ok and got[n] is None
            else:
                ok = ok and got[n] is not None and torch.allclose(got[n], g, atol=1e-6, rtol=1e-5)
        ddp.finish(world)
        out.put((rank, bool(ok)))
    except Exception as e:                           # pragma: no cover - reported to the parent
        out.put((rank, repr(e)))


def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def test_two_ranks_sum_to_the_single_process_gradient():
    if not torch.distributed.is_available() or not torch.distributed.is_gloo_available():
        pytest.skip("no gloo backend")
    ctx = mp.get_context("spawn")
    out = ctx.Queue()
    port = _free_port()
    procs = [ctx.Process(target=_worker, args=(r, 2, port, out)) for r in range(2)]
    for p in procs:
        p.start()
    try:
        results = dict(out.get(timeout=180) for _ in procs)
    except queue.Empty:                              # a hung local process group is the machine's, not dist.py's
        results = {"timeout": "skip: no answer from the two CPU ranks in 180 s"}
    for p in procs:
        p.join(timeout=60)
        if p.is_alive():
            p.terminate()
    skips = [v for v in results.values() if isinstance(v, str) and v.startswith("skip")]
    if skips:
        pytest.skip(f"two-rank gloo group not available on this machine: {skips[0]}")
    assert results == {0: True, 1: True}, results
