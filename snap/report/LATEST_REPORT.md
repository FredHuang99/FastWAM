# pool5 report 2026-12-13 01:10:56 (6e4b37a15066)

```
== pool5 2026-12-13 01:10:56 on 6e4b37a15066: dispatcher pid 828112 ALIVE (last beat 2026-12-13 01:10:18); allowed GPUs [0, 1]; lanes ['loop', 'train', 'extra', 'gpu0', 'cpu']; nothing new starts after 01-05 23:59; at most 2 GPUs of ours at once
   GPU 0:  13686/40960 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 1:      4/40960 MiB,   0% busy  -> empty
   GPU 2:      4/40960 MiB,   0% busy  -> empty   (not allowed)
   GPU 3:      4/40960 MiB,   0% busy  -> empty   (not allowed)
   queue5 lane processes: cpu:stopped extra:stopped gpu0:stopped loop:stopped train:stopped
   tasks: 472 done, 0 running, 6081 pending, 255 on hold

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
[pool] 2026-12-06 19:36:34 A100-v23-j9e10-swapT-s8: started on GPU 0 (attempt 1, exec pid 1599330)
[pool] 2026-12-06 19:46:56 A100-v23-j9e10-swapT-s9: started on GPU 1 (attempt 1, exec pid 1600367)
[pool] 2026-12-06 20:46:07 A100-v23-j9e10-rearr-s0: started on GPU 0 (attempt 1, exec pid 1606053)
[pool] 2026-12-06 20:48:09 A100-v23-j9e10-rearr-s1: started on GPU 1 (attempt 1, exec pid 1606290)
[pool] 2026-12-06 21:52:18 A100-v23-j9e10-rearr-s2: started on GPU 1 (attempt 1, exec pid 1612520)
[pool] 2026-12-06 21:55:39 A100-v23-j9e10-rearr-s3: started on GPU 0 (attempt 1, exec pid 1612986)
[pool] 2026-12-06 22:56:58 A100-v23-j9e10-rearr-s4: started on GPU 1 (attempt 1, exec pid 1618893)
[pool] 2026-12-06 23:04:20 A100-v23-j9e10-rearr-s5: started on GPU 0 (attempt 1, exec pid 1619381)
[pool] 2026-12-06 23:58:26 A100-v23-j9e10-rearr-s6: started on GPU 1 (attempt 1, exec pid 1624975)
[pool] 2026-12-07 00:09:46 A100-v23-j9e10-rearr-s7: started on GPU 0 (attempt 1, exec pid 1625965)
[pool] 2026-12-07 01:07:16 A100-v23-j9e10-rearr-s8: started on GPU 1 (attempt 1, exec pid 1631346)
[pool] 2026-12-07 01:15:58 A100-v23-j9e10-rearr-s9: started on GPU 0 (attempt 1, exec pid 1632598)
[pool] 2026-12-07 02:18:38 A100-v24-g400x16-smoke: started on GPU 1 (attempt 1, exec pid 1638741)
[pool] 2026-12-07 02:36:14 A100-v24-rj4e20-smoke-put: started on GPU 0 (attempt 1, exec pid 1639423)
[pool] 2026-12-07 02:41:40 A100-v24-g400x16-s0: started on GPU 1 (attempt 1, exec pid 1640135)
[pool] 2026-12-07 02:45:05 A100-v24-g400x16-s1: started on GPU 0 (attempt 1, exec pid 1640643)
[pool] 2026-12-07 04:11:25 A100-v24-g400x16-s2: started on GPU 0 (attempt 1, exec pid 1646601)
[pool] 2026-12-07 04:20:55 A100-v24-g400x16-s3: started on GPU 1 (attempt 1, exec pid 1647415)
[pool] 2026-12-07 06:11:43 A100-v24-g400x16-s4: started on GPU 1 (attempt 1, exec pid 1653762)
[pool] 2026-12-07 06:21:47 A100-v24-rj4e20-put-s0: started on GPU 0 (attempt 1, exec pid 1654495)
[pool] 2026-12-07 07:27:28 A100-v24-rj4e20-put-s1: started on GPU 0 (attempt 1, exec pid 1659901)
[pool] 2026-12-07 07:59:33 A100-v24-rj4e20-put-s2: started on GPU 1 (attempt 1, exec pid 1662376)
[pool] 2026-12-07 08:33:14 A100-v24-rj4e20-put-s3: started on GPU 0 (attempt 1, exec pid 1665575)
[pool] 2026-12-07 09:03:03 A100-v24-rj4e20-put-s4: started on GPU 1 (attempt 1, exec pid 1668738)
[pool] 2026-12-07 09:37:46 A100-v24-rj4e20-put-s5: started on GPU 0 (attempt 1, exec pid 1672196)
[pool] 2026-12-07 10:09:18 A100-v24-rj4e20-put-s6: started on GPU 1 (attempt 1, exec pid 1675112)
[pool] 2026-12-07 10:45:04 A100-v24-rj4e20-put-s7: started on GPU 0 (attempt 1, exec pid 1678578)
[pool] 2026-12-07 11:15:36 A100-v24-rj4e20-put-s8: started on GPU 1 (attempt 1, exec pid 1681487)
[pool] 2026-12-07 11:52:31 A100-v24-rj4e20-put-s9: started on GPU 0 (attempt 1, exec pid 1685186)
[pool] 2026-12-07 12:22:05 A100-v24-rj4e20-smoke-swap: started on GPU 1 (attempt 1, exec pid 1688041)
[pool] 2026-12-07 12:36:33 A100-v24-rj4e20-swap-s0: started on GPU 1 (attempt 1, exec pid 1689134)
[pool] 2026-12-07 13:00:27 A100-v24-rj4e20-swap-s1: started on GPU 0 (attempt 1, exec pid 1691345)
[pool] 2026-12-07 14:17:23 A100-v24-rj4e20-swap-s2: started on GPU 1 (attempt 1, exec pid 1696289)
[pool] 2026-12-07 14:37:13 A100-v24-rj4e20-swap-s3: started on GPU 0 (attempt 1, exec pid 1698050)
[pool] 2026-12-07 15:47:15 A100-v24-rj4e20-swap-s4: started on GPU 1 (attempt 1, exec pid 1703111)
[pool] 2026-12-07 16:07:51 A100-v24-rj4e20-swap-s5: started on GPU 0 (attempt 1, exec pid 1704957)
[pool] 2026-12-07 17:18:25 A100-v24-rj4e20-swap-s6: started on GPU 1 (attempt 1, exec pid 1709889)
[pool] 2026-12-07 17:38:18 A100-v24-rj4e20-swap-s7: started on GPU 0 (attempt 1, exec pid 1711677)
[pool] 2026-12-07 18:48:58 A100-v24-rj4e20-swap-s8: started on GPU 1 (attempt 1, exec pid 1716712)
[pool] 2026-12-07 19:09:37 A100-v24-rj4e20-swap-s9: started on GPU 0 (attempt 1, exec pid 1718558)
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

disk free: 385G
