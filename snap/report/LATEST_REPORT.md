# pool5 report 2026-12-06 00:13:47 (6e4b37a15066)

```
== pool5 2026-12-06 00:13:47 on 6e4b37a15066: dispatcher pid 828112 ALIVE (last beat 2026-12-06 00:13:38); allowed GPUs [0, 1]; lanes ['loop', 'train', 'extra', 'gpu0', 'cpu']; nothing new starts after 01-05 23:59; at most 2 GPUs of ours at once
   GPU 0:  15099/40960 MiB,  11% busy  -> A100-v23-j9e10-put-s1
   GPU 1:  21874/40960 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 2:  19830/40960 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)   (not allowed)
   GPU 3:     11/40960 MiB,   0% busy  -> empty   (not allowed)
   queue5 lane processes: cpu:stopped extra:stopped gpu0:stopped loop:stopped train:stopped
   tasks: 398 done, 1 running, 5207 pending, 237 on hold

RUNNING
  A100-v23-j9e10-put-s1 closed_loop GPU 0  attempt 1  since 12-06 00:10  [pool]  0/10 episodes  ETA ?    last write 0 min ago

QUEUE (pool lanes, in start order)
  A100-C36FB-ref-s0  closed_loop on hold
  A100-C36FB-ref-s1  closed_loop on hold
  A100-C36FB-ow-s2   closed_loop on hold
  A100-C36FB-ref-s2  closed_loop on hold
  A100-C36FB-ow-s3   closed_loop on hold
  A100-C36FB-ref-s3  closed_loop on hold
  A100-C36FB-ow-s4   closed_loop on hold
  A100-C36FB-ref-s4  closed_loop on hold
  A100-C36FB-ow-s5   closed_loop on hold
  A100-C36FB-ref-s5  closed_loop on hold
  A100-C36FB-ow-s6   closed_loop on hold
  A100-C36FB-ref-s6  closed_loop on hold
  A100-C36FB-ow-s7   closed_loop on hold
  A100-C36FB-ref-s7  closed_loop on hold
  A100-C36FB-ow-s8   closed_loop on hold
  A100-C36FB-ref-s8  closed_loop on hold
  A100-C36FB-ow-s9   closed_loop on hold
  A100-C36FB-ref-s9  closed_loop on hold
  A100-C36FB-verdict shell       on hold
  A100-C36FB-gate-r2 shell       on hold
  A100-C36FB-ow-r2-s0 closed_loop on hold
  A100-C36FB-ref-r2-s0 closed_loop on hold
  A100-C36FB-ow-r2-s1 closed_loop on hold
  A100-C36FB-ref-r2-s1 closed_loop on hold
  A100-C36FB-ow-r2-s2 closed_loop on hold
  A100-C36FB-ref-r2-s2 closed_loop on hold
  A100-C36FB-ow-r2-s3 closed_loop on hold
  A100-C36FB-ref-r2-s3 closed_loop on hold
  A100-C36FB-ow-r2-s4 closed_loop on hold
  A100-C36FB-ref-r2-s4 closed_loop on hold
  A100-C36FB-ow-r2-s5 closed_loop on hold
  A100-C36FB-ref-r2-s5 closed_loop on hold
  A100-C36FB-ow-r2-s6 closed_loop on hold
  A100-C36FB-ref-r2-s6 closed_loop on hold
  A100-C36FB-ow-r2-s7 closed_loop on hold
  A100-C36FB-ref-r2-s7 closed_loop on hold
  A100-C36FB-ow-r2-s8 closed_loop on hold
  A100-C36FB-ref-r2-s8 closed_loop on hold
  A100-C36FB-ow-r2-s9 closed_loop on hold
  A100-C36FB-ref-r2-s9 closed_loop on hold
  A100-C36FB-verdict-r2 shell       on hold
  AL4a-e10b-swap-s0  closed_loop on hold
  AL4a-e10b-swap-s1  closed_loop on hold
  A100-v23-j9e10-put-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-put-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swap-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-swapT-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rearr-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-cover-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-batt-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-obs-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-press-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s0 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s1 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s2 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s3 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s4 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s5 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s6 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s7 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s8 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-v23-j9e10-rank-s9 closed_loop no empty allowed GPU (allowed [0, 1])
  A100-V23-j9e10-desc shell       after A100-v23-j9e10-put-s1, A100-v23-j9e10-put-s2, A100-v23-j9e10-put-s3, A100-v23-j9e10-put-s4, A100-v23-j9e10-put-s5, A100-v23-j9e10-put-s6, A100-v23-j9e10-put-s7, A100-v23-j9e10-put-s8, A100-v23-j9e10-put-s9, A100-v23-j9e10-swap-s0, A100-v23-j9e10-swap-s1, A100-v23-j9e10-swap-s2, A100-v23-j9e10-swap-s3, A100-v23-j9e10-swap-s4, A100-v23-j9e10-swap-s5, A100-v23-j9e10-swap-s6, A100-v23-j9e10-swap-s7, A100-v23-j9e10-swap-s8, A100-v23-j9e10-swap-s9, A100-v23-j9e10-swapT-s0, A100-v23-j9e10-swapT-s1, A100-v23-j9e10-swapT-s2, A100-v23-j9e10-swapT-s3, A100-v23-j9e10-swapT-s4, A100-v23-j9e10-swapT-s5, A100-v23-j9e10-swapT-s6, A100-v23-j9e10-swapT-s7, A100-v23-j9e10-swapT-s8, A100-v23-j9e10-swapT-s9, A100-v23-j9e10-rearr-s0, A100-v23-j9e10-rearr-s1, A100-v23-j9e10-rearr-s2, A100-v23-j9e10-rearr-s3, A100-v23-j9e10-rearr-s4, A100-v23-j9e10-rearr-s5, A100-v23-j9e10-rearr-s6, A100-v23-j9e10-rearr-s7, A100-v23-j9e10-rearr-s8, A100-v23-j9e10-rearr-s9, A100-v23-j9e10-cover-s0, A100-v23-j9e10-cover-s1, A100-v23-j9e10-cover-s2, A100-v23-j9e10-cover-s3, A100-v23-j9e10-cover-s4, A100-v23-j9e10-cover-s5, A100-v23-j9e10-cover-s6, A100-v23-j9e10-cover-s7, A100-v23-j9e10-cover-s8, A100-v23-j9e10-cover-s9, A100-v23-j9e10-batt-s0, A100-v23-j9e10-batt-s1, A100-v23-j9e10-batt-s2, A100-v23-j9e10-batt-s3, A100-v23-j9e10-batt-s4, A100-v23-j9e10-batt-s5, A100-v23-j9e10-batt-s6, A100-v23-j9e10-batt-s7, A100-v23-j9e10-batt-s8, A100-v23-j9e10-batt-s9, A100-v23-j9e10-obs-s0, A100-v23-j9e10-obs-s1, A100-v23-j9e10-obs-s2, A100-v23-j9e10-obs-s3, A100-v23-j9e10-obs-s4, A100-v23-j9e10-obs-s5, A100-v23-j9e10-obs-s6, A100-v23-j9e10-obs-s7, A100-v23-j9e10-obs-s8, A100-v23-j9e10-obs-s9, A100-v23-j9e10-press-s0, A100-v23-j9e10-press-s1, A100-v23-j9e10-press-s2, A100-v23-j9e10-press-s3, A100-v23-j9e10-press-s4, A100-v23-j9e10-press-s5, A100-v23-j9e10-press-s6, A100-v23-j9e10-press-s7, A100-v23-j9e10-press-s8, A100-v23-j9e10-press-s9, A100-v23-j9e10-rank-s0, A100-v23-j9e10-rank-s1, A100-v23-j9e10-rank-s2, A100-v23-j9e10-rank-s3, A100-v23-j9e10-rank-s4, A100-v23-j9e10-rank-s5, A100-v23-j9e10-rank-s6, A100-v23-j9e10-rank-s7, A100-v23-j9e10-rank-s8, A100-v23-j9e10-rank-s9

FAILURES SEEN (latest per task)
  T2                 attempt 2: rc=1: non-zero exit  -> now done PASS
  PB-events2         attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-parity          attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-parity2         attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-plan            attempt 3: rc=2: non-zero exit  -> now done PASS
  PB-s1-A            attempt 2: rc=1: non-zero exit  -> now done PASS
  ADDx-a100-e30-swap-s4 attempt 3: 5 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  ADDx-a100-e30-swap-s5 attempt 2: 5 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  ADDx-a100-e30-swap-s6 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  ADDx-a100-e30-swap-s7 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A100-v23-j9e10-prep-put attempt 3: rc=1: non-zero exit  -> now done ERROR
  A100-v23-j9e10-prep-swap attempt 3: rc=1: non-zero exit  -> now done ERROR

LATEST VERDICTS
  12-05 20:40  A100-v23-j9e10-smoke-swapT PASS          swap_T/on n=1  prog=0.00
  12-05 20:53  A100-v23-j9e10-smoke-rearr PASS          rearrange_blocks/on n=1  prog=0.00
  12-05 21:17  A100-v23-j9e10-smoke-cover PASS          cover_blocks/on n=1  prog=0.00
  12-05 21:34  A100-v23-j9e10-smoke-batt PASS          battery_try/on n=1  prog=0.00
  12-05 21:42  A100-v23-j9e10-smoke-obs PASS          observe_and_pickup/on n=1  prog=0.00
  12-05 22:07  A100-v23-j9e10-smoke-press PASS          press_button/on n=1 pressed=1 n1_correct=0 n2_correct=0 confirmed=1 count_correct=0 success=0 prog=0.20
  12-05 23:04  A100-v23-j9e10-smoke-rank PASS          blocks_ranking_try/on n=1  prog=0.00
  12-06 00:08  A100-v23-j9e10-put-s0 DONE          put_back_block/on n=10 lifted=10 centre=10 pressed=10 stage1=10 regrasp=10 returned=10 success=10 prog=1.00
```

