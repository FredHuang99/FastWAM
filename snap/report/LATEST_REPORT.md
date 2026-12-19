# pool5 report 2026-12-19 21:04:54 (6e4b37a15066)

```
== pool5 2026-12-19 21:04:54 on 6e4b37a15066: dispatcher pid 828112 ALIVE (last beat 2026-12-19 21:04:15); allowed GPUs [0, 1]; lanes ['loop', 'train', 'extra', 'gpu0', 'cpu']; nothing new starts after 01-05 23:59; at most 2 GPUs of ours at once
   GPU 0:      0/40960 MiB,   0% busy  -> empty
   GPU 1:      0/40960 MiB,   0% busy  -> empty
   GPU 2:      0/40960 MiB,   0% busy  -> empty   (not allowed)
   GPU 3:      0/40960 MiB,   0% busy  -> empty   (not allowed)
   queue5 lane processes: cpu:stopped extra:stopped gpu0:stopped loop:stopped train:stopped
   tasks: 472 done, 0 running, 6531 pending, 255 on hold

RUNNING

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
  A100-v23-j9e10-cover-s0 closed_loop on hold
  A100-v23-j9e10-cover-s1 closed_loop on hold
  A100-v23-j9e10-cover-s2 closed_loop on hold
  A100-v23-j9e10-cover-s3 closed_loop on hold
  A100-v23-j9e10-cover-s4 closed_loop on hold
  A100-v23-j9e10-cover-s5 closed_loop on hold
  A100-v23-j9e10-cover-s6 closed_loop on hold
  A100-v23-j9e10-cover-s7 closed_loop on hold
  A100-v23-j9e10-cover-s8 closed_loop on hold
  A100-v23-j9e10-cover-s9 closed_loop on hold
  A100-v23-j9e10-batt-s0 closed_loop on hold
  A100-v23-j9e10-batt-s1 closed_loop on hold
  A100-v23-j9e10-batt-s2 closed_loop on hold
  A100-v23-j9e10-batt-s3 closed_loop on hold
  A100-v23-j9e10-batt-s4 closed_loop on hold
  A100-v23-j9e10-batt-s5 closed_loop on hold
  A100-v23-j9e10-batt-s6 closed_loop on hold
  A100-v23-j9e10-batt-s7 closed_loop on hold
  A100-v23-j9e10-batt-s8 closed_loop on hold
  A100-v23-j9e10-batt-s9 closed_loop on hold
  A100-v23-j9e10-obs-s0 closed_loop on hold
  A100-v23-j9e10-obs-s1 closed_loop on hold
  A100-v23-j9e10-obs-s2 closed_loop on hold
  A100-v23-j9e10-obs-s3 closed_loop on hold
  A100-v23-j9e10-obs-s4 closed_loop on hold
  A100-v23-j9e10-obs-s5 closed_loop on hold
  A100-v23-j9e10-obs-s6 closed_loop on hold
  A100-v23-j9e10-obs-s7 closed_loop on hold
  A100-v23-j9e10-obs-s8 closed_loop on hold
  A100-v23-j9e10-obs-s9 closed_loop on hold
  A100-v23-j9e10-press-s0 closed_loop on hold
  A100-v23-j9e10-press-s1 closed_loop on hold
  A100-v23-j9e10-press-s2 closed_loop on hold
  A100-v23-j9e10-press-s3 closed_loop on hold
  A100-v23-j9e10-press-s4 closed_loop on hold
  A100-v23-j9e10-press-s5 closed_loop on hold
  A100-v23-j9e10-press-s6 closed_loop on hold
  A100-v23-j9e10-press-s7 closed_loop on hold
  A100-v23-j9e10-press-s8 closed_loop on hold
  A100-v23-j9e10-press-s9 closed_loop on hold
  A100-v23-j9e10-rank-s0 closed_loop on hold
  A100-v23-j9e10-rank-s1 closed_loop on hold
  A100-v23-j9e10-rank-s2 closed_loop on hold
  A100-v23-j9e10-rank-s3 closed_loop on hold
  A100-v23-j9e10-rank-s4 closed_loop on hold
  A100-v23-j9e10-rank-s5 closed_loop on hold
  A100-v23-j9e10-rank-s6 closed_loop on hold
  A100-v23-j9e10-rank-s7 closed_loop on hold
  A100-v23-j9e10-rank-s8 closed_loop on hold
  A100-v23-j9e10-rank-s9 closed_loop on hold
  A100-V23-j9e10-desc shell       on hold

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
  12-07 16:06  A100-v24-rj4e20-swap-s3 DONE          swap_blocks/on n=41 lifted=41 s1=41 s2=41 s3=41 pressed=41 success=41 prog=1.00
  12-07 17:16  A100-v24-rj4e20-swap-s4 DONE          swap_blocks/on n=57 lifted=57 s1=57 s2=57 s3=57 pressed=57 success=57 prog=1.00
  12-07 17:36  A100-v24-rj4e20-swap-s5 DONE          swap_blocks/on n=61 lifted=61 s1=61 s2=61 s3=61 pressed=61 success=61 prog=1.00
  12-07 18:47  A100-v24-rj4e20-swap-s6 DONE          swap_blocks/on n=77 lifted=77 s1=77 s2=77 s3=77 pressed=77 success=77 prog=1.00
  12-07 19:08  A100-v24-rj4e20-swap-s7 DONE          swap_blocks/on n=81 lifted=81 s1=81 s2=81 s3=81 pressed=81 success=81 prog=1.00
  12-07 20:18  A100-v24-rj4e20-swap-s8 DONE          swap_blocks/on n=97 lifted=97 s1=97 s2=97 s3=97 pressed=97 success=97 prog=1.00
  12-07 20:39  A100-v24-rj4e20-swap-s9 DONE          swap_blocks/on n=100 lifted=100 s1=100 s2=100 s3=100 pressed=100 success=100 prog=1.00
  12-07 20:40  A100-V24-DESC-rj4e20-swap PASS          rc=0
```

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-07 19:09:37 A100-v24-rj4e20-swap-s9: started on GPU 0 (attempt 1, exec pid 1718558)
[pool] 2026-12-15 15:18:18 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:23:30 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:28:42 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:33:53 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:39:05 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:44:17 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:49:28 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:54:40 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 15:59:52 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:05:03 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:10:15 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:15:28 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:20:40 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:25:52 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:31:03 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:36:14 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:41:25 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:46:36 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:51:48 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 16:57:00 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:02:12 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:07:24 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:12:37 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:17:48 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:23:00 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:28:13 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:33:24 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:38:36 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:43:48 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:48:59 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:54:11 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 17:59:24 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:04:36 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:09:48 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:15:00 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:20:12 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:25:24 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:30:35 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
[pool] 2026-12-15 18:35:47 task file unreadable (ValueError('duplicate task ids in /migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/jobs/queue5_tasks.yaml')); retry in 5 min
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

disk free: 212G