## A100-fetch-joint9-e10 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-fetch-joint9-e10.log):
```
[fetch] 2026-12-05 10:37:41 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:42:42 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:47:44 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:52:45 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:57:47 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:02:48 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:07:50 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:12:52 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:17:53 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:22:54 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:27:56 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:32:58 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:37:59 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:43:01 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:48:02 waiting for exports/joint9_e10 on the relay
[fetch] disk before: /dev/nvme1n1p1  7.0T  6.1T  509G  93% /migration
[fetch] 2026-12-05 11:53:04 fetching joint9_e10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/joint9_e10/export_e10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt (12042811141 bytes)
[relay] get hhyfred/memwam-fullft/exports/joint9_e10/export_e10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt.sha256 (80 bytes)
export_e10.pt: OK
total 11760576
drwxr-xr-x 2 root root        4096 Dec  5 12:10 .
drwxr-xr-x 8 root root        4096 Dec  5 11:53 ..
-rw-r--r-- 1 root root 12042811141 Dec  5 12:10 export_e10.pt
-rw-r--r-- 1 root root          80 Dec  5 12:10 export_e10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-fetch-joint9-e10.log):
```

[pool] 2026-12-04 17:55:26 exec A100-fetch-joint9-e10 GPU None 
[pool] 2026-12-04 17:55:36 A100-fetch-joint9-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-fetch-joint9-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-fetch-joint9-e10.md
[queue5] 2026-12-05 20:11:07 A100-fetch-joint9-e10: PASS  rc=0
```

## A100-v23-j9e10-smoke-put (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-put.log):
```
[queue5] 2026-12-05 20:11:14 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt --label joint9_e10_smoke --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_put_back_block --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke --tasks put_back_block --execute 8 --limit 1
[dense] WARNING runtime packages differ from the dense preparation receipt (cache is read, not re-encoded): {"python": {"recorded": "3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0]", "actual": "3.12.3 (main, Nov  6 2024, 18:32:19) [GCC 13.2.0]"}, "packages.numpy": {"recorded": "2.1.0", "actual": "1.26.4"}, "packages.torch": {"recorded": "2.10.0a0+b558c986e8.nv25.11", "actual": "2.6.0a0+df5bbc09d1.nv24.12"}, "packages.torchvision": {"recorded": "0.25.0a0+7a13ad0f", "actual": "0.20.0a0"}}
[closed-loop] 2026-12-05 12:13:08 1 scenes x modes ['on'] -> labels {'on': 'joint9_e10_smoke'}; checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt; T5 on CPU; max_targets=official
[closed-loop] WARNING dense config was recorded for sm9.0; this GPU is sm8.0: TORCH_EXTENSIONS_DIR -> /workspace/FastWAM/outputs/fused_environment_memory_v2_sm80/torch_extensions (give --extensions-dir to reuse built kernels)
[closed-loop] 2026-12-05 12:13:08 start joint9_e10_smoke/on put_back_block seed=4300000 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/joint9_e10_smoke/on/put_back_block/seed_4300000
[fullft] text from the training cache (put_back_block/episode_0000000, 50 episodes share it; fingerprint eb57baab5d5c)
/restore-tmp/dense_joint_v1/data_path.py:16: UserWarning: The given NumPy array is not writable, and PyTorch does not support non-writable tensors. This means writing to this tensor will result in undefined behavior. You may want to copy the array to protect its data or make it writable before converting it to a tensor. This type of warning will be suppressed for the rest of this program. (Triggered internally at /opt/pytorch/pytorch/torch/csrc/utils/tensor_numpy.cpp:206.)
  return torch.stack([TF.resize(torch.from_numpy(np.ascontiguousarray(a)).permute(2,0,1).float()/255.,
[decide] 2026-12-05 12:14:23 joint9_e10_smoke/on put_back_block seed=4300000 frame=0/500 hist=0 policy=1.1s elapsed=9s
[decide] 2026-12-05 12:14:46 joint9_e10_smoke/on put_back_block seed=4300000 frame=32/500 hist=2 policy=0.6s elapsed=31s
[decide] 2026-12-05 12:15:11 joint9_e10_smoke/on put_back_block seed=4300000 frame=64/500 hist=3 policy=0.6s elapsed=56s
[decide] 2026-12-05 12:15:36 joint9_e10_smoke/on put_back_block seed=4300000 frame=96/500 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-05 12:15:59 joint9_e10_smoke/on put_back_block seed=4300000 frame=128/500 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-05 12:16:23 joint9_e10_smoke/on put_back_block seed=4300000 frame=160/500 hist=3 policy=0.6s elapsed=128s
[decide] 2026-12-05 12:16:48 joint9_e10_smoke/on put_back_block seed=4300000 frame=192/500 hist=3 policy=0.6s elapsed=153s
[decide] 2026-12-05 12:17:14 joint9_e10_smoke/on put_back_block seed=4300000 frame=224/500 hist=3 policy=0.6s elapsed=179s
[decide] 2026-12-05 12:17:38 joint9_e10_smoke/on put_back_block seed=4300000 frame=256/500 hist=3 policy=0.6s elapsed=204s
[decide] 2026-12-05 12:18:04 joint9_e10_smoke/on put_back_block seed=4300000 frame=288/500 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 12:18:29 joint9_e10_smoke/on put_back_block seed=4300000 frame=320/500 hist=3 policy=0.6s elapsed=254s
[closed-loop] 2026-12-05 12:18:45 done  joint9_e10_smoke/on put_back_block seed=4300000 success=True targets=337/500 reward=1.0 lift=0.12570393085479736  337s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7

[summary] 1 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-put.log):
```

[pool] 2026-12-05 20:11:04 exec A100-v23-j9e10-smoke-put GPU 0 
[pool] 2026-12-05 20:11:14 A100-v23-j9e10-smoke-put: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-put.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-put.md
[queue5] 2026-12-05 20:18:58 A100-v23-j9e10-smoke-put: PASS  put_back_block/on n=1 lifted=1 centre=1 pressed=1 stage1=1 regrasp=1 returned=1 success=1 prog=1.00
```

## A100-v23-j9e10-smoke-swap (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-swap.log):
```
[decide] 2026-12-05 12:24:30 joint9_e10_smoke/on swap_blocks seed=4300000 frame=64/1000 hist=3 policy=0.6s elapsed=58s
[decide] 2026-12-05 12:24:56 joint9_e10_smoke/on swap_blocks seed=4300000 frame=96/1000 hist=3 policy=0.6s elapsed=84s
[decide] 2026-12-05 12:25:22 joint9_e10_smoke/on swap_blocks seed=4300000 frame=128/1000 hist=3 policy=0.6s elapsed=111s
[decide] 2026-12-05 12:25:47 joint9_e10_smoke/on swap_blocks seed=4300000 frame=160/1000 hist=3 policy=0.6s elapsed=136s
[decide] 2026-12-05 12:26:09 joint9_e10_smoke/on swap_blocks seed=4300000 frame=192/1000 hist=3 policy=0.6s elapsed=157s
[decide] 2026-12-05 12:26:33 joint9_e10_smoke/on swap_blocks seed=4300000 frame=224/1000 hist=3 policy=0.7s elapsed=181s
[decide] 2026-12-05 12:27:00 joint9_e10_smoke/on swap_blocks seed=4300000 frame=256/1000 hist=3 policy=0.7s elapsed=208s
[decide] 2026-12-05 12:27:27 joint9_e10_smoke/on swap_blocks seed=4300000 frame=288/1000 hist=3 policy=0.6s elapsed=235s
[decide] 2026-12-05 12:27:52 joint9_e10_smoke/on swap_blocks seed=4300000 frame=320/1000 hist=3 policy=0.6s elapsed=260s
[decide] 2026-12-05 12:28:17 joint9_e10_smoke/on swap_blocks seed=4300000 frame=352/1000 hist=3 policy=0.6s elapsed=285s
[decide] 2026-12-05 12:28:39 joint9_e10_smoke/on swap_blocks seed=4300000 frame=384/1000 hist=3 policy=0.6s elapsed=307s
[decide] 2026-12-05 12:29:03 joint9_e10_smoke/on swap_blocks seed=4300000 frame=416/1000 hist=3 policy=0.6s elapsed=331s
[decide] 2026-12-05 12:29:29 joint9_e10_smoke/on swap_blocks seed=4300000 frame=448/1000 hist=3 policy=0.6s elapsed=357s
[decide] 2026-12-05 12:29:54 joint9_e10_smoke/on swap_blocks seed=4300000 frame=480/1000 hist=3 policy=0.7s elapsed=382s
[decide] 2026-12-05 12:30:18 joint9_e10_smoke/on swap_blocks seed=4300000 frame=512/1000 hist=3 policy=0.7s elapsed=406s
[decide] 2026-12-05 12:30:41 joint9_e10_smoke/on swap_blocks seed=4300000 frame=544/1000 hist=3 policy=0.6s elapsed=430s
[decide] 2026-12-05 12:31:06 joint9_e10_smoke/on swap_blocks seed=4300000 frame=576/1000 hist=3 policy=0.7s elapsed=454s
[decide] 2026-12-05 12:31:32 joint9_e10_smoke/on swap_blocks seed=4300000 frame=608/1000 hist=3 policy=0.7s elapsed=481s
[closed-loop] 2026-12-05 12:31:38 done  joint9_e10_smoke/on swap_blocks seed=4300000 success=True targets=611/1000 reward=1.0 lift=0.10232824087142944  554s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 2 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-swap.log):
```

[pool] 2026-12-05 20:20:28 exec A100-v23-j9e10-smoke-swap GPU 0 
[pool] 2026-12-05 20:20:38 A100-v23-j9e10-smoke-swap: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-swap.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-swap.md
[queue5] 2026-12-05 20:31:51 A100-v23-j9e10-smoke-swap: PASS  swap_blocks/on n=1 lifted=1 s1=1 s2=1 s3=1 pressed=1 success=1 prog=1.00
```

## A100-v23-j9e10-smoke-swapT (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-swapT.log):
```
[dense] WARNING runtime packages differ from the dense preparation receipt (cache is read, not re-encoded): {"python": {"recorded": "3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0]", "actual": "3.12.3 (main, Nov  6 2024, 18:32:19) [GCC 13.2.0]"}, "packages.numpy": {"recorded": "2.1.0", "actual": "1.26.4"}, "packages.torch": {"recorded": "2.10.0a0+b558c986e8.nv25.11", "actual": "2.6.0a0+df5bbc09d1.nv24.12"}, "packages.torchvision": {"recorded": "0.25.0a0+7a13ad0f", "actual": "0.20.0a0"}}
[closed-loop] 2026-12-05 12:35:06 1 scenes x modes ['on'] -> labels {'on': 'joint9_e10_smoke'}; checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt; T5 on CPU; max_targets=official
[closed-loop] WARNING dense config was recorded for sm9.0; this GPU is sm8.0: TORCH_EXTENSIONS_DIR -> /workspace/FastWAM/outputs/fused_environment_memory_v2_sm80/torch_extensions (give --extensions-dir to reuse built kernels)
[closed-loop] 2026-12-05 12:35:06 start joint9_e10_smoke/on swap_T seed=4300000 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/joint9_e10_smoke/on/swap_T/seed_4300000
[fullft] text from the training cache (swap_T/episode_0000000, 50 episodes share it; fingerprint 0e5f5bc1105d)
/restore-tmp/dense_joint_v1/data_path.py:16: UserWarning: The given NumPy array is not writable, and PyTorch does not support non-writable tensors. This means writing to this tensor will result in undefined behavior. You may want to copy the array to protect its data or make it writable before converting it to a tensor. This type of warning will be suppressed for the rest of this program. (Triggered internally at /opt/pytorch/pytorch/torch/csrc/utils/tensor_numpy.cpp:206.)
  return torch.stack([TF.resize(torch.from_numpy(np.ascontiguousarray(a)).permute(2,0,1).float()/255.,
[decide] 2026-12-05 12:36:12 joint9_e10_smoke/on swap_T seed=4300000 frame=0/600 hist=0 policy=0.9s elapsed=9s
[decide] 2026-12-05 12:36:37 joint9_e10_smoke/on swap_T seed=4300000 frame=32/600 hist=2 policy=0.7s elapsed=34s
[decide] 2026-12-05 12:37:08 joint9_e10_smoke/on swap_T seed=4300000 frame=64/600 hist=3 policy=0.6s elapsed=65s
[decide] 2026-12-05 12:37:38 joint9_e10_smoke/on swap_T seed=4300000 frame=96/600 hist=3 policy=0.7s elapsed=95s
[decide] 2026-12-05 12:38:03 joint9_e10_smoke/on swap_T seed=4300000 frame=128/600 hist=3 policy=0.7s elapsed=121s
[decide] 2026-12-05 12:38:30 joint9_e10_smoke/on swap_T seed=4300000 frame=160/600 hist=3 policy=0.7s elapsed=148s
[decide] 2026-12-05 12:38:57 joint9_e10_smoke/on swap_T seed=4300000 frame=192/600 hist=3 policy=0.6s elapsed=175s
[decide] 2026-12-05 12:39:22 joint9_e10_smoke/on swap_T seed=4300000 frame=224/600 hist=3 policy=0.7s elapsed=199s
[decide] 2026-12-05 12:39:47 joint9_e10_smoke/on swap_T seed=4300000 frame=256/600 hist=3 policy=0.6s elapsed=224s
[decide] 2026-12-05 12:40:12 joint9_e10_smoke/on swap_T seed=4300000 frame=288/600 hist=3 policy=0.6s elapsed=250s
[closed-loop] 2026-12-05 12:40:16 done  joint9_e10_smoke/on swap_T seed=4300000 success=True targets=289/600 reward=1.0 lift=None  309s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 3 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-swapT.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 20:40:28 A100-v23-j9e10-smoke-swapT: PASS  swap_T/on n=1  prog=0.00
```

## A100-v23-j9e10-smoke-rearr (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-rearr.log):
```
[decide] 2026-12-05 12:47:17 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=192/700 hist=3 policy=0.7s elapsed=146s
[decide] 2026-12-05 12:47:39 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=224/700 hist=3 policy=0.7s elapsed=169s
[decide] 2026-12-05 12:48:01 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=256/700 hist=3 policy=0.6s elapsed=190s
[decide] 2026-12-05 12:48:23 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=288/700 hist=3 policy=0.7s elapsed=212s
[decide] 2026-12-05 12:48:46 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=320/700 hist=3 policy=0.6s elapsed=236s
[decide] 2026-12-05 12:49:11 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=352/700 hist=3 policy=0.7s elapsed=261s
[decide] 2026-12-05 12:49:35 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=384/700 hist=3 policy=0.7s elapsed=285s
[decide] 2026-12-05 12:50:00 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=416/700 hist=3 policy=0.6s elapsed=309s
[decide] 2026-12-05 12:50:22 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=448/700 hist=3 policy=0.6s elapsed=331s
[decide] 2026-12-05 12:50:44 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=480/700 hist=3 policy=0.6s elapsed=354s
[decide] 2026-12-05 12:51:09 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=512/700 hist=3 policy=0.6s elapsed=379s
[decide] 2026-12-05 12:51:34 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=544/700 hist=3 policy=0.7s elapsed=403s
[decide] 2026-12-05 12:51:58 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=576/700 hist=3 policy=0.7s elapsed=427s
[decide] 2026-12-05 12:52:21 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=608/700 hist=3 policy=0.7s elapsed=450s
[decide] 2026-12-05 12:52:43 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=640/700 hist=3 policy=0.7s elapsed=472s
[decide] 2026-12-05 12:53:07 joint9_e10_smoke/on rearrange_blocks seed=4300000 frame=672/700 hist=3 policy=0.7s elapsed=496s
[closed-loop] 2026-12-05 12:53:31 done  joint9_e10_smoke/on rearrange_blocks seed=4300000 success=False targets=700/700 reward=0.0 lift=0.12081015110015869  579s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 4 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-rearr.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:53:44 A100-v23-j9e10-smoke-rearr: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A100-v23-j9e10-smoke-cover (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-cover.log):
```
[decide] 2026-12-05 13:11:21 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1024/1500 hist=3 policy=0.7s elapsed=779s
[decide] 2026-12-05 13:11:45 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1056/1500 hist=3 policy=0.6s elapsed=803s
[decide] 2026-12-05 13:12:09 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1088/1500 hist=3 policy=0.6s elapsed=827s
[decide] 2026-12-05 13:12:34 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1120/1500 hist=3 policy=0.7s elapsed=851s
[decide] 2026-12-05 13:12:58 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1152/1500 hist=3 policy=0.7s elapsed=876s
[decide] 2026-12-05 13:13:22 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1184/1500 hist=3 policy=0.6s elapsed=899s
[decide] 2026-12-05 13:13:44 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1216/1500 hist=3 policy=0.7s elapsed=922s
[decide] 2026-12-05 13:14:09 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1248/1500 hist=3 policy=0.7s elapsed=947s
[decide] 2026-12-05 13:14:34 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1280/1500 hist=3 policy=0.7s elapsed=972s
[decide] 2026-12-05 13:14:59 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1312/1500 hist=3 policy=0.7s elapsed=996s
[decide] 2026-12-05 13:15:24 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1344/1500 hist=3 policy=0.6s elapsed=1021s
[decide] 2026-12-05 13:15:49 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1376/1500 hist=3 policy=0.7s elapsed=1047s
[decide] 2026-12-05 13:16:12 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1408/1500 hist=3 policy=0.6s elapsed=1069s
[decide] 2026-12-05 13:16:35 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1440/1500 hist=3 policy=0.7s elapsed=1093s
[decide] 2026-12-05 13:17:00 joint9_e10_smoke/on cover_blocks seed=4300000 frame=1472/1500 hist=3 policy=0.7s elapsed=1117s
[closed-loop] 2026-12-05 13:17:26 done  joint9_e10_smoke/on cover_blocks seed=4300000 success=False targets=1500/1500 reward=0.6 lift=None  1207s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     cover_blocks       1     0.00  [0.00,0.79]         -    0.60     1500        -        -        -    0.7
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 5 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-cover.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-05 21:17:40 A100-v23-j9e10-smoke-cover: PASS  cover_blocks/on n=1  prog=0.00
```

## A100-v23-j9e10-smoke-batt (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-batt.log):
```
[decide] 2026-12-05 13:29:23 joint9_e10_smoke/on battery_try seed=4300000 frame=576/1000 hist=3 policy=0.7s elapsed=462s
[decide] 2026-12-05 13:29:48 joint9_e10_smoke/on battery_try seed=4300000 frame=608/1000 hist=3 policy=0.7s elapsed=487s
[decide] 2026-12-05 13:30:13 joint9_e10_smoke/on battery_try seed=4300000 frame=640/1000 hist=3 policy=0.6s elapsed=513s
[decide] 2026-12-05 13:30:38 joint9_e10_smoke/on battery_try seed=4300000 frame=672/1000 hist=3 policy=0.6s elapsed=537s
[decide] 2026-12-05 13:31:00 joint9_e10_smoke/on battery_try seed=4300000 frame=704/1000 hist=3 policy=0.6s elapsed=560s
[decide] 2026-12-05 13:31:25 joint9_e10_smoke/on battery_try seed=4300000 frame=736/1000 hist=3 policy=0.7s elapsed=584s
[decide] 2026-12-05 13:31:50 joint9_e10_smoke/on battery_try seed=4300000 frame=768/1000 hist=3 policy=0.7s elapsed=610s
[decide] 2026-12-05 13:32:17 joint9_e10_smoke/on battery_try seed=4300000 frame=800/1000 hist=3 policy=0.7s elapsed=636s
[decide] 2026-12-05 13:32:42 joint9_e10_smoke/on battery_try seed=4300000 frame=832/1000 hist=3 policy=0.7s elapsed=661s
[decide] 2026-12-05 13:33:08 joint9_e10_smoke/on battery_try seed=4300000 frame=864/1000 hist=3 policy=0.6s elapsed=687s
[decide] 2026-12-05 13:33:30 joint9_e10_smoke/on battery_try seed=4300000 frame=896/1000 hist=3 policy=0.7s elapsed=710s
[decide] 2026-12-05 13:33:54 joint9_e10_smoke/on battery_try seed=4300000 frame=928/1000 hist=3 policy=0.7s elapsed=734s
[decide] 2026-12-05 13:34:20 joint9_e10_smoke/on battery_try seed=4300000 frame=960/1000 hist=3 policy=0.6s elapsed=760s
[decide] 2026-12-05 13:34:45 joint9_e10_smoke/on battery_try seed=4300000 frame=992/1000 hist=3 policy=0.6s elapsed=785s
[closed-loop] 2026-12-05 13:34:54 done  joint9_e10_smoke/on battery_try seed=4300000 success=False targets=1000/1000 reward=0.0 lift=None  849s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     battery_try        1     0.00  [0.00,0.79]         -    0.00     1000        -        -        -    0.7
joint9_e10_smoke/on     cover_blocks       1     0.00  [0.00,0.79]         -    0.60     1500        -        -        -    0.7
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 6 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-batt.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-05 21:35:07 A100-v23-j9e10-smoke-batt: PASS  battery_try/on n=1  prog=0.00
```

## A100-v23-j9e10-smoke-obs (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-obs.log):
```
[closed-loop] WARNING dense config was recorded for sm9.0; this GPU is sm8.0: TORCH_EXTENSIONS_DIR -> /workspace/FastWAM/outputs/fused_environment_memory_v2_sm80/torch_extensions (give --extensions-dir to reuse built kernels)
[closed-loop] 2026-12-05 13:38:07 start joint9_e10_smoke/on observe_and_pickup seed=4300000 target_limit=250 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/joint9_e10_smoke/on/observe_and_pickup/seed_4300000
[fullft] text from the training cache (observe_and_pickup/episode_0000000, 50 episodes share it; fingerprint 2579ac7058fe)
/restore-tmp/dense_joint_v1/data_path.py:16: UserWarning: The given NumPy array is not writable, and PyTorch does not support non-writable tensors. This means writing to this tensor will result in undefined behavior. You may want to copy the array to protect its data or make it writable before converting it to a tensor. This type of warning will be suppressed for the rest of this program. (Triggered internally at /opt/pytorch/pytorch/torch/csrc/utils/tensor_numpy.cpp:206.)
  return torch.stack([TF.resize(torch.from_numpy(np.ascontiguousarray(a)).permute(2,0,1).float()/255.,
[decide] 2026-12-05 13:39:14 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=0/250 hist=0 policy=0.9s elapsed=11s
[decide] 2026-12-05 13:39:39 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=32/250 hist=2 policy=0.7s elapsed=36s
[decide] 2026-12-05 13:40:05 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=64/250 hist=3 policy=0.7s elapsed=62s
[decide] 2026-12-05 13:40:32 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=96/250 hist=3 policy=0.7s elapsed=89s
[decide] 2026-12-05 13:40:59 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=128/250 hist=3 policy=0.7s elapsed=116s
[decide] 2026-12-05 13:41:28 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=160/250 hist=3 policy=0.7s elapsed=145s
[decide] 2026-12-05 13:41:57 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=192/250 hist=3 policy=0.7s elapsed=174s
[decide] 2026-12-05 13:42:26 joint9_e10_smoke/on observe_and_pickup seed=4300000 frame=224/250 hist=3 policy=0.7s elapsed=203s
[closed-loop] 2026-12-05 13:42:52 done  joint9_e10_smoke/on observe_and_pickup seed=4300000 success=False targets=250/250 reward=0.0 lift=None  285s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     battery_try        1     0.00  [0.00,0.79]         -    0.00     1000        -        -        -    0.7
joint9_e10_smoke/on     cover_blocks       1     0.00  [0.00,0.79]         -    0.60     1500        -        -        -    0.7
joint9_e10_smoke/on     observe_and_pickup   1     0.00  [0.00,0.79]         -    0.00      250        -        -        -    0.7
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 7 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-obs.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-05 21:43:04 A100-v23-j9e10-smoke-obs: PASS  observe_and_pickup/on n=1  prog=0.00
```

## A100-v23-j9e10-smoke-press (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-press.log):
```
[decide] 2026-12-05 14:02:23 joint9_e10_smoke/on press_button seed=4300000 frame=1120/1500 hist=3 policy=0.7s elapsed=914s
[decide] 2026-12-05 14:02:49 joint9_e10_smoke/on press_button seed=4300000 frame=1152/1500 hist=3 policy=0.8s elapsed=941s
[decide] 2026-12-05 14:03:15 joint9_e10_smoke/on press_button seed=4300000 frame=1184/1500 hist=3 policy=0.6s elapsed=967s
[decide] 2026-12-05 14:03:41 joint9_e10_smoke/on press_button seed=4300000 frame=1216/1500 hist=3 policy=0.7s elapsed=992s
[decide] 2026-12-05 14:04:05 joint9_e10_smoke/on press_button seed=4300000 frame=1248/1500 hist=3 policy=0.7s elapsed=1017s
[decide] 2026-12-05 14:04:28 joint9_e10_smoke/on press_button seed=4300000 frame=1280/1500 hist=3 policy=0.6s elapsed=1039s
[decide] 2026-12-05 14:04:52 joint9_e10_smoke/on press_button seed=4300000 frame=1312/1500 hist=3 policy=0.6s elapsed=1064s
[decide] 2026-12-05 14:05:18 joint9_e10_smoke/on press_button seed=4300000 frame=1344/1500 hist=3 policy=0.6s elapsed=1089s
[decide] 2026-12-05 14:05:43 joint9_e10_smoke/on press_button seed=4300000 frame=1376/1500 hist=3 policy=0.7s elapsed=1115s
[decide] 2026-12-05 14:06:08 joint9_e10_smoke/on press_button seed=4300000 frame=1408/1500 hist=3 policy=0.6s elapsed=1140s
[decide] 2026-12-05 14:06:34 joint9_e10_smoke/on press_button seed=4300000 frame=1440/1500 hist=3 policy=0.7s elapsed=1166s
[decide] 2026-12-05 14:07:00 joint9_e10_smoke/on press_button seed=4300000 frame=1472/1500 hist=3 policy=0.6s elapsed=1191s
[closed-loop] 2026-12-05 14:07:27 done  joint9_e10_smoke/on press_button seed=4300000 success=False targets=1500/1500 reward=0.0 lift=None  1274s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     battery_try        1     0.00  [0.00,0.79]         -    0.00     1000        -        -        -    0.7
joint9_e10_smoke/on     cover_blocks       1     0.00  [0.00,0.79]         -    0.60     1500        -        -        -    0.7
joint9_e10_smoke/on     observe_and_pickup   1     0.00  [0.00,0.79]         -    0.00      250        -        -        -    0.7
joint9_e10_smoke/on     press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.8
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 8 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-press.log):
```

[pool] 2026-12-05 21:44:21 exec A100-v23-j9e10-smoke-press GPU 0 
[pool] 2026-12-05 21:44:32 A100-v23-j9e10-smoke-press: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-press.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-press.md
[queue5] 2026-12-05 22:07:43 A100-v23-j9e10-smoke-press: PASS  press_button/on n=1 pressed=1 n1_correct=0 n2_correct=0 confirmed=1 count_correct=0 success=0 prog=0.20
```

## A100-v23-j9e10-smoke-rank (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-smoke-rank.log):
```
[decide] 2026-12-05 14:59:34 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3168/3500 hist=3 policy=0.9s elapsed=2761s
[decide] 2026-12-05 15:00:03 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3200/3500 hist=3 policy=0.9s elapsed=2791s
[decide] 2026-12-05 15:00:30 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3232/3500 hist=3 policy=0.9s elapsed=2818s
[decide] 2026-12-05 15:00:57 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3264/3500 hist=3 policy=0.9s elapsed=2844s
[decide] 2026-12-05 15:01:22 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3296/3500 hist=3 policy=0.9s elapsed=2869s
[decide] 2026-12-05 15:01:49 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3328/3500 hist=3 policy=1.0s elapsed=2896s
[decide] 2026-12-05 15:02:18 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3360/3500 hist=3 policy=0.9s elapsed=2925s
[decide] 2026-12-05 15:02:47 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3392/3500 hist=3 policy=0.8s elapsed=2954s
[decide] 2026-12-05 15:03:16 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3424/3500 hist=3 policy=0.9s elapsed=2983s
[decide] 2026-12-05 15:03:44 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3456/3500 hist=3 policy=1.0s elapsed=3011s
[decide] 2026-12-05 15:04:12 joint9_e10_smoke/on blocks_ranking_try seed=4300000 frame=3488/3500 hist=3 policy=0.9s elapsed=3040s
[closed-loop] 2026-12-05 15:04:32 done  joint9_e10_smoke/on blocks_ranking_try seed=4300000 success=False targets=3500/3500 reward=0.0 lift=0.10499703884124756  3135s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10_smoke/on     battery_try        1     0.00  [0.00,0.79]         -    0.00     1000        -        -        -    0.7
joint9_e10_smoke/on     blocks_ranking_try   1     0.00  [0.00,0.79]      1.00    0.00     3500        -        -        -    0.9
joint9_e10_smoke/on     cover_blocks       1     0.00  [0.00,0.79]         -    0.60     1500        -        -        -    0.7
joint9_e10_smoke/on     observe_and_pickup   1     0.00  [0.00,0.79]         -    0.00      250        -        -        -    0.7
joint9_e10_smoke/on     press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.8
joint9_e10_smoke/on     put_back_block     1     1.00  [0.21,1.00]      1.00    1.00      337        -        -        -    0.7
joint9_e10_smoke/on     rearrange_blocks   1     0.00  [0.00,0.79]      1.00    0.00      700        -        -        -    0.7
joint9_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.7
joint9_e10_smoke/on     swap_blocks        1     1.00  [0.21,1.00]      1.00    1.00      611        -        -        -    0.7

[summary] 9 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-smoke-rank.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 23:04:53 A100-v23-j9e10-smoke-rank: PASS  blocks_ranking_try/on n=1  prog=0.00
```

## A100-v23-j9e10-put-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s0.log):
```
[decide] 2026-12-05 15:59:28 joint9_e10/on put_back_block seed=4300080 frame=192/500 hist=3 policy=0.7s elapsed=153s
[decide] 2026-12-05 15:59:55 joint9_e10/on put_back_block seed=4300080 frame=224/500 hist=3 policy=0.7s elapsed=179s
[decide] 2026-12-05 16:00:20 joint9_e10/on put_back_block seed=4300080 frame=256/500 hist=3 policy=0.7s elapsed=205s
[decide] 2026-12-05 16:00:48 joint9_e10/on put_back_block seed=4300080 frame=288/500 hist=3 policy=0.8s elapsed=232s
[decide] 2026-12-05 16:01:14 joint9_e10/on put_back_block seed=4300080 frame=320/500 hist=3 policy=0.9s elapsed=258s
[closed-loop] 2026-12-05 16:01:35 done  joint9_e10/on put_back_block seed=4300080 success=True targets=341/500 reward=1.0 lift=0.12546861171722412  335s
[closed-loop] 2026-12-05 16:01:35 start joint9_e10/on put_back_block seed=4300090 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300090
[decide] 2026-12-05 16:03:01 joint9_e10/on put_back_block seed=4300090 frame=0/500 hist=0 policy=0.7s elapsed=10s
[decide] 2026-12-05 16:03:25 joint9_e10/on put_back_block seed=4300090 frame=32/500 hist=2 policy=0.9s elapsed=35s
[decide] 2026-12-05 16:03:51 joint9_e10/on put_back_block seed=4300090 frame=64/500 hist=3 policy=0.9s elapsed=60s
[decide] 2026-12-05 16:04:17 joint9_e10/on put_back_block seed=4300090 frame=96/500 hist=3 policy=0.9s elapsed=86s
[decide] 2026-12-05 16:04:42 joint9_e10/on put_back_block seed=4300090 frame=128/500 hist=3 policy=0.9s elapsed=112s
[decide] 2026-12-05 16:05:08 joint9_e10/on put_back_block seed=4300090 frame=160/500 hist=3 policy=0.9s elapsed=137s
[decide] 2026-12-05 16:05:35 joint9_e10/on put_back_block seed=4300090 frame=192/500 hist=3 policy=0.8s elapsed=164s
[decide] 2026-12-05 16:06:02 joint9_e10/on put_back_block seed=4300090 frame=224/500 hist=3 policy=1.0s elapsed=191s
[decide] 2026-12-05 16:06:30 joint9_e10/on put_back_block seed=4300090 frame=256/500 hist=3 policy=0.8s elapsed=219s
[decide] 2026-12-05 16:06:56 joint9_e10/on put_back_block seed=4300090 frame=288/500 hist=3 policy=0.9s elapsed=246s
[decide] 2026-12-05 16:07:24 joint9_e10/on put_back_block seed=4300090 frame=320/500 hist=3 policy=0.9s elapsed=273s
[decide] 2026-12-05 16:07:51 joint9_e10/on put_back_block seed=4300090 frame=352/500 hist=3 policy=1.0s elapsed=300s
[closed-loop] 2026-12-05 16:07:59 done  joint9_e10/on put_back_block seed=4300090 success=True targets=358/500 reward=1.0 lift=0.11697214841842651  384s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    10     1.00  [0.72,1.00]      1.00    1.00      342        -        -        -    0.8

[summary] 10 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s0.log):
```

[pool] 2026-12-05 23:06:34 exec A100-v23-j9e10-put-s0 GPU 0 
[pool] 2026-12-05 23:06:49 A100-v23-j9e10-put-s0: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s0.md
[queue5] 2026-12-06 00:08:22 A100-v23-j9e10-put-s0: DONE  put_back_block/on n=10 lifted=10 centre=10 pressed=10 stage1=10 regrasp=10 returned=10 success=10 prog=1.00
```

## A100-v23-j9e10-put-s1 (running, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s1.log):
```

[queue5] 2026-12-06 00:10:25 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt --label joint9_e10 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_put_back_block --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23 --tasks put_back_block --execute 8 --limit 100 --shard 1/10
[dense] WARNING runtime packages differ from the dense preparation receipt (cache is read, not re-encoded): {"python": {"recorded": "3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0]", "actual": "3.12.3 (main, Nov  6 2024, 18:32:19) [GCC 13.2.0]"}, "packages.numpy": {"recorded": "2.1.0", "actual": "1.26.4"}, "packages.torch": {"recorded": "2.10.0a0+b558c986e8.nv25.11", "actual": "2.6.0a0+df5bbc09d1.nv24.12"}, "packages.torchvision": {"recorded": "0.25.0a0+7a13ad0f", "actual": "0.20.0a0"}}
[closed-loop] 2026-12-05 16:12:48 10 scenes x modes ['on'] -> labels {'on': 'joint9_e10'}; checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt; T5 on CPU; max_targets=official
[closed-loop] WARNING dense config was recorded for sm9.0; this GPU is sm8.0: TORCH_EXTENSIONS_DIR -> /workspace/FastWAM/outputs/fused_environment_memory_v2_sm80/torch_extensions (give --extensions-dir to reuse built kernels)
[closed-loop] 2026-12-05 16:12:48 start joint9_e10/on put_back_block seed=4300001 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300001
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s1.log):
```

[pool] 2026-12-06 00:10:11 exec A100-v23-j9e10-put-s1 GPU 0 
[pool] 2026-12-06 00:10:25 A100-v23-j9e10-put-s1: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s1.log
```

## verdicts in the last 24.0 h

- A100-fetch-joint9-e10: **PASS** (2026-12-05 20:10:56) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-fetch-joint9-e10.md
- A100-v23-j9e10-smoke-put: **PASS** (2026-12-05 20:18:47) put_back_block/on n=1 lifted=1 centre=1 pressed=1 stage1=1 regrasp=1 returned=1 success=1 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-put.md
- A100-v23-j9e10-smoke-swap: **PASS** (2026-12-05 20:31:40) swap_blocks/on n=1 lifted=1 s1=1 s2=1 s3=1 pressed=1 success=1 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-swap.md
- A100-v23-j9e10-smoke-swapT: **PASS** (2026-12-05 20:40:17) swap_T/on n=1  prog=0.00
- A100-v23-j9e10-smoke-rearr: **PASS** (2026-12-05 20:53:33) rearrange_blocks/on n=1  prog=0.00
- A100-v23-j9e10-smoke-cover: **PASS** (2026-12-05 21:17:30) cover_blocks/on n=1  prog=0.00
- A100-v23-j9e10-smoke-batt: **PASS** (2026-12-05 21:34:56) battery_try/on n=1  prog=0.00
- A100-v23-j9e10-smoke-obs: **PASS** (2026-12-05 21:42:53) observe_and_pickup/on n=1  prog=0.00
- A100-v23-j9e10-smoke-press: **PASS** (2026-12-05 22:07:29) press_button/on n=1 pressed=1 n1_correct=0 n2_correct=0 confirmed=1 count_correct=0 success=0 prog=0.20
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-smoke-press.md
- A100-v23-j9e10-smoke-rank: **PASS** (2026-12-05 23:04:38) blocks_ranking_try/on n=1  prog=0.00
- A100-v23-j9e10-put-s0: **DONE** (2026-12-06 00:08:04) put_back_block/on n=10 lifted=10 centre=10 pressed=10 stage1=10 regrasp=10 returned=10 success=10 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s0.md

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-11-28 16:57:22 A100-E22h-clock-p256-hid-swap-s1: started on GPU 3 (attempt 1, exec pid 1319261)
[pool] 2026-11-28 18:30:31 A100-E22h-clock-p256-hid-swap-s2: started on GPU 0 (attempt 1, exec pid 1325945)
[pool] 2026-11-28 18:30:31 A100-E22h-clock-p256-hid-swap-s3: started on GPU 3 (attempt 1, exec pid 1325946)
[pool] 2026-11-28 20:02:43 A100-E22h-clock-p256-hid-swap-s4: started on GPU 0 (attempt 1, exec pid 1332528)
[pool] 2026-11-28 20:02:43 A100-E22h-clock-p256-hid-put-s0: started on GPU 3 (attempt 1, exec pid 1332529)
[pool] 2026-11-28 21:03:17 A100-E22h-clock-p256-hid-put-s1: started on GPU 3 (attempt 1, exec pid 1337970)
[pool] 2026-11-28 21:34:45 A100-E22h-clock-p256-hid-put-s2: started on GPU 0 (attempt 1, exec pid 1340965)
[pool] 2026-11-28 22:03:16 A100-E22h-clock-p256-hid-put-s3: started on GPU 3 (attempt 1, exec pid 1343687)
[pool] 2026-11-28 22:37:12 A100-E22h-clock-p256-hid-put-s4: started on GPU 0 (attempt 1, exec pid 1347258)
[pool] 2026-11-28 23:03:56 A100-E22h-ledger-p256-hid-put-s0: started on GPU 3 (attempt 1, exec pid 1349925)
[pool] 2026-11-28 23:37:12 A100-E22h-ledger-p256-hid-put-s1: started on GPU 0 (attempt 1, exec pid 1353495)
[pool] 2026-11-29 00:02:41 A100-E22h-ledger-p256-hid-put-s2: started on GPU 3 (attempt 1, exec pid 1356160)
[pool] 2026-11-29 00:35:58 A100-E22h-ledger-p256-hid-put-s3: started on GPU 0 (attempt 1, exec pid 1359553)
[pool] 2026-11-29 01:02:00 A100-E22h-ledger-p256-hid-put-s4: started on GPU 3 (attempt 1, exec pid 1362434)
[pool] 2026-11-29 01:35:45 A100-E22h-clock-p1024-hid-swap-s0: started on GPU 0 (attempt 1, exec pid 1366204)
[pool] 2026-11-29 02:02:05 A100-E22h-clock-p1024-hid-swap-s1: started on GPU 3 (attempt 1, exec pid 1368577)
[pool] 2026-11-29 03:11:51 A100-E22h-clock-p1024-hid-swap-s2: started on GPU 0 (attempt 1, exec pid 1373693)
[pool] 2026-11-29 03:40:02 A100-E22h-clock-p1024-hid-swap-s3: started on GPU 3 (attempt 1, exec pid 1375559)
[pool] 2026-11-29 04:49:22 A100-E22h-clock-p1024-hid-swap-s4: started on GPU 0 (attempt 1, exec pid 1380519)
[pool] 2026-11-29 05:17:27 A100-E22h-ledger-p1024-hid-swap-s0: started on GPU 3 (attempt 1, exec pid 1382465)
[pool] 2026-11-29 06:27:18 A100-E22h-ledger-p1024-hid-swap-s1: started on GPU 0 (attempt 1, exec pid 1387457)
[pool] 2026-11-29 06:54:52 A100-E22h-ledger-p1024-hid-swap-s2: started on GPU 3 (attempt 1, exec pid 1389288)
[pool] 2026-11-29 08:04:07 A100-E22h-ledger-p1024-hid-swap-s3: started on GPU 0 (attempt 1, exec pid 1394162)
[pool] 2026-11-29 08:32:19 A100-E22h-ledger-p1024-hid-swap-s4: started on GPU 3 (attempt 1, exec pid 1396004)
[pool] 2026-11-29 10:07:55 A100-E22h-pack-hid2: skipped (requires PASS of ['A100-E22h-clock-p256-hid-swap-s0', 'A100-E22h-clock-p256-hid-swap-s1', 'A100-E22h-clock-p256-hid-swap-s2', 'A100-E22h-clock-p256-hid-swap-s3', 'A100-E22h-clock-p256-hid-swap-s4', 'A100-E22h-clock-p256-hid-put-s0', 'A100-E22h-clock-p256-hid-put-s1', 'A100-E22h-clock-p256-hid-put-s2', 'A100-E22h-clock-p256-hid-put-s3', 'A100-E22h-clock-p256-hid-put-s4', 'A100-E22h-ledger-p256-hid-put-s0', 'A100-E22h-ledger-p256-hid-put-s1', 'A100-E22h-ledger-p256-hid-put-s2', 'A100-E22h-ledger-p256-hid-put-s3', 'A100-E22h-ledger-p256-hid-put-s4', 'A100-E22h-clock-p1024-hid-swap-s0', 'A100-E22h-clock-p1024-hid-swap-s1', 'A100-E22h-clock-p1024-hid-swap-s2', 'A100-E22h-clock-p1024-hid-swap-s3', 'A100-E22h-clock-p1024-hid-swap-s4', 'A100-E22h-ledger-p1024-hid-swap-s0', 'A100-E22h-ledger-p1024-hid-swap-s1', 'A100-E22h-ledger-p1024-hid-swap-s2', 'A100-E22h-ledger-p1024-hid-swap-s3', 'A100-E22h-ledger-p1024-hid-swap-s4'])
[queue5] 2026-11-29 10:07:55 A100-E22h-pack-hid2: SKIPPED  
[pool] 2026-11-29 12:00:22 A100-C36FB-smoke: started on GPU 0 (attempt 1, exec pid 1403035)
[pool] 2026-11-29 12:11:24 A100-C36FB-ow-s0: started on GPU 3 (attempt 1, exec pid 1403538)
[pool] 2026-11-29 12:12:37 A100-C36FB-ow-s1: started on GPU 0 (attempt 1, exec pid 1403658)
[pool] 2026-12-05 20:11:04 A100-v23-j9e10-smoke-put: started on GPU 0 (attempt 1, exec pid 1500217)
[pool] 2026-12-05 20:20:28 A100-v23-j9e10-smoke-swap: started on GPU 0 (attempt 1, exec pid 1500704)
[pool] 2026-12-05 20:33:13 A100-v23-j9e10-smoke-swapT: started on GPU 0 (attempt 1, exec pid 1501200)
[pool] 2026-12-05 20:41:57 A100-v23-j9e10-smoke-rearr: started on GPU 0 (attempt 1, exec pid 1501916)
[pool] 2026-12-05 20:55:22 A100-v23-j9e10-smoke-cover: started on GPU 0 (attempt 1, exec pid 1502409)
[pool] 2026-12-05 21:18:55 A100-v23-j9e10-smoke-batt: started on GPU 0 (attempt 1, exec pid 1503169)
[pool] 2026-12-05 21:36:17 A100-v23-j9e10-smoke-obs: started on GPU 0 (attempt 1, exec pid 1503668)
[pool] 2026-12-05 21:44:21 A100-v23-j9e10-smoke-press: started on GPU 0 (attempt 1, exec pid 1504401)
[pool] 2026-12-05 22:09:31 A100-v23-j9e10-smoke-rank: started on GPU 0 (attempt 1, exec pid 1504938)
[pool] 2026-12-05 23:06:34 A100-v23-j9e10-put-s0: started on GPU 0 (attempt 1, exec pid 1506027)
[pool] 2026-12-06 00:10:11 A100-v23-j9e10-put-s1: started on GPU 0 (attempt 1, exec pid 1509526)
```
## lane cpu log (last 10 lines)
```
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_PG-A-final.md
[queue5] 2026-10-29 00:57:07 PG-A-final: PASS  put_back_block/null n=50 lifted=48 centre=45 pressed=4 stage1=4 regrasp=1 returned=4 success=1 prog=0.33; put_back_block/on n=50 lifted=48 centre=44 pressed=22 stage1=22 regrasp=18 returned=13 success=10 prog=0.51; put_back_block on/null only pressed 18/0 p=0.000; put_back_block dprog on-null +0.180 [0.1033, 0.26] p=0.0001 n=50
[queue5] 2026-10-29 00:57:07 no runnable task (pending, waiting on dependencies: []); re-checking every 5 min
[queue5.sh] 2026-10-29 15:46:35 lane cpu GPU none; 52308ca queue5_restart.sh: a killed lane left as a zombie counts as exited (10-29 22:47: four lanes stopped but were reported as not exited and not restarted)
[queue5] 2026-10-29 23:46:35 lane cpu on GPU None; tasks /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml; deadline 2026-11-02 08:00 Beijing
[queue5] 2026-10-29 23:46:36 no runnable task (pending, waiting on dependencies: ['X7-H8']); re-checking every 5 min
[queue5] 2026-10-29 23:51:46 X7-H8: start (analysis); log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/X7-H8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_X7-H8.md
[queue5] 2026-10-29 23:55:30 X7-H8: PASS  swap_blocks/null n=34 lifted=30 s1=26 s2=12 s3=2 pressed=4 success=2 prog=0.36; swap_blocks/on n=34 lifted=34 s1=34 s2=28 s3=13 pressed=15 success=11 prog=0.64; swap_blocks on/null only s2 17/1 p=0.000; swap_blocks dprog on-null +0.279 [0.1618, 0.3922] p=0.0001 n=34
[queue5] 2026-10-29 23:55:30 no runnable task (pending, waiting on dependencies: []); re-checking every 5 min
```

disk free: 494G
