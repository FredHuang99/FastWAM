# pool5 report 2026-12-07 01:39:01 (6e4b37a15066)

```
== pool5 2026-12-07 01:39:01 on 6e4b37a15066: dispatcher pid 828112 ALIVE (last beat 2026-12-07 01:38:31); allowed GPUs [0, 1]; lanes ['loop', 'train', 'extra', 'gpu0', 'cpu']; nothing new starts after 01-05 23:59; at most 2 GPUs of ours at once
   GPU 0:  14278/40960 MiB,   7% busy  -> A100-v23-j9e10-rearr-s9
   GPU 1:  20900/40960 MiB, 100% busy  -> A100-v23-j9e10-rearr-s8
   GPU 2:      0/40960 MiB,   0% busy  -> empty   (not allowed)
   GPU 3:     11/40960 MiB,   0% busy  -> empty   (not allowed)
   queue5 lane processes: cpu:stopped extra:stopped gpu0:stopped loop:stopped train:stopped
   tasks: 436 done, 2 running, 5372 pending, 237 on hold

RUNNING
  A100-v23-j9e10-rearr-s8 closed_loop GPU 1  attempt 1  since 12-07 01:07  [pool]  4/10 episodes  ETA 12-07 02:21 (0.7 h)    last write 0 min ago
  A100-v23-j9e10-rearr-s9 closed_loop GPU 0  attempt 1  since 12-07 01:16  [pool]  3/10 episodes  ETA 12-07 02:19 (0.7 h)    last write 0 min ago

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
  A100-V23-j9e10-desc-tr shell       after A100-v23-j9e10-rearr-s8, A100-v23-j9e10-rearr-s9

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
  12-06 21:50  A100-v23-j9e10-rearr-s1 DONE          rearrange_blocks/on n=19  prog=0.00
  12-06 21:53  A100-v23-j9e10-rearr-s0 DONE          rearrange_blocks/on n=20  prog=0.00
  12-06 22:55  A100-v23-j9e10-rearr-s2 DONE          rearrange_blocks/on n=39  prog=0.00
  12-06 23:03  A100-v23-j9e10-rearr-s3 DONE          rearrange_blocks/on n=40  prog=0.00
  12-06 23:56  A100-v23-j9e10-rearr-s4 DONE          rearrange_blocks/on n=58  prog=0.00
  12-07 00:07  A100-v23-j9e10-rearr-s5 DONE          rearrange_blocks/on n=60  prog=0.00
  12-07 01:05  A100-v23-j9e10-rearr-s6 DONE          rearrange_blocks/on n=78  prog=0.00
  12-07 01:14  A100-v23-j9e10-rearr-s7 DONE          rearrange_blocks/on n=80  prog=0.00
```

## A100-v23-j9e10-put-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s2.log):
```
[decide] 2026-12-05 18:11:48 joint9_e10/on put_back_block seed=4300082 frame=160/500 hist=3 policy=0.9s elapsed=138s
[decide] 2026-12-05 18:12:15 joint9_e10/on put_back_block seed=4300082 frame=192/500 hist=3 policy=0.9s elapsed=165s
[decide] 2026-12-05 18:12:42 joint9_e10/on put_back_block seed=4300082 frame=224/500 hist=3 policy=0.8s elapsed=192s
[decide] 2026-12-05 18:13:09 joint9_e10/on put_back_block seed=4300082 frame=256/500 hist=3 policy=1.0s elapsed=219s
[decide] 2026-12-05 18:13:37 joint9_e10/on put_back_block seed=4300082 frame=288/500 hist=3 policy=0.9s elapsed=247s
[decide] 2026-12-05 18:14:03 joint9_e10/on put_back_block seed=4300082 frame=320/500 hist=3 policy=1.0s elapsed=273s
[closed-loop] 2026-12-05 18:14:24 done  joint9_e10/on put_back_block seed=4300082 success=True targets=342/500 reward=1.0 lift=0.12551867961883545  368s
[closed-loop] 2026-12-05 18:14:25 start joint9_e10/on put_back_block seed=4300092 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300092
[decide] 2026-12-05 18:16:06 joint9_e10/on put_back_block seed=4300092 frame=0/500 hist=0 policy=0.7s elapsed=10s
[decide] 2026-12-05 18:16:30 joint9_e10/on put_back_block seed=4300092 frame=32/500 hist=2 policy=0.7s elapsed=34s
[decide] 2026-12-05 18:16:58 joint9_e10/on put_back_block seed=4300092 frame=64/500 hist=3 policy=0.9s elapsed=62s
[decide] 2026-12-05 18:17:24 joint9_e10/on put_back_block seed=4300092 frame=96/500 hist=3 policy=1.0s elapsed=88s
[decide] 2026-12-05 18:17:50 joint9_e10/on put_back_block seed=4300092 frame=128/500 hist=3 policy=1.0s elapsed=114s
[decide] 2026-12-05 18:18:16 joint9_e10/on put_back_block seed=4300092 frame=160/500 hist=3 policy=1.0s elapsed=140s
[decide] 2026-12-05 18:18:43 joint9_e10/on put_back_block seed=4300092 frame=192/500 hist=3 policy=0.9s elapsed=167s
[decide] 2026-12-05 18:19:10 joint9_e10/on put_back_block seed=4300092 frame=224/500 hist=3 policy=0.8s elapsed=194s
[decide] 2026-12-05 18:19:37 joint9_e10/on put_back_block seed=4300092 frame=256/500 hist=3 policy=0.9s elapsed=222s
[decide] 2026-12-05 18:20:04 joint9_e10/on put_back_block seed=4300092 frame=288/500 hist=3 policy=0.9s elapsed=248s
[decide] 2026-12-05 18:20:31 joint9_e10/on put_back_block seed=4300092 frame=320/500 hist=3 policy=1.0s elapsed=275s
[closed-loop] 2026-12-05 18:20:57 done  joint9_e10/on put_back_block seed=4300092 success=True targets=348/500 reward=1.0 lift=0.12858331203460693  393s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    30     1.00  [0.89,1.00]      1.00    1.00      340        -        -        -    0.9

[summary] 30 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s2.log):
```

[pool] 2026-12-06 01:16:09 exec A100-v23-j9e10-put-s2 GPU 0 
[pool] 2026-12-06 01:16:24 A100-v23-j9e10-put-s2: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s2.md
[queue5] 2026-12-06 02:21:31 A100-v23-j9e10-put-s2: DONE  put_back_block/on n=30 lifted=30 centre=30 pressed=30 stage1=30 regrasp=30 returned=30 success=30 prog=1.00
```

## A100-v23-j9e10-put-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s3.log):
```
[decide] 2026-12-05 19:15:09 joint9_e10/on put_back_block seed=4300083 frame=160/500 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-05 19:15:34 joint9_e10/on put_back_block seed=4300083 frame=192/500 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-05 19:16:00 joint9_e10/on put_back_block seed=4300083 frame=224/500 hist=3 policy=0.7s elapsed=175s
[decide] 2026-12-05 19:16:25 joint9_e10/on put_back_block seed=4300083 frame=256/500 hist=3 policy=0.6s elapsed=200s
[decide] 2026-12-05 19:16:50 joint9_e10/on put_back_block seed=4300083 frame=288/500 hist=3 policy=0.7s elapsed=225s
[decide] 2026-12-05 19:17:15 joint9_e10/on put_back_block seed=4300083 frame=320/500 hist=3 policy=0.7s elapsed=250s
[closed-loop] 2026-12-05 19:17:38 done  joint9_e10/on put_back_block seed=4300083 success=True targets=347/500 reward=1.0 lift=0.1251276135444641  330s
[closed-loop] 2026-12-05 19:17:38 start joint9_e10/on put_back_block seed=4300093 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300093
[decide] 2026-12-05 19:18:47 joint9_e10/on put_back_block seed=4300093 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 19:19:09 joint9_e10/on put_back_block seed=4300093 frame=32/500 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 19:19:34 joint9_e10/on put_back_block seed=4300093 frame=64/500 hist=3 policy=0.7s elapsed=54s
[decide] 2026-12-05 19:19:58 joint9_e10/on put_back_block seed=4300093 frame=96/500 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-05 19:20:21 joint9_e10/on put_back_block seed=4300093 frame=128/500 hist=3 policy=0.6s elapsed=101s
[decide] 2026-12-05 19:20:45 joint9_e10/on put_back_block seed=4300093 frame=160/500 hist=3 policy=0.7s elapsed=125s
[decide] 2026-12-05 19:21:10 joint9_e10/on put_back_block seed=4300093 frame=192/500 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-05 19:21:36 joint9_e10/on put_back_block seed=4300093 frame=224/500 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-05 19:22:01 joint9_e10/on put_back_block seed=4300093 frame=256/500 hist=3 policy=0.6s elapsed=201s
[decide] 2026-12-05 19:22:26 joint9_e10/on put_back_block seed=4300093 frame=288/500 hist=3 policy=0.6s elapsed=226s
[decide] 2026-12-05 19:22:51 joint9_e10/on put_back_block seed=4300093 frame=320/500 hist=3 policy=0.6s elapsed=251s
[closed-loop] 2026-12-05 19:23:10 done  joint9_e10/on put_back_block seed=4300093 success=True targets=341/500 reward=1.0 lift=0.12514358758926392  332s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    40     1.00  [0.91,1.00]      1.00    1.00      340        -        -        -    0.8

[summary] 40 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s3.log):
```

[pool] 2026-12-06 02:22:47 exec A100-v23-j9e10-put-s3 GPU 0 
[pool] 2026-12-06 02:23:00 A100-v23-j9e10-put-s3: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s3.md
[queue5] 2026-12-06 03:23:39 A100-v23-j9e10-put-s3: DONE  put_back_block/on n=40 lifted=40 centre=40 pressed=40 stage1=40 regrasp=40 returned=40 success=40 prog=1.00
```

## A100-v23-j9e10-put-s4 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s4.log):
```
[decide] 2026-12-05 20:12:52 joint9_e10/on put_back_block seed=4300084 frame=160/500 hist=3 policy=0.7s elapsed=123s
[decide] 2026-12-05 20:13:19 joint9_e10/on put_back_block seed=4300084 frame=192/500 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-05 20:13:49 joint9_e10/on put_back_block seed=4300084 frame=224/500 hist=3 policy=0.6s elapsed=179s
[decide] 2026-12-05 20:14:13 joint9_e10/on put_back_block seed=4300084 frame=256/500 hist=3 policy=0.6s elapsed=204s
[decide] 2026-12-05 20:14:39 joint9_e10/on put_back_block seed=4300084 frame=288/500 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 20:15:03 joint9_e10/on put_back_block seed=4300084 frame=320/500 hist=3 policy=0.6s elapsed=254s
[closed-loop] 2026-12-05 20:15:23 done  joint9_e10/on put_back_block seed=4300084 success=True targets=343/500 reward=1.0 lift=0.1259317398071289  328s
[closed-loop] 2026-12-05 20:15:23 start joint9_e10/on put_back_block seed=4300094 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300094
[decide] 2026-12-05 20:16:24 joint9_e10/on put_back_block seed=4300094 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 20:16:46 joint9_e10/on put_back_block seed=4300094 frame=32/500 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 20:17:10 joint9_e10/on put_back_block seed=4300094 frame=64/500 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-05 20:17:35 joint9_e10/on put_back_block seed=4300094 frame=96/500 hist=3 policy=0.7s elapsed=77s
[decide] 2026-12-05 20:17:58 joint9_e10/on put_back_block seed=4300094 frame=128/500 hist=3 policy=0.6s elapsed=101s
[decide] 2026-12-05 20:18:22 joint9_e10/on put_back_block seed=4300094 frame=160/500 hist=3 policy=0.6s elapsed=125s
[decide] 2026-12-05 20:18:49 joint9_e10/on put_back_block seed=4300094 frame=192/500 hist=3 policy=0.6s elapsed=152s
[decide] 2026-12-05 20:19:17 joint9_e10/on put_back_block seed=4300094 frame=224/500 hist=3 policy=0.6s elapsed=180s
[decide] 2026-12-05 20:19:42 joint9_e10/on put_back_block seed=4300094 frame=256/500 hist=3 policy=0.7s elapsed=204s
[decide] 2026-12-05 20:20:07 joint9_e10/on put_back_block seed=4300094 frame=288/500 hist=3 policy=0.7s elapsed=230s
[decide] 2026-12-05 20:20:32 joint9_e10/on put_back_block seed=4300094 frame=320/500 hist=3 policy=0.6s elapsed=255s
[closed-loop] 2026-12-05 20:20:42 done  joint9_e10/on put_back_block seed=4300094 success=True targets=329/500 reward=1.0 lift=0.1233217716217041  318s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    52     1.00  [0.93,1.00]      1.00    1.00      339        -        -        -    0.8

[summary] 52 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s4.log):
```

[pool] 2026-12-06 03:25:12 exec A100-v23-j9e10-put-s4 GPU 0 
[pool] 2026-12-06 03:25:21 A100-v23-j9e10-put-s4: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s4.md
[queue5] 2026-12-06 04:21:15 A100-v23-j9e10-put-s4: DONE  put_back_block/on n=52 lifted=52 centre=52 pressed=52 stage1=52 regrasp=52 returned=52 success=52 prog=1.00
```

## A100-v23-j9e10-put-s5 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s5.log):
```
[decide] 2026-12-05 20:54:05 joint9_e10/on put_back_block seed=4300085 frame=160/500 hist=3 policy=0.6s elapsed=125s
[decide] 2026-12-05 20:54:30 joint9_e10/on put_back_block seed=4300085 frame=192/500 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-05 20:54:56 joint9_e10/on put_back_block seed=4300085 frame=224/500 hist=3 policy=0.6s elapsed=175s
[decide] 2026-12-05 20:55:20 joint9_e10/on put_back_block seed=4300085 frame=256/500 hist=3 policy=0.6s elapsed=200s
[decide] 2026-12-05 20:55:45 joint9_e10/on put_back_block seed=4300085 frame=288/500 hist=3 policy=0.6s elapsed=225s
[decide] 2026-12-05 20:56:10 joint9_e10/on put_back_block seed=4300085 frame=320/500 hist=3 policy=0.7s elapsed=250s
[closed-loop] 2026-12-05 20:56:34 done  joint9_e10/on put_back_block seed=4300085 success=True targets=348/500 reward=1.0 lift=0.1260511875152588  337s
[closed-loop] 2026-12-05 20:56:34 start joint9_e10/on put_back_block seed=4300095 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300095
[decide] 2026-12-05 20:57:26 joint9_e10/on put_back_block seed=4300095 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 20:57:48 joint9_e10/on put_back_block seed=4300095 frame=32/500 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 20:58:13 joint9_e10/on put_back_block seed=4300095 frame=64/500 hist=3 policy=0.6s elapsed=54s
[decide] 2026-12-05 20:58:37 joint9_e10/on put_back_block seed=4300095 frame=96/500 hist=3 policy=0.7s elapsed=79s
[decide] 2026-12-05 20:59:01 joint9_e10/on put_back_block seed=4300095 frame=128/500 hist=3 policy=0.6s elapsed=102s
[decide] 2026-12-05 20:59:25 joint9_e10/on put_back_block seed=4300095 frame=160/500 hist=3 policy=0.6s elapsed=126s
[decide] 2026-12-05 20:59:49 joint9_e10/on put_back_block seed=4300095 frame=192/500 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-05 21:00:15 joint9_e10/on put_back_block seed=4300095 frame=224/500 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-05 21:00:39 joint9_e10/on put_back_block seed=4300095 frame=256/500 hist=3 policy=0.6s elapsed=200s
[decide] 2026-12-05 21:01:04 joint9_e10/on put_back_block seed=4300095 frame=288/500 hist=3 policy=0.6s elapsed=225s
[decide] 2026-12-05 21:01:29 joint9_e10/on put_back_block seed=4300095 frame=320/500 hist=3 policy=0.7s elapsed=250s
[closed-loop] 2026-12-05 21:01:45 done  joint9_e10/on put_back_block seed=4300095 success=True targets=337/500 reward=1.0 lift=0.12631100416183472  311s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    67     1.00  [0.95,1.00]      1.00    1.00      339        -        -        -    0.8

[summary] 67 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s5.log):
```

[pool] 2026-12-06 04:06:05 exec A100-v23-j9e10-put-s5 GPU 1 
[pool] 2026-12-06 04:06:15 A100-v23-j9e10-put-s5: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s5.md
[queue5] 2026-12-06 05:02:25 A100-v23-j9e10-put-s5: DONE  put_back_block/on n=67 lifted=67 centre=67 pressed=67 stage1=67 regrasp=67 returned=67 success=67 prog=1.00
```

## A100-v23-j9e10-put-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s6.log):
```
[decide] 2026-12-05 21:09:58 joint9_e10/on put_back_block seed=4300086 frame=160/500 hist=3 policy=0.7s elapsed=123s
[decide] 2026-12-05 21:10:23 joint9_e10/on put_back_block seed=4300086 frame=192/500 hist=3 policy=0.6s elapsed=148s
[decide] 2026-12-05 21:10:50 joint9_e10/on put_back_block seed=4300086 frame=224/500 hist=3 policy=0.6s elapsed=175s
[decide] 2026-12-05 21:11:17 joint9_e10/on put_back_block seed=4300086 frame=256/500 hist=3 policy=0.6s elapsed=202s
[decide] 2026-12-05 21:11:43 joint9_e10/on put_back_block seed=4300086 frame=288/500 hist=3 policy=0.6s elapsed=227s
[decide] 2026-12-05 21:12:07 joint9_e10/on put_back_block seed=4300086 frame=320/500 hist=3 policy=0.6s elapsed=251s
[closed-loop] 2026-12-05 21:12:16 done  joint9_e10/on put_back_block seed=4300086 success=True targets=329/500 reward=1.0 lift=0.11987495422363281  301s
[closed-loop] 2026-12-05 21:12:16 start joint9_e10/on put_back_block seed=4300096 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300096
[decide] 2026-12-05 21:13:04 joint9_e10/on put_back_block seed=4300096 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 21:13:26 joint9_e10/on put_back_block seed=4300096 frame=32/500 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 21:13:50 joint9_e10/on put_back_block seed=4300096 frame=64/500 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-05 21:14:15 joint9_e10/on put_back_block seed=4300096 frame=96/500 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-05 21:14:38 joint9_e10/on put_back_block seed=4300096 frame=128/500 hist=3 policy=0.7s elapsed=100s
[decide] 2026-12-05 21:15:01 joint9_e10/on put_back_block seed=4300096 frame=160/500 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-05 21:15:26 joint9_e10/on put_back_block seed=4300096 frame=192/500 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-05 21:15:52 joint9_e10/on put_back_block seed=4300096 frame=224/500 hist=3 policy=0.6s elapsed=174s
[decide] 2026-12-05 21:16:17 joint9_e10/on put_back_block seed=4300096 frame=256/500 hist=3 policy=0.6s elapsed=199s
[decide] 2026-12-05 21:16:47 joint9_e10/on put_back_block seed=4300096 frame=288/500 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 21:17:11 joint9_e10/on put_back_block seed=4300096 frame=320/500 hist=3 policy=0.6s elapsed=254s
[closed-loop] 2026-12-05 21:17:36 done  joint9_e10/on put_back_block seed=4300096 success=True targets=350/500 reward=1.0 lift=0.11893492937088013  320s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    72     1.00  [0.95,1.00]      1.00    1.00      339        -        -        -    0.7

[summary] 72 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s6.log):
```

[pool] 2026-12-06 04:22:48 exec A100-v23-j9e10-put-s6 GPU 0 
[pool] 2026-12-06 04:22:58 A100-v23-j9e10-put-s6: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s6.md
[queue5] 2026-12-06 05:18:19 A100-v23-j9e10-put-s6: DONE  put_back_block/on n=72 lifted=72 centre=72 pressed=72 stage1=72 regrasp=72 returned=72 success=72 prog=1.00
```

## A100-v23-j9e10-put-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s7.log):
```
[decide] 2026-12-05 21:51:12 joint9_e10/on put_back_block seed=4300087 frame=160/500 hist=3 policy=0.6s elapsed=122s
[decide] 2026-12-05 21:51:37 joint9_e10/on put_back_block seed=4300087 frame=192/500 hist=3 policy=0.7s elapsed=147s
[decide] 2026-12-05 21:52:02 joint9_e10/on put_back_block seed=4300087 frame=224/500 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-05 21:52:27 joint9_e10/on put_back_block seed=4300087 frame=256/500 hist=3 policy=0.6s elapsed=197s
[decide] 2026-12-05 21:52:52 joint9_e10/on put_back_block seed=4300087 frame=288/500 hist=3 policy=0.6s elapsed=222s
[decide] 2026-12-05 21:53:16 joint9_e10/on put_back_block seed=4300087 frame=320/500 hist=3 policy=0.6s elapsed=246s
[closed-loop] 2026-12-05 21:53:32 done  joint9_e10/on put_back_block seed=4300087 success=True targets=337/500 reward=1.0 lift=0.12240272760391235  318s
[closed-loop] 2026-12-05 21:53:32 start joint9_e10/on put_back_block seed=4300097 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300097
[decide] 2026-12-05 21:54:41 joint9_e10/on put_back_block seed=4300097 frame=0/500 hist=0 policy=0.5s elapsed=8s
[decide] 2026-12-05 21:55:03 joint9_e10/on put_back_block seed=4300097 frame=32/500 hist=2 policy=0.6s elapsed=30s
[decide] 2026-12-05 21:55:28 joint9_e10/on put_back_block seed=4300097 frame=64/500 hist=3 policy=0.6s elapsed=55s
[decide] 2026-12-05 21:55:52 joint9_e10/on put_back_block seed=4300097 frame=96/500 hist=3 policy=0.6s elapsed=79s
[decide] 2026-12-05 21:56:15 joint9_e10/on put_back_block seed=4300097 frame=128/500 hist=3 policy=0.6s elapsed=102s
[decide] 2026-12-05 21:56:39 joint9_e10/on put_back_block seed=4300097 frame=160/500 hist=3 policy=0.6s elapsed=126s
[decide] 2026-12-05 21:57:04 joint9_e10/on put_back_block seed=4300097 frame=192/500 hist=3 policy=0.6s elapsed=151s
[decide] 2026-12-05 21:57:30 joint9_e10/on put_back_block seed=4300097 frame=224/500 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-05 21:57:54 joint9_e10/on put_back_block seed=4300097 frame=256/500 hist=3 policy=0.6s elapsed=201s
[decide] 2026-12-05 21:58:19 joint9_e10/on put_back_block seed=4300097 frame=288/500 hist=3 policy=0.6s elapsed=226s
[decide] 2026-12-05 21:58:44 joint9_e10/on put_back_block seed=4300097 frame=320/500 hist=3 policy=0.6s elapsed=251s
[closed-loop] 2026-12-05 21:59:00 done  joint9_e10/on put_back_block seed=4300097 success=True targets=337/500 reward=1.0 lift=0.12763303518295288  328s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    86     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7

[summary] 86 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s7.log):
```

[pool] 2026-12-06 05:03:31 exec A100-v23-j9e10-put-s7 GPU 1 
[pool] 2026-12-06 05:03:41 A100-v23-j9e10-put-s7: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s7.md
[queue5] 2026-12-06 05:59:49 A100-v23-j9e10-put-s7: DONE  put_back_block/on n=87 lifted=87 centre=87 pressed=87 stage1=87 regrasp=87 returned=87 success=87 prog=1.00
```

## A100-v23-j9e10-put-s8 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s8.log):
```
[decide] 2026-12-05 22:07:14 joint9_e10/on put_back_block seed=4300088 frame=160/500 hist=3 policy=0.6s elapsed=121s
[decide] 2026-12-05 22:07:40 joint9_e10/on put_back_block seed=4300088 frame=192/500 hist=3 policy=0.6s elapsed=147s
[decide] 2026-12-05 22:08:05 joint9_e10/on put_back_block seed=4300088 frame=224/500 hist=3 policy=0.7s elapsed=172s
[decide] 2026-12-05 22:08:36 joint9_e10/on put_back_block seed=4300088 frame=256/500 hist=3 policy=0.6s elapsed=203s
[decide] 2026-12-05 22:09:01 joint9_e10/on put_back_block seed=4300088 frame=288/500 hist=3 policy=0.6s elapsed=228s
[decide] 2026-12-05 22:09:25 joint9_e10/on put_back_block seed=4300088 frame=320/500 hist=3 policy=0.6s elapsed=252s
[closed-loop] 2026-12-05 22:09:42 done  joint9_e10/on put_back_block seed=4300088 success=True targets=340/500 reward=1.0 lift=0.12252992391586304  311s
[closed-loop] 2026-12-05 22:09:42 start joint9_e10/on put_back_block seed=4300098 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300098
[decide] 2026-12-05 22:10:45 joint9_e10/on put_back_block seed=4300098 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 22:11:06 joint9_e10/on put_back_block seed=4300098 frame=32/500 hist=2 policy=0.6s elapsed=28s
[decide] 2026-12-05 22:11:29 joint9_e10/on put_back_block seed=4300098 frame=64/500 hist=3 policy=0.6s elapsed=51s
[decide] 2026-12-05 22:11:52 joint9_e10/on put_back_block seed=4300098 frame=96/500 hist=3 policy=0.6s elapsed=74s
[decide] 2026-12-05 22:12:15 joint9_e10/on put_back_block seed=4300098 frame=128/500 hist=3 policy=0.6s elapsed=97s
[decide] 2026-12-05 22:12:39 joint9_e10/on put_back_block seed=4300098 frame=160/500 hist=3 policy=0.6s elapsed=122s
[decide] 2026-12-05 22:13:04 joint9_e10/on put_back_block seed=4300098 frame=192/500 hist=3 policy=0.6s elapsed=147s
[decide] 2026-12-05 22:13:30 joint9_e10/on put_back_block seed=4300098 frame=224/500 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-05 22:13:57 joint9_e10/on put_back_block seed=4300098 frame=256/500 hist=3 policy=0.6s elapsed=200s
[decide] 2026-12-05 22:14:24 joint9_e10/on put_back_block seed=4300098 frame=288/500 hist=3 policy=0.6s elapsed=226s
[decide] 2026-12-05 22:14:47 joint9_e10/on put_back_block seed=4300098 frame=320/500 hist=3 policy=0.6s elapsed=250s
[closed-loop] 2026-12-05 22:15:01 done  joint9_e10/on put_back_block seed=4300098 success=True targets=335/500 reward=1.0 lift=0.12177258729934692  319s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block    92     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7

[summary] 92 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s8.log):
```

[pool] 2026-12-06 05:19:37 exec A100-v23-j9e10-put-s8 GPU 0 
[pool] 2026-12-06 05:19:46 A100-v23-j9e10-put-s8: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s8.md
[queue5] 2026-12-06 06:15:51 A100-v23-j9e10-put-s8: DONE  put_back_block/on n=92 lifted=92 centre=92 pressed=92 stage1=92 regrasp=92 returned=92 success=92 prog=1.00
```

## A100-v23-j9e10-put-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s9.log):
```
[decide] 2026-12-05 22:48:50 joint9_e10/on put_back_block seed=4300089 frame=192/500 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-05 22:49:15 joint9_e10/on put_back_block seed=4300089 frame=224/500 hist=3 policy=0.7s elapsed=175s
[decide] 2026-12-05 22:49:39 joint9_e10/on put_back_block seed=4300089 frame=256/500 hist=3 policy=0.6s elapsed=199s
[decide] 2026-12-05 22:50:05 joint9_e10/on put_back_block seed=4300089 frame=288/500 hist=3 policy=0.6s elapsed=225s
[decide] 2026-12-05 22:50:29 joint9_e10/on put_back_block seed=4300089 frame=320/500 hist=3 policy=0.6s elapsed=249s
[closed-loop] 2026-12-05 22:50:44 done  joint9_e10/on put_back_block seed=4300089 success=True targets=336/500 reward=1.0 lift=0.1172686219215393  326s
[closed-loop] 2026-12-05 22:50:44 start joint9_e10/on put_back_block seed=4300099 target_limit=500 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/put_back_block/seed_4300099
[decide] 2026-12-05 22:51:46 joint9_e10/on put_back_block seed=4300099 frame=0/500 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 22:52:08 joint9_e10/on put_back_block seed=4300099 frame=32/500 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 22:52:32 joint9_e10/on put_back_block seed=4300099 frame=64/500 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-05 22:52:56 joint9_e10/on put_back_block seed=4300099 frame=96/500 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-05 22:53:19 joint9_e10/on put_back_block seed=4300099 frame=128/500 hist=3 policy=0.7s elapsed=101s
[decide] 2026-12-05 22:53:43 joint9_e10/on put_back_block seed=4300099 frame=160/500 hist=3 policy=0.7s elapsed=124s
[decide] 2026-12-05 22:54:08 joint9_e10/on put_back_block seed=4300099 frame=192/500 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-05 22:54:37 joint9_e10/on put_back_block seed=4300099 frame=224/500 hist=3 policy=0.6s elapsed=179s
[decide] 2026-12-05 22:55:02 joint9_e10/on put_back_block seed=4300099 frame=256/500 hist=3 policy=0.6s elapsed=204s
[decide] 2026-12-05 22:55:27 joint9_e10/on put_back_block seed=4300099 frame=288/500 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 22:55:52 joint9_e10/on put_back_block seed=4300099 frame=320/500 hist=3 policy=0.6s elapsed=253s
[closed-loop] 2026-12-05 22:56:11 done  joint9_e10/on put_back_block seed=4300099 success=True targets=342/500 reward=1.0 lift=0.12576431035995483  327s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks        4     1.00  [0.51,1.00]      1.00    1.00      602        -        -        -    0.6

[summary] 104 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-put-s9.log):
```

[pool] 2026-12-06 06:01:02 exec A100-v23-j9e10-put-s9 GPU 1 
[pool] 2026-12-06 06:01:12 A100-v23-j9e10-put-s9: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-put-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s9.md
[queue5] 2026-12-06 06:57:05 A100-v23-j9e10-put-s9: DONE  put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
```

## A100-v23-j9e10-swap-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s0.log):
```
[decide] 2026-12-05 23:45:06 joint9_e10/on swap_blocks seed=4300202 frame=32/1000 hist=2 policy=0.6s elapsed=31s
[decide] 2026-12-05 23:45:31 joint9_e10/on swap_blocks seed=4300202 frame=64/1000 hist=3 policy=0.6s elapsed=56s
[decide] 2026-12-05 23:45:57 joint9_e10/on swap_blocks seed=4300202 frame=96/1000 hist=3 policy=0.6s elapsed=82s
[decide] 2026-12-05 23:46:22 joint9_e10/on swap_blocks seed=4300202 frame=128/1000 hist=3 policy=0.7s elapsed=107s
[decide] 2026-12-05 23:46:45 joint9_e10/on swap_blocks seed=4300202 frame=160/1000 hist=3 policy=0.6s elapsed=130s
[decide] 2026-12-05 23:47:07 joint9_e10/on swap_blocks seed=4300202 frame=192/1000 hist=3 policy=0.6s elapsed=152s
[decide] 2026-12-05 23:47:33 joint9_e10/on swap_blocks seed=4300202 frame=224/1000 hist=3 policy=0.6s elapsed=178s
[decide] 2026-12-05 23:47:58 joint9_e10/on swap_blocks seed=4300202 frame=256/1000 hist=3 policy=0.6s elapsed=203s
[decide] 2026-12-05 23:48:24 joint9_e10/on swap_blocks seed=4300202 frame=288/1000 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 23:48:48 joint9_e10/on swap_blocks seed=4300202 frame=320/1000 hist=3 policy=0.6s elapsed=253s
[decide] 2026-12-05 23:49:10 joint9_e10/on swap_blocks seed=4300202 frame=352/1000 hist=3 policy=0.6s elapsed=275s
[decide] 2026-12-05 23:49:34 joint9_e10/on swap_blocks seed=4300202 frame=384/1000 hist=3 policy=0.7s elapsed=299s
[decide] 2026-12-05 23:50:05 joint9_e10/on swap_blocks seed=4300202 frame=416/1000 hist=3 policy=0.6s elapsed=330s
[decide] 2026-12-05 23:50:32 joint9_e10/on swap_blocks seed=4300202 frame=448/1000 hist=3 policy=0.6s elapsed=357s
[decide] 2026-12-05 23:50:58 joint9_e10/on swap_blocks seed=4300202 frame=480/1000 hist=3 policy=0.6s elapsed=383s
[decide] 2026-12-05 23:51:22 joint9_e10/on swap_blocks seed=4300202 frame=512/1000 hist=3 policy=0.7s elapsed=407s
[decide] 2026-12-05 23:51:45 joint9_e10/on swap_blocks seed=4300202 frame=544/1000 hist=3 policy=0.6s elapsed=430s
[decide] 2026-12-05 23:52:11 joint9_e10/on swap_blocks seed=4300202 frame=576/1000 hist=3 policy=0.6s elapsed=456s
[closed-loop] 2026-12-05 23:52:37 done  joint9_e10/on swap_blocks seed=4300202 success=True targets=604/1000 reward=1.0 lift=0.09971410036087036  535s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       15     0.87  [0.62,0.96]      0.93    0.87      653        -        -        -    0.6

[summary] 115 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s0.log):
```

[pool] 2026-12-06 06:17:05 exec A100-v23-j9e10-swap-s0 GPU 0 
[pool] 2026-12-06 06:17:16 A100-v23-j9e10-swap-s0: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s0.md
[queue5] 2026-12-06 07:53:07 A100-v23-j9e10-swap-s0: DONE  swap_blocks/on n=15 lifted=14 s1=14 s2=14 s3=13 pressed=15 success=13 prog=0.90
```

## A100-v23-j9e10-swap-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s1.log):
```
[decide] 2026-12-06 00:36:38 joint9_e10/on swap_blocks seed=4300204 frame=448/1000 hist=3 policy=0.7s elapsed=347s
[decide] 2026-12-06 00:37:06 joint9_e10/on swap_blocks seed=4300204 frame=480/1000 hist=3 policy=0.6s elapsed=374s
[decide] 2026-12-06 00:37:34 joint9_e10/on swap_blocks seed=4300204 frame=512/1000 hist=3 policy=0.6s elapsed=402s
[decide] 2026-12-06 00:37:56 joint9_e10/on swap_blocks seed=4300204 frame=544/1000 hist=3 policy=0.6s elapsed=424s
[decide] 2026-12-06 00:38:20 joint9_e10/on swap_blocks seed=4300204 frame=576/1000 hist=3 policy=0.6s elapsed=448s
[decide] 2026-12-06 00:38:46 joint9_e10/on swap_blocks seed=4300204 frame=608/1000 hist=3 policy=0.6s elapsed=475s
[decide] 2026-12-06 00:39:12 joint9_e10/on swap_blocks seed=4300204 frame=640/1000 hist=3 policy=0.6s elapsed=500s
[decide] 2026-12-06 00:39:36 joint9_e10/on swap_blocks seed=4300204 frame=672/1000 hist=3 policy=0.6s elapsed=524s
[decide] 2026-12-06 00:40:00 joint9_e10/on swap_blocks seed=4300204 frame=704/1000 hist=3 policy=0.6s elapsed=548s
[decide] 2026-12-06 00:40:22 joint9_e10/on swap_blocks seed=4300204 frame=736/1000 hist=3 policy=0.6s elapsed=571s
[decide] 2026-12-06 00:40:48 joint9_e10/on swap_blocks seed=4300204 frame=768/1000 hist=3 policy=0.6s elapsed=597s
[decide] 2026-12-06 00:41:15 joint9_e10/on swap_blocks seed=4300204 frame=800/1000 hist=3 policy=0.6s elapsed=624s
[decide] 2026-12-06 00:41:42 joint9_e10/on swap_blocks seed=4300204 frame=832/1000 hist=3 policy=0.6s elapsed=650s
[decide] 2026-12-06 00:42:04 joint9_e10/on swap_blocks seed=4300204 frame=864/1000 hist=3 policy=0.6s elapsed=673s
[decide] 2026-12-06 00:42:30 joint9_e10/on swap_blocks seed=4300204 frame=896/1000 hist=3 policy=0.6s elapsed=698s
[decide] 2026-12-06 00:42:57 joint9_e10/on swap_blocks seed=4300204 frame=928/1000 hist=3 policy=0.6s elapsed=725s
[decide] 2026-12-06 00:43:23 joint9_e10/on swap_blocks seed=4300204 frame=960/1000 hist=3 policy=0.6s elapsed=751s
[decide] 2026-12-06 00:43:46 joint9_e10/on swap_blocks seed=4300204 frame=992/1000 hist=3 policy=0.6s elapsed=774s
[closed-loop] 2026-12-06 00:43:54 done  joint9_e10/on swap_blocks seed=4300204 success=False targets=1000/1000 reward=0.0 lift=0.09748417139053345  824s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       24     0.83  [0.64,0.93]      0.96    0.83      682        -        -        -    0.6

[summary] 124 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s1.log):
```

[pool] 2026-12-06 06:57:57 exec A100-v23-j9e10-swap-s1 GPU 1 
[pool] 2026-12-06 06:58:08 A100-v23-j9e10-swap-s1: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s1.md
[queue5] 2026-12-06 08:44:39 A100-v23-j9e10-swap-s1: DONE  swap_blocks/on n=24 lifted=23 s1=23 s2=23 s3=22 pressed=24 success=20 prog=0.92
```

## A100-v23-j9e10-swap-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s2.log):
```
[decide] 2026-12-06 01:38:35 joint9_e10/on swap_blocks seed=4300206 frame=448/1000 hist=3 policy=0.6s elapsed=351s
[decide] 2026-12-06 01:38:59 joint9_e10/on swap_blocks seed=4300206 frame=480/1000 hist=3 policy=0.6s elapsed=375s
[decide] 2026-12-06 01:39:22 joint9_e10/on swap_blocks seed=4300206 frame=512/1000 hist=3 policy=0.6s elapsed=398s
[decide] 2026-12-06 01:39:45 joint9_e10/on swap_blocks seed=4300206 frame=544/1000 hist=3 policy=0.6s elapsed=421s
[decide] 2026-12-06 01:40:11 joint9_e10/on swap_blocks seed=4300206 frame=576/1000 hist=3 policy=0.6s elapsed=447s
[decide] 2026-12-06 01:40:38 joint9_e10/on swap_blocks seed=4300206 frame=608/1000 hist=3 policy=0.6s elapsed=474s
[decide] 2026-12-06 01:41:07 joint9_e10/on swap_blocks seed=4300206 frame=640/1000 hist=3 policy=0.6s elapsed=502s
[decide] 2026-12-06 01:41:36 joint9_e10/on swap_blocks seed=4300206 frame=672/1000 hist=3 policy=0.6s elapsed=532s
[decide] 2026-12-06 01:42:03 joint9_e10/on swap_blocks seed=4300206 frame=704/1000 hist=3 policy=0.6s elapsed=559s
[decide] 2026-12-06 01:42:29 joint9_e10/on swap_blocks seed=4300206 frame=736/1000 hist=3 policy=0.6s elapsed=585s
[decide] 2026-12-06 01:42:57 joint9_e10/on swap_blocks seed=4300206 frame=768/1000 hist=3 policy=0.7s elapsed=612s
[decide] 2026-12-06 01:43:24 joint9_e10/on swap_blocks seed=4300206 frame=800/1000 hist=3 policy=0.6s elapsed=639s
[decide] 2026-12-06 01:43:51 joint9_e10/on swap_blocks seed=4300206 frame=832/1000 hist=3 policy=0.6s elapsed=666s
[decide] 2026-12-06 01:44:18 joint9_e10/on swap_blocks seed=4300206 frame=864/1000 hist=3 policy=0.6s elapsed=693s
[decide] 2026-12-06 01:44:45 joint9_e10/on swap_blocks seed=4300206 frame=896/1000 hist=3 policy=0.6s elapsed=720s
[decide] 2026-12-06 01:45:12 joint9_e10/on swap_blocks seed=4300206 frame=928/1000 hist=3 policy=0.6s elapsed=747s
[decide] 2026-12-06 01:45:38 joint9_e10/on swap_blocks seed=4300206 frame=960/1000 hist=3 policy=0.6s elapsed=773s
[decide] 2026-12-06 01:46:05 joint9_e10/on swap_blocks seed=4300206 frame=992/1000 hist=3 policy=0.6s elapsed=801s
[closed-loop] 2026-12-06 01:46:14 done  joint9_e10/on swap_blocks seed=4300206 success=False targets=1000/1000 reward=0.0 lift=0.09661662578582764  868s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       36     0.81  [0.65,0.90]      0.97    0.81      686        -        -        -    0.6

[summary] 136 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s2.log):
```

[pool] 2026-12-06 07:54:40 exec A100-v23-j9e10-swap-s2 GPU 0 
[pool] 2026-12-06 07:54:49 A100-v23-j9e10-swap-s2: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s2.md
[queue5] 2026-12-06 09:47:17 A100-v23-j9e10-swap-s2: DONE  swap_blocks/on n=36 lifted=35 s1=34 s2=34 s3=31 pressed=36 success=29 prog=0.90
```

## A100-v23-j9e10-swap-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s3.log):
```
[decide] 2026-12-06 02:13:44 joint9_e10/on swap_blocks seed=4300208 frame=448/1000 hist=3 policy=0.6s elapsed=358s
[decide] 2026-12-06 02:14:11 joint9_e10/on swap_blocks seed=4300208 frame=480/1000 hist=3 policy=0.6s elapsed=384s
[decide] 2026-12-06 02:14:36 joint9_e10/on swap_blocks seed=4300208 frame=512/1000 hist=3 policy=0.7s elapsed=410s
[decide] 2026-12-06 02:15:01 joint9_e10/on swap_blocks seed=4300208 frame=544/1000 hist=3 policy=0.6s elapsed=435s
[decide] 2026-12-06 02:15:25 joint9_e10/on swap_blocks seed=4300208 frame=576/1000 hist=3 policy=0.6s elapsed=459s
[decide] 2026-12-06 02:15:47 joint9_e10/on swap_blocks seed=4300208 frame=608/1000 hist=3 policy=0.6s elapsed=481s
[decide] 2026-12-06 02:16:13 joint9_e10/on swap_blocks seed=4300208 frame=640/1000 hist=3 policy=0.6s elapsed=507s
[decide] 2026-12-06 02:16:40 joint9_e10/on swap_blocks seed=4300208 frame=672/1000 hist=3 policy=0.6s elapsed=534s
[decide] 2026-12-06 02:17:04 joint9_e10/on swap_blocks seed=4300208 frame=704/1000 hist=3 policy=0.6s elapsed=558s
[decide] 2026-12-06 02:17:28 joint9_e10/on swap_blocks seed=4300208 frame=736/1000 hist=3 policy=0.6s elapsed=582s
[decide] 2026-12-06 02:17:55 joint9_e10/on swap_blocks seed=4300208 frame=768/1000 hist=3 policy=0.6s elapsed=609s
[decide] 2026-12-06 02:18:21 joint9_e10/on swap_blocks seed=4300208 frame=800/1000 hist=3 policy=0.6s elapsed=635s
[decide] 2026-12-06 02:18:48 joint9_e10/on swap_blocks seed=4300208 frame=832/1000 hist=3 policy=0.6s elapsed=662s
[decide] 2026-12-06 02:19:15 joint9_e10/on swap_blocks seed=4300208 frame=864/1000 hist=3 policy=0.6s elapsed=689s
[decide] 2026-12-06 02:19:38 joint9_e10/on swap_blocks seed=4300208 frame=896/1000 hist=3 policy=0.6s elapsed=712s
[decide] 2026-12-06 02:20:04 joint9_e10/on swap_blocks seed=4300208 frame=928/1000 hist=3 policy=0.7s elapsed=737s
[decide] 2026-12-06 02:20:31 joint9_e10/on swap_blocks seed=4300208 frame=960/1000 hist=3 policy=0.6s elapsed=765s
[decide] 2026-12-06 02:20:56 joint9_e10/on swap_blocks seed=4300208 frame=992/1000 hist=3 policy=0.7s elapsed=790s
[closed-loop] 2026-12-06 02:21:04 done  joint9_e10/on swap_blocks seed=4300208 success=False targets=1000/1000 reward=0.0 lift=0.07519829273223877  853s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       42     0.79  [0.64,0.88]      0.98    0.79      692        -        -        -    0.6

[summary] 142 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s3.log):
```

[pool] 2026-12-06 08:46:07 exec A100-v23-j9e10-swap-s3 GPU 1 
[pool] 2026-12-06 08:46:17 A100-v23-j9e10-swap-s3: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s3.md
[queue5] 2026-12-06 10:22:18 A100-v23-j9e10-swap-s3: DONE  swap_blocks/on n=42 lifted=41 s1=40 s2=39 s3=35 pressed=42 success=33 prog=0.88
```

## A100-v23-j9e10-swap-s4 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s4.log):
```
[decide] 2026-12-06 03:15:49 joint9_e10/on swap_blocks seed=4300209 frame=32/1000 hist=2 policy=0.6s elapsed=30s
[decide] 2026-12-06 03:16:13 joint9_e10/on swap_blocks seed=4300209 frame=64/1000 hist=3 policy=0.6s elapsed=55s
[decide] 2026-12-06 03:16:39 joint9_e10/on swap_blocks seed=4300209 frame=96/1000 hist=3 policy=0.6s elapsed=80s
[decide] 2026-12-06 03:17:04 joint9_e10/on swap_blocks seed=4300209 frame=128/1000 hist=3 policy=0.6s elapsed=106s
[decide] 2026-12-06 03:17:28 joint9_e10/on swap_blocks seed=4300209 frame=160/1000 hist=3 policy=0.6s elapsed=130s
[decide] 2026-12-06 03:17:51 joint9_e10/on swap_blocks seed=4300209 frame=192/1000 hist=3 policy=0.7s elapsed=152s
[decide] 2026-12-06 03:18:17 joint9_e10/on swap_blocks seed=4300209 frame=224/1000 hist=3 policy=0.7s elapsed=178s
[decide] 2026-12-06 03:18:43 joint9_e10/on swap_blocks seed=4300209 frame=256/1000 hist=3 policy=0.6s elapsed=204s
[decide] 2026-12-06 03:19:09 joint9_e10/on swap_blocks seed=4300209 frame=288/1000 hist=3 policy=0.7s elapsed=230s
[decide] 2026-12-06 03:19:35 joint9_e10/on swap_blocks seed=4300209 frame=320/1000 hist=3 policy=0.6s elapsed=256s
[decide] 2026-12-06 03:19:57 joint9_e10/on swap_blocks seed=4300209 frame=352/1000 hist=3 policy=0.6s elapsed=278s
[decide] 2026-12-06 03:20:21 joint9_e10/on swap_blocks seed=4300209 frame=384/1000 hist=3 policy=0.6s elapsed=302s
[decide] 2026-12-06 03:20:46 joint9_e10/on swap_blocks seed=4300209 frame=416/1000 hist=3 policy=0.6s elapsed=328s
[decide] 2026-12-06 03:21:11 joint9_e10/on swap_blocks seed=4300209 frame=448/1000 hist=3 policy=0.6s elapsed=352s
[decide] 2026-12-06 03:21:35 joint9_e10/on swap_blocks seed=4300209 frame=480/1000 hist=3 policy=0.6s elapsed=376s
[decide] 2026-12-06 03:21:58 joint9_e10/on swap_blocks seed=4300209 frame=512/1000 hist=3 policy=0.6s elapsed=400s
[decide] 2026-12-06 03:22:22 joint9_e10/on swap_blocks seed=4300209 frame=544/1000 hist=3 policy=0.6s elapsed=423s
[decide] 2026-12-06 03:22:48 joint9_e10/on swap_blocks seed=4300209 frame=576/1000 hist=3 policy=0.6s elapsed=449s
[closed-loop] 2026-12-06 03:23:06 done  joint9_e10/on swap_blocks seed=4300209 success=True targets=595/1000 reward=1.0 lift=0.10303568840026855  514s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       55     0.82  [0.70,0.90]      0.98    0.82      677        -        -        -    0.6

[summary] 155 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s4.log):
```

[pool] 2026-12-06 09:48:20 exec A100-v23-j9e10-swap-s4 GPU 0 
[pool] 2026-12-06 09:48:30 A100-v23-j9e10-swap-s4: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s4.md
[queue5] 2026-12-06 11:24:35 A100-v23-j9e10-swap-s4: DONE  swap_blocks/on n=55 lifted=54 s1=53 s2=52 s3=47 pressed=55 success=45 prog=0.90
```

## A100-v23-j9e10-swap-s5 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s5.log):
```
[decide] 2026-12-06 03:51:27 joint9_e10/on swap_blocks seed=4300215 frame=64/1000 hist=3 policy=0.6s elapsed=55s
[decide] 2026-12-06 03:51:52 joint9_e10/on swap_blocks seed=4300215 frame=96/1000 hist=3 policy=0.6s elapsed=80s
[decide] 2026-12-06 03:52:16 joint9_e10/on swap_blocks seed=4300215 frame=128/1000 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-06 03:52:38 joint9_e10/on swap_blocks seed=4300215 frame=160/1000 hist=3 policy=0.6s elapsed=127s
[decide] 2026-12-06 03:53:01 joint9_e10/on swap_blocks seed=4300215 frame=192/1000 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-06 03:53:28 joint9_e10/on swap_blocks seed=4300215 frame=224/1000 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-06 03:53:57 joint9_e10/on swap_blocks seed=4300215 frame=256/1000 hist=3 policy=0.6s elapsed=205s
[decide] 2026-12-06 03:54:23 joint9_e10/on swap_blocks seed=4300215 frame=288/1000 hist=3 policy=0.6s elapsed=231s
[decide] 2026-12-06 03:54:49 joint9_e10/on swap_blocks seed=4300215 frame=320/1000 hist=3 policy=0.6s elapsed=257s
[decide] 2026-12-06 03:55:10 joint9_e10/on swap_blocks seed=4300215 frame=352/1000 hist=3 policy=0.7s elapsed=279s
[decide] 2026-12-06 03:55:34 joint9_e10/on swap_blocks seed=4300215 frame=384/1000 hist=3 policy=0.6s elapsed=303s
[decide] 2026-12-06 03:56:01 joint9_e10/on swap_blocks seed=4300215 frame=416/1000 hist=3 policy=0.6s elapsed=329s
[decide] 2026-12-06 03:56:28 joint9_e10/on swap_blocks seed=4300215 frame=448/1000 hist=3 policy=0.6s elapsed=357s
[decide] 2026-12-06 03:56:55 joint9_e10/on swap_blocks seed=4300215 frame=480/1000 hist=3 policy=0.6s elapsed=383s
[decide] 2026-12-06 03:57:20 joint9_e10/on swap_blocks seed=4300215 frame=512/1000 hist=3 policy=0.6s elapsed=408s
[decide] 2026-12-06 03:57:44 joint9_e10/on swap_blocks seed=4300215 frame=544/1000 hist=3 policy=0.7s elapsed=432s
[decide] 2026-12-06 03:58:06 joint9_e10/on swap_blocks seed=4300215 frame=576/1000 hist=3 policy=0.6s elapsed=454s
[decide] 2026-12-06 03:58:32 joint9_e10/on swap_blocks seed=4300215 frame=608/1000 hist=3 policy=0.7s elapsed=480s
[closed-loop] 2026-12-06 03:58:45 done  joint9_e10/on swap_blocks seed=4300215 success=True targets=620/1000 reward=1.0 lift=0.10014426708221436  548s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       63     0.84  [0.73,0.91]      0.98    0.84      667        -        -        -    0.6

[summary] 163 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s5.log):
```

[pool] 2026-12-06 10:23:09 exec A100-v23-j9e10-swap-s5 GPU 1 
[pool] 2026-12-06 10:23:18 A100-v23-j9e10-swap-s5: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s5.md
[queue5] 2026-12-06 12:00:21 A100-v23-j9e10-swap-s5: DONE  swap_blocks/on n=63 lifted=62 s1=61 s2=60 s3=55 pressed=63 success=53 prog=0.92
```

## A100-v23-j9e10-swap-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s6.log):
```
[decide] 2026-12-06 05:08:45 joint9_e10/on swap_blocks seed=4300220 frame=448/1000 hist=3 policy=0.6s elapsed=342s
[decide] 2026-12-06 05:09:09 joint9_e10/on swap_blocks seed=4300220 frame=480/1000 hist=3 policy=0.6s elapsed=367s
[decide] 2026-12-06 05:09:31 joint9_e10/on swap_blocks seed=4300220 frame=512/1000 hist=3 policy=0.6s elapsed=389s
[decide] 2026-12-06 05:09:56 joint9_e10/on swap_blocks seed=4300220 frame=544/1000 hist=3 policy=0.6s elapsed=413s
[decide] 2026-12-06 05:10:23 joint9_e10/on swap_blocks seed=4300220 frame=576/1000 hist=3 policy=0.6s elapsed=440s
[decide] 2026-12-06 05:10:49 joint9_e10/on swap_blocks seed=4300220 frame=608/1000 hist=3 policy=0.6s elapsed=466s
[decide] 2026-12-06 05:11:14 joint9_e10/on swap_blocks seed=4300220 frame=640/1000 hist=3 policy=0.6s elapsed=491s
[decide] 2026-12-06 05:11:38 joint9_e10/on swap_blocks seed=4300220 frame=672/1000 hist=3 policy=0.6s elapsed=515s
[decide] 2026-12-06 05:12:04 joint9_e10/on swap_blocks seed=4300220 frame=704/1000 hist=3 policy=0.6s elapsed=541s
[decide] 2026-12-06 05:12:31 joint9_e10/on swap_blocks seed=4300220 frame=736/1000 hist=3 policy=0.7s elapsed=568s
[decide] 2026-12-06 05:12:58 joint9_e10/on swap_blocks seed=4300220 frame=768/1000 hist=3 policy=0.6s elapsed=595s
[decide] 2026-12-06 05:13:22 joint9_e10/on swap_blocks seed=4300220 frame=800/1000 hist=3 policy=0.6s elapsed=619s
[decide] 2026-12-06 05:13:46 joint9_e10/on swap_blocks seed=4300220 frame=832/1000 hist=3 policy=0.6s elapsed=643s
[decide] 2026-12-06 05:14:13 joint9_e10/on swap_blocks seed=4300220 frame=864/1000 hist=3 policy=0.6s elapsed=670s
[decide] 2026-12-06 05:14:41 joint9_e10/on swap_blocks seed=4300220 frame=896/1000 hist=3 policy=0.7s elapsed=698s
[decide] 2026-12-06 05:15:11 joint9_e10/on swap_blocks seed=4300220 frame=928/1000 hist=3 policy=0.6s elapsed=728s
[decide] 2026-12-06 05:15:38 joint9_e10/on swap_blocks seed=4300220 frame=960/1000 hist=3 policy=0.6s elapsed=755s
[decide] 2026-12-06 05:16:05 joint9_e10/on swap_blocks seed=4300220 frame=992/1000 hist=3 policy=0.6s elapsed=782s
[closed-loop] 2026-12-06 05:16:13 done  joint9_e10/on swap_blocks seed=4300220 success=False targets=1000/1000 reward=0.0 lift=0.00133436918258667  831s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       77     0.79  [0.69,0.87]      0.96    0.79      686        -        -        -    0.6

[summary] 177 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s6.log):
```

[pool] 2026-12-06 11:25:20 exec A100-v23-j9e10-swap-s6 GPU 0 
[pool] 2026-12-06 11:25:29 A100-v23-j9e10-swap-s6: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s6.md
[queue5] 2026-12-06 13:18:16 A100-v23-j9e10-swap-s6: DONE  swap_blocks/on n=77 lifted=74 s1=71 s2=70 s3=64 pressed=77 success=61 prog=0.87
```

## A100-v23-j9e10-swap-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s7.log):
```
[decide] 2026-12-06 05:38:52 joint9_e10/on swap_blocks seed=4300223 frame=448/1000 hist=3 policy=0.7s elapsed=354s
[decide] 2026-12-06 05:39:17 joint9_e10/on swap_blocks seed=4300223 frame=480/1000 hist=3 policy=0.6s elapsed=379s
[decide] 2026-12-06 05:39:42 joint9_e10/on swap_blocks seed=4300223 frame=512/1000 hist=3 policy=0.6s elapsed=404s
[decide] 2026-12-06 05:40:04 joint9_e10/on swap_blocks seed=4300223 frame=544/1000 hist=3 policy=0.6s elapsed=426s
[decide] 2026-12-06 05:40:29 joint9_e10/on swap_blocks seed=4300223 frame=576/1000 hist=3 policy=0.6s elapsed=451s
[decide] 2026-12-06 05:40:56 joint9_e10/on swap_blocks seed=4300223 frame=608/1000 hist=3 policy=0.6s elapsed=478s
[decide] 2026-12-06 05:41:20 joint9_e10/on swap_blocks seed=4300223 frame=640/1000 hist=3 policy=0.6s elapsed=502s
[decide] 2026-12-06 05:41:42 joint9_e10/on swap_blocks seed=4300223 frame=672/1000 hist=3 policy=0.6s elapsed=524s
[decide] 2026-12-06 05:42:08 joint9_e10/on swap_blocks seed=4300223 frame=704/1000 hist=3 policy=0.6s elapsed=550s
[decide] 2026-12-06 05:42:35 joint9_e10/on swap_blocks seed=4300223 frame=736/1000 hist=3 policy=0.6s elapsed=577s
[decide] 2026-12-06 05:43:01 joint9_e10/on swap_blocks seed=4300223 frame=768/1000 hist=3 policy=0.7s elapsed=603s
[decide] 2026-12-06 05:43:28 joint9_e10/on swap_blocks seed=4300223 frame=800/1000 hist=3 policy=0.6s elapsed=630s
[decide] 2026-12-06 05:44:00 joint9_e10/on swap_blocks seed=4300223 frame=832/1000 hist=3 policy=0.6s elapsed=662s
[decide] 2026-12-06 05:44:26 joint9_e10/on swap_blocks seed=4300223 frame=864/1000 hist=3 policy=0.6s elapsed=688s
[decide] 2026-12-06 05:44:52 joint9_e10/on swap_blocks seed=4300223 frame=896/1000 hist=3 policy=0.6s elapsed=714s
[decide] 2026-12-06 05:45:19 joint9_e10/on swap_blocks seed=4300223 frame=928/1000 hist=3 policy=0.6s elapsed=741s
[decide] 2026-12-06 05:45:45 joint9_e10/on swap_blocks seed=4300223 frame=960/1000 hist=3 policy=0.6s elapsed=767s
[decide] 2026-12-06 05:46:10 joint9_e10/on swap_blocks seed=4300223 frame=992/1000 hist=3 policy=0.6s elapsed=792s
[closed-loop] 2026-12-06 05:46:18 done  joint9_e10/on swap_blocks seed=4300223 success=False targets=1000/1000 reward=0.0 lift=0.10237014293670654  842s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       82     0.78  [0.68,0.86]      0.96    0.78      691        -        -        -    0.6

[summary] 182 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s7.log):
```

[pool] 2026-12-06 12:00:49 exec A100-v23-j9e10-swap-s7 GPU 1 
[pool] 2026-12-06 12:00:58 A100-v23-j9e10-swap-s7: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s7.md
[queue5] 2026-12-06 13:48:28 A100-v23-j9e10-swap-s7: DONE  swap_blocks/on n=82 lifted=79 s1=76 s2=74 s3=68 pressed=82 success=64 prog=0.87
```

## A100-v23-j9e10-swap-s8 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s8.log):
```
[decide] 2026-12-06 06:48:50 joint9_e10/on swap_blocks seed=4300224 frame=256/1000 hist=3 policy=0.6s elapsed=207s
[decide] 2026-12-06 06:49:18 joint9_e10/on swap_blocks seed=4300224 frame=288/1000 hist=3 policy=0.6s elapsed=235s
[decide] 2026-12-06 06:49:44 joint9_e10/on swap_blocks seed=4300224 frame=320/1000 hist=3 policy=0.6s elapsed=261s
[decide] 2026-12-06 06:50:12 joint9_e10/on swap_blocks seed=4300224 frame=352/1000 hist=3 policy=0.6s elapsed=289s
[decide] 2026-12-06 06:50:34 joint9_e10/on swap_blocks seed=4300224 frame=384/1000 hist=3 policy=0.6s elapsed=311s
[decide] 2026-12-06 06:50:57 joint9_e10/on swap_blocks seed=4300224 frame=416/1000 hist=3 policy=0.6s elapsed=334s
[decide] 2026-12-06 06:51:23 joint9_e10/on swap_blocks seed=4300224 frame=448/1000 hist=3 policy=0.6s elapsed=360s
[decide] 2026-12-06 06:51:49 joint9_e10/on swap_blocks seed=4300224 frame=480/1000 hist=3 policy=0.6s elapsed=386s
[decide] 2026-12-06 06:52:15 joint9_e10/on swap_blocks seed=4300224 frame=512/1000 hist=3 policy=0.6s elapsed=412s
[decide] 2026-12-06 06:52:41 joint9_e10/on swap_blocks seed=4300224 frame=544/1000 hist=3 policy=0.6s elapsed=438s
[decide] 2026-12-06 06:53:04 joint9_e10/on swap_blocks seed=4300224 frame=576/1000 hist=3 policy=0.6s elapsed=461s
[decide] 2026-12-06 06:53:27 joint9_e10/on swap_blocks seed=4300224 frame=608/1000 hist=3 policy=0.6s elapsed=484s
[decide] 2026-12-06 06:53:53 joint9_e10/on swap_blocks seed=4300224 frame=640/1000 hist=3 policy=0.6s elapsed=509s
[decide] 2026-12-06 06:54:18 joint9_e10/on swap_blocks seed=4300224 frame=672/1000 hist=3 policy=0.6s elapsed=535s
[decide] 2026-12-06 06:54:43 joint9_e10/on swap_blocks seed=4300224 frame=704/1000 hist=3 policy=0.7s elapsed=560s
[decide] 2026-12-06 06:55:07 joint9_e10/on swap_blocks seed=4300224 frame=736/1000 hist=3 policy=0.6s elapsed=584s
[decide] 2026-12-06 06:55:30 joint9_e10/on swap_blocks seed=4300224 frame=768/1000 hist=3 policy=0.7s elapsed=606s
[decide] 2026-12-06 06:55:56 joint9_e10/on swap_blocks seed=4300224 frame=800/1000 hist=3 policy=0.6s elapsed=633s
[closed-loop] 2026-12-06 06:56:09 done  joint9_e10/on swap_blocks seed=4300224 success=True targets=812/1000 reward=1.0 lift=0.09989762306213379  699s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_blocks       96     0.80  [0.71,0.87]      0.97    0.80      684        -        -        -    0.6

[summary] 196 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s8.log):
```

[pool] 2026-12-06 13:18:22 exec A100-v23-j9e10-swap-s8 GPU 0 
[pool] 2026-12-06 13:18:32 A100-v23-j9e10-swap-s8: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s8.md
[queue5] 2026-12-06 14:58:39 A100-v23-j9e10-swap-s8: DONE  swap_blocks/on n=96 lifted=93 s1=90 s2=88 s3=81 pressed=96 success=77 prog=0.89
```

## A100-v23-j9e10-swap-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s9.log):
```
[decide] 2026-12-06 07:18:26 joint9_e10/on swap_blocks seed=4300226 frame=64/1000 hist=3 policy=0.9s elapsed=63s
[decide] 2026-12-06 07:18:54 joint9_e10/on swap_blocks seed=4300226 frame=96/1000 hist=3 policy=1.0s elapsed=92s
[decide] 2026-12-06 07:19:23 joint9_e10/on swap_blocks seed=4300226 frame=128/1000 hist=3 policy=0.9s elapsed=121s
[decide] 2026-12-06 07:19:50 joint9_e10/on swap_blocks seed=4300226 frame=160/1000 hist=3 policy=0.9s elapsed=148s
[decide] 2026-12-06 07:20:14 joint9_e10/on swap_blocks seed=4300226 frame=192/1000 hist=3 policy=1.0s elapsed=172s
[decide] 2026-12-06 07:20:40 joint9_e10/on swap_blocks seed=4300226 frame=224/1000 hist=3 policy=0.8s elapsed=198s
[decide] 2026-12-06 07:21:08 joint9_e10/on swap_blocks seed=4300226 frame=256/1000 hist=3 policy=0.8s elapsed=225s
[decide] 2026-12-06 07:21:34 joint9_e10/on swap_blocks seed=4300226 frame=288/1000 hist=3 policy=0.9s elapsed=252s
[decide] 2026-12-06 07:22:01 joint9_e10/on swap_blocks seed=4300226 frame=320/1000 hist=3 policy=0.9s elapsed=279s
[decide] 2026-12-06 07:22:31 joint9_e10/on swap_blocks seed=4300226 frame=352/1000 hist=3 policy=0.8s elapsed=309s
[decide] 2026-12-06 07:22:56 joint9_e10/on swap_blocks seed=4300226 frame=384/1000 hist=3 policy=0.8s elapsed=333s
[decide] 2026-12-06 07:23:23 joint9_e10/on swap_blocks seed=4300226 frame=416/1000 hist=3 policy=1.0s elapsed=360s
[decide] 2026-12-06 07:23:50 joint9_e10/on swap_blocks seed=4300226 frame=448/1000 hist=3 policy=0.9s elapsed=388s
[decide] 2026-12-06 07:24:18 joint9_e10/on swap_blocks seed=4300226 frame=480/1000 hist=3 policy=0.9s elapsed=416s
[decide] 2026-12-06 07:24:45 joint9_e10/on swap_blocks seed=4300226 frame=512/1000 hist=3 policy=0.9s elapsed=443s
[decide] 2026-12-06 07:25:09 joint9_e10/on swap_blocks seed=4300226 frame=544/1000 hist=3 policy=1.0s elapsed=467s
[decide] 2026-12-06 07:25:37 joint9_e10/on swap_blocks seed=4300226 frame=576/1000 hist=3 policy=0.9s elapsed=495s
[closed-loop] 2026-12-06 07:25:59 done  joint9_e10/on swap_blocks seed=4300226 success=True targets=596/1000 reward=1.0 lift=0.1020851731300354  577s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T             4     1.00  [0.51,1.00]         -    1.00      292        -        -        -    0.7
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 204 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swap-s9.log):
```

[pool] 2026-12-06 13:48:34 exec A100-v23-j9e10-swap-s9 GPU 1 
[pool] 2026-12-06 13:48:44 A100-v23-j9e10-swap-s9: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swap-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s9.md
[queue5] 2026-12-06 15:29:24 A100-v23-j9e10-swap-s9: DONE  swap_blocks/on n=100 lifted=97 s1=94 s2=92 s3=85 pressed=100 success=81 prog=0.89
```

## A100-v23-j9e10-swapT-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s0.log):
```
[decide] 2026-12-06 07:48:13 joint9_e10/on swap_T seed=4300088 frame=160/600 hist=3 policy=0.8s elapsed=158s
[decide] 2026-12-06 07:48:40 joint9_e10/on swap_T seed=4300088 frame=192/600 hist=3 policy=0.8s elapsed=185s
[decide] 2026-12-06 07:49:07 joint9_e10/on swap_T seed=4300088 frame=224/600 hist=3 policy=1.1s elapsed=212s
[decide] 2026-12-06 07:49:34 joint9_e10/on swap_T seed=4300088 frame=256/600 hist=3 policy=0.9s elapsed=239s
[decide] 2026-12-06 07:50:04 joint9_e10/on swap_T seed=4300088 frame=288/600 hist=3 policy=0.8s elapsed=269s
[closed-loop] 2026-12-06 07:50:11 done  joint9_e10/on swap_T seed=4300088 success=True targets=293/600 reward=1.0 lift=None  331s
[closed-loop] 2026-12-06 07:50:11 start joint9_e10/on swap_T seed=4300098 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300098
[decide] 2026-12-06 07:51:38 joint9_e10/on swap_T seed=4300098 frame=0/600 hist=0 policy=0.6s elapsed=11s
[decide] 2026-12-06 07:52:05 joint9_e10/on swap_T seed=4300098 frame=32/600 hist=2 policy=1.0s elapsed=38s
[decide] 2026-12-06 07:52:37 joint9_e10/on swap_T seed=4300098 frame=64/600 hist=3 policy=0.9s elapsed=70s
[decide] 2026-12-06 07:53:09 joint9_e10/on swap_T seed=4300098 frame=96/600 hist=3 policy=0.9s elapsed=102s
[decide] 2026-12-06 07:53:36 joint9_e10/on swap_T seed=4300098 frame=128/600 hist=3 policy=0.9s elapsed=129s
[decide] 2026-12-06 07:54:05 joint9_e10/on swap_T seed=4300098 frame=160/600 hist=3 policy=0.9s elapsed=159s
[decide] 2026-12-06 07:54:34 joint9_e10/on swap_T seed=4300098 frame=192/600 hist=3 policy=0.7s elapsed=187s
[decide] 2026-12-06 07:55:00 joint9_e10/on swap_T seed=4300098 frame=224/600 hist=3 policy=0.8s elapsed=213s
[decide] 2026-12-06 07:55:27 joint9_e10/on swap_T seed=4300098 frame=256/600 hist=3 policy=0.9s elapsed=240s
[decide] 2026-12-06 07:55:56 joint9_e10/on swap_T seed=4300098 frame=288/600 hist=3 policy=0.8s elapsed=269s
[closed-loop] 2026-12-06 07:56:00 done  joint9_e10/on swap_T seed=4300098 success=True targets=289/600 reward=1.0 lift=None  349s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            14     1.00  [0.78,1.00]         -    1.00      291        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 214 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s0.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 15:56:20 A100-v23-j9e10-swapT-s0: DONE  swap_T/on n=14  prog=0.00
```

## A100-v23-j9e10-swapT-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s1.log):
```
[decide] 2026-12-06 08:21:37 joint9_e10/on swap_T seed=4300089 frame=128/600 hist=3 policy=0.9s elapsed=130s
[decide] 2026-12-06 08:22:06 joint9_e10/on swap_T seed=4300089 frame=160/600 hist=3 policy=1.0s elapsed=159s
[decide] 2026-12-06 08:22:34 joint9_e10/on swap_T seed=4300089 frame=192/600 hist=3 policy=0.9s elapsed=187s
[decide] 2026-12-06 08:23:03 joint9_e10/on swap_T seed=4300089 frame=224/600 hist=3 policy=0.9s elapsed=216s
[decide] 2026-12-06 08:23:34 joint9_e10/on swap_T seed=4300089 frame=256/600 hist=3 policy=1.0s elapsed=247s
[closed-loop] 2026-12-06 08:24:01 done  joint9_e10/on swap_T seed=4300089 success=True targets=283/600 reward=1.0 lift=None  347s
[closed-loop] 2026-12-06 08:24:01 start joint9_e10/on swap_T seed=4300099 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300099
[decide] 2026-12-06 08:25:08 joint9_e10/on swap_T seed=4300099 frame=0/600 hist=0 policy=0.8s elapsed=11s
[decide] 2026-12-06 08:25:35 joint9_e10/on swap_T seed=4300099 frame=32/600 hist=2 policy=0.9s elapsed=38s
[decide] 2026-12-06 08:26:08 joint9_e10/on swap_T seed=4300099 frame=64/600 hist=3 policy=0.9s elapsed=72s
[decide] 2026-12-06 08:26:40 joint9_e10/on swap_T seed=4300099 frame=96/600 hist=3 policy=0.9s elapsed=104s
[decide] 2026-12-06 08:27:09 joint9_e10/on swap_T seed=4300099 frame=128/600 hist=3 policy=0.9s elapsed=132s
[decide] 2026-12-06 08:27:38 joint9_e10/on swap_T seed=4300099 frame=160/600 hist=3 policy=0.9s elapsed=161s
[decide] 2026-12-06 08:28:06 joint9_e10/on swap_T seed=4300099 frame=192/600 hist=3 policy=0.9s elapsed=189s
[decide] 2026-12-06 08:28:32 joint9_e10/on swap_T seed=4300099 frame=224/600 hist=3 policy=0.8s elapsed=215s
[decide] 2026-12-06 08:29:02 joint9_e10/on swap_T seed=4300099 frame=256/600 hist=3 policy=0.9s elapsed=245s
[decide] 2026-12-06 08:29:31 joint9_e10/on swap_T seed=4300099 frame=288/600 hist=3 policy=0.9s elapsed=274s
[closed-loop] 2026-12-06 08:29:35 done  joint9_e10/on swap_T seed=4300099 success=True targets=289/600 reward=1.0 lift=None  334s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            24     0.96  [0.80,0.99]         -    0.96      303        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 224 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s1.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 16:30:00 A100-v23-j9e10-swapT-s1: DONE  swap_T/on n=24  prog=0.00
```

## A100-v23-j9e10-swapT-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s2.log):
```
[decide] 2026-12-06 08:59:47 joint9_e10/on swap_T seed=4300090 frame=128/600 hist=3 policy=0.8s elapsed=134s
[decide] 2026-12-06 09:00:16 joint9_e10/on swap_T seed=4300090 frame=160/600 hist=3 policy=0.9s elapsed=163s
[decide] 2026-12-06 09:00:44 joint9_e10/on swap_T seed=4300090 frame=192/600 hist=3 policy=0.9s elapsed=190s
[decide] 2026-12-06 09:01:11 joint9_e10/on swap_T seed=4300090 frame=224/600 hist=3 policy=0.7s elapsed=217s
[decide] 2026-12-06 09:01:37 joint9_e10/on swap_T seed=4300090 frame=256/600 hist=3 policy=0.9s elapsed=243s
[closed-loop] 2026-12-06 09:02:06 done  joint9_e10/on swap_T seed=4300090 success=True targets=286/600 reward=1.0 lift=None  346s
[closed-loop] 2026-12-06 09:02:06 start joint9_e10/on swap_T seed=4300100 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300100
[decide] 2026-12-06 09:03:12 joint9_e10/on swap_T seed=4300100 frame=0/600 hist=0 policy=0.6s elapsed=11s
[decide] 2026-12-06 09:03:38 joint9_e10/on swap_T seed=4300100 frame=32/600 hist=2 policy=0.8s elapsed=38s
[decide] 2026-12-06 09:04:12 joint9_e10/on swap_T seed=4300100 frame=64/600 hist=3 policy=0.9s elapsed=72s
[decide] 2026-12-06 09:04:45 joint9_e10/on swap_T seed=4300100 frame=96/600 hist=3 policy=0.9s elapsed=105s
[decide] 2026-12-06 09:05:13 joint9_e10/on swap_T seed=4300100 frame=128/600 hist=3 policy=0.9s elapsed=133s
[decide] 2026-12-06 09:05:47 joint9_e10/on swap_T seed=4300100 frame=160/600 hist=3 policy=0.8s elapsed=166s
[decide] 2026-12-06 09:06:16 joint9_e10/on swap_T seed=4300100 frame=192/600 hist=3 policy=1.0s elapsed=195s
[decide] 2026-12-06 09:06:43 joint9_e10/on swap_T seed=4300100 frame=224/600 hist=3 policy=0.9s elapsed=223s
[decide] 2026-12-06 09:07:10 joint9_e10/on swap_T seed=4300100 frame=256/600 hist=3 policy=0.8s elapsed=249s
[decide] 2026-12-06 09:07:39 joint9_e10/on swap_T seed=4300100 frame=288/600 hist=3 policy=1.0s elapsed=278s
[closed-loop] 2026-12-06 09:07:53 done  joint9_e10/on swap_T seed=4300100 success=True targets=300/600 reward=1.0 lift=None  347s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            35     0.94  [0.81,0.98]         -    0.94      311        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 235 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s2.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 17:08:20 A100-v23-j9e10-swapT-s2: DONE  swap_T/on n=35  prog=0.00
```

## A100-v23-j9e10-swapT-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s3.log):
```
[decide] 2026-12-06 09:26:17 joint9_e10/on swap_T seed=4300091 frame=160/600 hist=3 policy=0.8s elapsed=159s
[decide] 2026-12-06 09:26:46 joint9_e10/on swap_T seed=4300091 frame=192/600 hist=3 policy=0.7s elapsed=188s
[decide] 2026-12-06 09:27:13 joint9_e10/on swap_T seed=4300091 frame=224/600 hist=3 policy=0.9s elapsed=215s
[decide] 2026-12-06 09:27:39 joint9_e10/on swap_T seed=4300091 frame=256/600 hist=3 policy=0.8s elapsed=241s
[decide] 2026-12-06 09:28:07 joint9_e10/on swap_T seed=4300091 frame=288/600 hist=3 policy=0.8s elapsed=269s
[closed-loop] 2026-12-06 09:28:19 done  joint9_e10/on swap_T seed=4300091 success=True targets=298/600 reward=1.0 lift=None  341s
[closed-loop] 2026-12-06 09:28:19 start joint9_e10/on swap_T seed=4300101 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300101
[decide] 2026-12-06 09:29:36 joint9_e10/on swap_T seed=4300101 frame=0/600 hist=0 policy=0.6s elapsed=11s
[decide] 2026-12-06 09:30:03 joint9_e10/on swap_T seed=4300101 frame=32/600 hist=2 policy=0.8s elapsed=37s
[decide] 2026-12-06 09:30:35 joint9_e10/on swap_T seed=4300101 frame=64/600 hist=3 policy=1.0s elapsed=69s
[decide] 2026-12-06 09:31:07 joint9_e10/on swap_T seed=4300101 frame=96/600 hist=3 policy=1.0s elapsed=102s
[decide] 2026-12-06 09:31:35 joint9_e10/on swap_T seed=4300101 frame=128/600 hist=3 policy=0.9s elapsed=130s
[decide] 2026-12-06 09:32:04 joint9_e10/on swap_T seed=4300101 frame=160/600 hist=3 policy=0.9s elapsed=159s
[decide] 2026-12-06 09:32:33 joint9_e10/on swap_T seed=4300101 frame=192/600 hist=3 policy=0.9s elapsed=187s
[decide] 2026-12-06 09:33:00 joint9_e10/on swap_T seed=4300101 frame=224/600 hist=3 policy=0.9s elapsed=215s
[decide] 2026-12-06 09:33:26 joint9_e10/on swap_T seed=4300101 frame=256/600 hist=3 policy=0.9s elapsed=241s
[decide] 2026-12-06 09:33:55 joint9_e10/on swap_T seed=4300101 frame=288/600 hist=3 policy=0.7s elapsed=269s
[closed-loop] 2026-12-06 09:34:08 done  joint9_e10/on swap_T seed=4300101 success=True targets=299/600 reward=1.0 lift=None  349s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            42     0.93  [0.81,0.98]         -    0.93      315        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 242 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s3.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 17:34:37 A100-v23-j9e10-swapT-s3: DONE  swap_T/on n=42  prog=0.00
```

## A100-v23-j9e10-swapT-s4 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s4.log):
```
[decide] 2026-12-06 10:13:39 joint9_e10/on swap_T seed=4300092 frame=128/600 hist=3 policy=0.8s elapsed=131s
[decide] 2026-12-06 10:14:08 joint9_e10/on swap_T seed=4300092 frame=160/600 hist=3 policy=0.9s elapsed=160s
[decide] 2026-12-06 10:14:37 joint9_e10/on swap_T seed=4300092 frame=192/600 hist=3 policy=0.9s elapsed=189s
[decide] 2026-12-06 10:15:04 joint9_e10/on swap_T seed=4300092 frame=224/600 hist=3 policy=0.8s elapsed=216s
[decide] 2026-12-06 10:15:30 joint9_e10/on swap_T seed=4300092 frame=256/600 hist=3 policy=0.8s elapsed=242s
[decide] 2026-12-06 10:15:57 joint9_e10/on swap_T seed=4300092 frame=288/600 hist=3 policy=0.8s elapsed=269s
[closed-loop] 2026-12-06 10:16:12 done  joint9_e10/on swap_T seed=4300092 success=True targets=302/600 reward=1.0 lift=None  361s
[closed-loop] 2026-12-06 10:16:12 start joint9_e10/on swap_T seed=4300102 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300102
[decide] 2026-12-06 10:17:40 joint9_e10/on swap_T seed=4300102 frame=0/600 hist=0 policy=0.8s elapsed=11s
[decide] 2026-12-06 10:18:07 joint9_e10/on swap_T seed=4300102 frame=32/600 hist=2 policy=0.9s elapsed=38s
[decide] 2026-12-06 10:18:39 joint9_e10/on swap_T seed=4300102 frame=64/600 hist=3 policy=0.9s elapsed=70s
[decide] 2026-12-06 10:19:11 joint9_e10/on swap_T seed=4300102 frame=96/600 hist=3 policy=0.9s elapsed=102s
[decide] 2026-12-06 10:19:38 joint9_e10/on swap_T seed=4300102 frame=128/600 hist=3 policy=0.9s elapsed=129s
[decide] 2026-12-06 10:20:07 joint9_e10/on swap_T seed=4300102 frame=160/600 hist=3 policy=0.9s elapsed=158s
[decide] 2026-12-06 10:20:35 joint9_e10/on swap_T seed=4300102 frame=192/600 hist=3 policy=0.8s elapsed=186s
[decide] 2026-12-06 10:21:02 joint9_e10/on swap_T seed=4300102 frame=224/600 hist=3 policy=0.9s elapsed=213s
[decide] 2026-12-06 10:21:28 joint9_e10/on swap_T seed=4300102 frame=256/600 hist=3 policy=0.9s elapsed=239s
[closed-loop] 2026-12-06 10:21:57 done  joint9_e10/on swap_T seed=4300102 success=True targets=288/600 reward=1.0 lift=None  345s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            56     0.89  [0.79,0.95]         -    0.89      326        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 256 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s4.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 18:22:30 A100-v23-j9e10-swapT-s4: DONE  swap_T/on n=56  prog=0.00
```

## A100-v23-j9e10-swapT-s5 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s5.log):
```
[decide] 2026-12-06 10:31:49 joint9_e10/on swap_T seed=4300093 frame=160/600 hist=3 policy=0.9s elapsed=159s
[decide] 2026-12-06 10:32:17 joint9_e10/on swap_T seed=4300093 frame=192/600 hist=3 policy=0.9s elapsed=188s
[decide] 2026-12-06 10:32:48 joint9_e10/on swap_T seed=4300093 frame=224/600 hist=3 policy=0.7s elapsed=219s
[decide] 2026-12-06 10:33:15 joint9_e10/on swap_T seed=4300093 frame=256/600 hist=3 policy=0.9s elapsed=245s
[decide] 2026-12-06 10:33:42 joint9_e10/on swap_T seed=4300093 frame=288/600 hist=3 policy=0.9s elapsed=273s
[closed-loop] 2026-12-06 10:33:49 done  joint9_e10/on swap_T seed=4300093 success=True targets=293/600 reward=1.0 lift=None  353s
[closed-loop] 2026-12-06 10:33:49 start joint9_e10/on swap_T seed=4300103 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300103
[decide] 2026-12-06 10:34:55 joint9_e10/on swap_T seed=4300103 frame=0/600 hist=0 policy=0.7s elapsed=11s
[decide] 2026-12-06 10:35:22 joint9_e10/on swap_T seed=4300103 frame=32/600 hist=2 policy=1.0s elapsed=38s
[decide] 2026-12-06 10:35:54 joint9_e10/on swap_T seed=4300103 frame=64/600 hist=3 policy=0.9s elapsed=70s
[decide] 2026-12-06 10:36:25 joint9_e10/on swap_T seed=4300103 frame=96/600 hist=3 policy=0.9s elapsed=101s
[decide] 2026-12-06 10:36:53 joint9_e10/on swap_T seed=4300103 frame=128/600 hist=3 policy=0.7s elapsed=128s
[decide] 2026-12-06 10:37:21 joint9_e10/on swap_T seed=4300103 frame=160/600 hist=3 policy=0.9s elapsed=157s
[decide] 2026-12-06 10:37:49 joint9_e10/on swap_T seed=4300103 frame=192/600 hist=3 policy=0.7s elapsed=185s
[decide] 2026-12-06 10:38:16 joint9_e10/on swap_T seed=4300103 frame=224/600 hist=3 policy=0.9s elapsed=212s
[decide] 2026-12-06 10:38:42 joint9_e10/on swap_T seed=4300103 frame=256/600 hist=3 policy=0.7s elapsed=238s
[decide] 2026-12-06 10:39:10 joint9_e10/on swap_T seed=4300103 frame=288/600 hist=3 policy=0.9s elapsed=266s
[closed-loop] 2026-12-06 10:39:15 done  joint9_e10/on swap_T seed=4300103 success=True targets=290/600 reward=1.0 lift=None  326s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            61     0.90  [0.80,0.95]         -    0.90      323        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 261 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s5.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 18:39:50 A100-v23-j9e10-swapT-s5: DONE  swap_T/on n=61  prog=0.00
```

## A100-v23-j9e10-swapT-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s6.log):
```
[decide] 2026-12-06 11:26:37 joint9_e10/on swap_T seed=4300094 frame=288/600 hist=3 policy=0.9s elapsed=272s
[closed-loop] 2026-12-06 11:26:41 done  joint9_e10/on swap_T seed=4300094 success=True targets=290/600 reward=1.0 lift=None  348s
[closed-loop] 2026-12-06 11:26:41 start joint9_e10/on swap_T seed=4300104 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300104
[decide] 2026-12-06 11:28:13 joint9_e10/on swap_T seed=4300104 frame=0/600 hist=0 policy=0.7s elapsed=13s
[decide] 2026-12-06 11:28:43 joint9_e10/on swap_T seed=4300104 frame=32/600 hist=2 policy=0.9s elapsed=43s
[decide] 2026-12-06 11:29:15 joint9_e10/on swap_T seed=4300104 frame=64/600 hist=3 policy=0.9s elapsed=75s
[decide] 2026-12-06 11:29:47 joint9_e10/on swap_T seed=4300104 frame=96/600 hist=3 policy=0.8s elapsed=107s
[decide] 2026-12-06 11:30:15 joint9_e10/on swap_T seed=4300104 frame=128/600 hist=3 policy=0.9s elapsed=135s
[decide] 2026-12-06 11:30:43 joint9_e10/on swap_T seed=4300104 frame=160/600 hist=3 policy=0.8s elapsed=163s
[decide] 2026-12-06 11:31:11 joint9_e10/on swap_T seed=4300104 frame=192/600 hist=3 policy=1.0s elapsed=191s
[decide] 2026-12-06 11:31:38 joint9_e10/on swap_T seed=4300104 frame=224/600 hist=3 policy=0.7s elapsed=218s
[decide] 2026-12-06 11:32:04 joint9_e10/on swap_T seed=4300104 frame=256/600 hist=3 policy=0.8s elapsed=244s
[decide] 2026-12-06 11:32:32 joint9_e10/on swap_T seed=4300104 frame=288/600 hist=3 policy=0.9s elapsed=272s
[decide] 2026-12-06 11:32:58 joint9_e10/on swap_T seed=4300104 frame=320/600 hist=3 policy=0.9s elapsed=298s
[decide] 2026-12-06 11:33:21 joint9_e10/on swap_T seed=4300104 frame=352/600 hist=3 policy=1.0s elapsed=321s
[decide] 2026-12-06 11:33:48 joint9_e10/on swap_T seed=4300104 frame=384/600 hist=3 policy=0.8s elapsed=348s
[decide] 2026-12-06 11:34:17 joint9_e10/on swap_T seed=4300104 frame=416/600 hist=3 policy=0.7s elapsed=377s
[closed-loop] 2026-12-06 11:34:21 done  joint9_e10/on swap_T seed=4300104 success=True targets=417/600 reward=1.0 lift=None  459s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            78     0.88  [0.80,0.94]         -    0.88      329        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 278 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s6.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 19:34:59 A100-v23-j9e10-swapT-s6: DONE  swap_T/on n=78  prog=0.00
```

## A100-v23-j9e10-swapT-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s7.log):
```
[decide] 2026-12-06 11:37:05 joint9_e10/on swap_T seed=4300095 frame=160/600 hist=3 policy=0.9s elapsed=158s
[decide] 2026-12-06 11:37:33 joint9_e10/on swap_T seed=4300095 frame=192/600 hist=3 policy=0.8s elapsed=186s
[decide] 2026-12-06 11:38:01 joint9_e10/on swap_T seed=4300095 frame=224/600 hist=3 policy=0.8s elapsed=214s
[decide] 2026-12-06 11:38:27 joint9_e10/on swap_T seed=4300095 frame=256/600 hist=3 policy=0.9s elapsed=240s
[decide] 2026-12-06 11:38:55 joint9_e10/on swap_T seed=4300095 frame=288/600 hist=3 policy=0.9s elapsed=268s
[closed-loop] 2026-12-06 11:38:59 done  joint9_e10/on swap_T seed=4300095 success=True targets=289/600 reward=1.0 lift=None  326s
[closed-loop] 2026-12-06 11:38:59 start joint9_e10/on swap_T seed=4300105 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300105
[decide] 2026-12-06 11:40:32 joint9_e10/on swap_T seed=4300105 frame=0/600 hist=0 policy=0.7s elapsed=12s
[decide] 2026-12-06 11:41:00 joint9_e10/on swap_T seed=4300105 frame=32/600 hist=2 policy=0.9s elapsed=39s
[decide] 2026-12-06 11:41:32 joint9_e10/on swap_T seed=4300105 frame=64/600 hist=3 policy=0.9s elapsed=71s
[decide] 2026-12-06 11:42:04 joint9_e10/on swap_T seed=4300105 frame=96/600 hist=3 policy=0.9s elapsed=103s
[decide] 2026-12-06 11:42:32 joint9_e10/on swap_T seed=4300105 frame=128/600 hist=3 policy=0.9s elapsed=131s
[decide] 2026-12-06 11:43:01 joint9_e10/on swap_T seed=4300105 frame=160/600 hist=3 policy=0.8s elapsed=161s
[decide] 2026-12-06 11:43:30 joint9_e10/on swap_T seed=4300105 frame=192/600 hist=3 policy=0.8s elapsed=189s
[decide] 2026-12-06 11:43:56 joint9_e10/on swap_T seed=4300105 frame=224/600 hist=3 policy=0.7s elapsed=216s
[decide] 2026-12-06 11:44:23 joint9_e10/on swap_T seed=4300105 frame=256/600 hist=3 policy=0.9s elapsed=242s
[decide] 2026-12-06 11:44:50 joint9_e10/on swap_T seed=4300105 frame=288/600 hist=3 policy=1.0s elapsed=270s
[closed-loop] 2026-12-06 11:44:57 done  joint9_e10/on swap_T seed=4300105 success=True targets=292/600 reward=1.0 lift=None  358s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            80     0.89  [0.80,0.94]         -    0.89      328        -        -        -    0.9
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 280 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s7.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 19:45:40 A100-v23-j9e10-swapT-s7: DONE  swap_T/on n=80  prog=0.00
```

## A100-v23-j9e10-swapT-s8 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s8.log):
```
[decide] 2026-12-06 12:36:49 joint9_e10/on swap_T seed=4300106 frame=64/600 hist=3 policy=0.6s elapsed=68s
[decide] 2026-12-06 12:37:18 joint9_e10/on swap_T seed=4300106 frame=96/600 hist=3 policy=0.6s elapsed=97s
[decide] 2026-12-06 12:37:43 joint9_e10/on swap_T seed=4300106 frame=128/600 hist=3 policy=0.6s elapsed=122s
[decide] 2026-12-06 12:38:10 joint9_e10/on swap_T seed=4300106 frame=160/600 hist=3 policy=0.7s elapsed=148s
[decide] 2026-12-06 12:38:36 joint9_e10/on swap_T seed=4300106 frame=192/600 hist=3 policy=0.6s elapsed=175s
[decide] 2026-12-06 12:39:01 joint9_e10/on swap_T seed=4300106 frame=224/600 hist=3 policy=0.6s elapsed=199s
[decide] 2026-12-06 12:39:25 joint9_e10/on swap_T seed=4300106 frame=256/600 hist=3 policy=0.6s elapsed=224s
[decide] 2026-12-06 12:39:51 joint9_e10/on swap_T seed=4300106 frame=288/600 hist=3 policy=0.6s elapsed=250s
[decide] 2026-12-06 12:40:16 joint9_e10/on swap_T seed=4300106 frame=320/600 hist=3 policy=0.6s elapsed=274s
[decide] 2026-12-06 12:40:37 joint9_e10/on swap_T seed=4300106 frame=352/600 hist=3 policy=0.6s elapsed=296s
[decide] 2026-12-06 12:41:03 joint9_e10/on swap_T seed=4300106 frame=384/600 hist=3 policy=0.6s elapsed=321s
[decide] 2026-12-06 12:41:32 joint9_e10/on swap_T seed=4300106 frame=416/600 hist=3 policy=0.6s elapsed=351s
[decide] 2026-12-06 12:41:58 joint9_e10/on swap_T seed=4300106 frame=448/600 hist=3 policy=0.6s elapsed=376s
[decide] 2026-12-06 12:42:21 joint9_e10/on swap_T seed=4300106 frame=480/600 hist=3 policy=0.6s elapsed=399s
[decide] 2026-12-06 12:42:43 joint9_e10/on swap_T seed=4300106 frame=512/600 hist=3 policy=0.6s elapsed=421s
[decide] 2026-12-06 12:43:06 joint9_e10/on swap_T seed=4300106 frame=544/600 hist=3 policy=0.6s elapsed=445s
[decide] 2026-12-06 12:43:30 joint9_e10/on swap_T seed=4300106 frame=576/600 hist=3 policy=0.6s elapsed=469s
[closed-loop] 2026-12-06 12:43:50 done  joint9_e10/on swap_T seed=4300106 success=False targets=600/600 reward=0.0 lift=None  544s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T            99     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 299 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s8.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 20:44:25 A100-v23-j9e10-swapT-s8: DONE  swap_T/on n=99  prog=0.00
```

## A100-v23-j9e10-swapT-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-swapT-s9.log):
```
[decide] 2026-12-06 12:38:36 joint9_e10/on swap_T seed=4300097 frame=128/600 hist=3 policy=0.7s elapsed=118s
[decide] 2026-12-06 12:39:02 joint9_e10/on swap_T seed=4300097 frame=160/600 hist=3 policy=0.6s elapsed=144s
[decide] 2026-12-06 12:39:29 joint9_e10/on swap_T seed=4300097 frame=192/600 hist=3 policy=0.6s elapsed=171s
[decide] 2026-12-06 12:39:52 joint9_e10/on swap_T seed=4300097 frame=224/600 hist=3 policy=0.6s elapsed=194s
[decide] 2026-12-06 12:40:17 joint9_e10/on swap_T seed=4300097 frame=256/600 hist=3 policy=0.6s elapsed=219s
[closed-loop] 2026-12-06 12:40:40 done  joint9_e10/on swap_T seed=4300097 success=True targets=282/600 reward=1.0 lift=None  283s
[closed-loop] 2026-12-06 12:40:40 start joint9_e10/on swap_T seed=4300107 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/swap_T/seed_4300107
[decide] 2026-12-06 12:41:45 joint9_e10/on swap_T seed=4300107 frame=0/600 hist=0 policy=0.5s elapsed=9s
[decide] 2026-12-06 12:42:09 joint9_e10/on swap_T seed=4300107 frame=32/600 hist=2 policy=0.6s elapsed=33s
[decide] 2026-12-06 12:42:40 joint9_e10/on swap_T seed=4300107 frame=64/600 hist=3 policy=0.6s elapsed=63s
[decide] 2026-12-06 12:43:09 joint9_e10/on swap_T seed=4300107 frame=96/600 hist=3 policy=0.6s elapsed=93s
[decide] 2026-12-06 12:43:34 joint9_e10/on swap_T seed=4300107 frame=128/600 hist=3 policy=0.6s elapsed=118s
[decide] 2026-12-06 12:44:00 joint9_e10/on swap_T seed=4300107 frame=160/600 hist=3 policy=0.6s elapsed=144s
[decide] 2026-12-06 12:44:26 joint9_e10/on swap_T seed=4300107 frame=192/600 hist=3 policy=0.6s elapsed=170s
[decide] 2026-12-06 12:44:50 joint9_e10/on swap_T seed=4300107 frame=224/600 hist=3 policy=0.6s elapsed=194s
[decide] 2026-12-06 12:45:15 joint9_e10/on swap_T seed=4300107 frame=256/600 hist=3 policy=0.6s elapsed=219s
[decide] 2026-12-06 12:45:41 joint9_e10/on swap_T seed=4300107 frame=288/600 hist=3 policy=0.6s elapsed=245s
[closed-loop] 2026-12-06 12:45:46 done  joint9_e10/on swap_T seed=4300107 success=True targets=293/600 reward=1.0 lift=None  306s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 300 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-swapT-s9.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 20:46:19 A100-v23-j9e10-swapT-s9: DONE  swap_T/on n=100  prog=0.00
```

## A100-v23-j9e10-rearr-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s0.log):
```
[decide] 2026-12-06 13:47:47 joint9_e10/on rearrange_blocks seed=4300080 frame=384/700 hist=3 policy=0.6s elapsed=285s
[closed-loop] 2026-12-06 13:48:00 done  joint9_e10/on rearrange_blocks seed=4300080 success=True targets=398/700 reward=1.0 lift=0.12283837795257568  338s
[closed-loop] 2026-12-06 13:48:00 start joint9_e10/on rearrange_blocks seed=4300090 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300090
[decide] 2026-12-06 13:49:02 joint9_e10/on rearrange_blocks seed=4300090 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 13:49:23 joint9_e10/on rearrange_blocks seed=4300090 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 13:49:47 joint9_e10/on rearrange_blocks seed=4300090 frame=64/700 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-06 13:50:11 joint9_e10/on rearrange_blocks seed=4300090 frame=96/700 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-06 13:50:35 joint9_e10/on rearrange_blocks seed=4300090 frame=128/700 hist=3 policy=0.6s elapsed=100s
[decide] 2026-12-06 13:50:58 joint9_e10/on rearrange_blocks seed=4300090 frame=160/700 hist=3 policy=0.7s elapsed=124s
[decide] 2026-12-06 13:51:21 joint9_e10/on rearrange_blocks seed=4300090 frame=192/700 hist=3 policy=0.6s elapsed=147s
[decide] 2026-12-06 13:51:44 joint9_e10/on rearrange_blocks seed=4300090 frame=224/700 hist=3 policy=0.6s elapsed=169s
[decide] 2026-12-06 13:52:06 joint9_e10/on rearrange_blocks seed=4300090 frame=256/700 hist=3 policy=0.6s elapsed=192s
[decide] 2026-12-06 13:52:28 joint9_e10/on rearrange_blocks seed=4300090 frame=288/700 hist=3 policy=0.7s elapsed=213s
[decide] 2026-12-06 13:52:50 joint9_e10/on rearrange_blocks seed=4300090 frame=320/700 hist=3 policy=0.6s elapsed=236s
[decide] 2026-12-06 13:53:13 joint9_e10/on rearrange_blocks seed=4300090 frame=352/700 hist=3 policy=0.6s elapsed=259s
[decide] 2026-12-06 13:53:37 joint9_e10/on rearrange_blocks seed=4300090 frame=384/700 hist=3 policy=0.7s elapsed=283s
[closed-loop] 2026-12-06 13:53:51 done  joint9_e10/on rearrange_blocks seed=4300090 success=True targets=400/700 reward=1.0 lift=0.12544232606887817  351s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  20     0.85  [0.64,0.95]      1.00    0.85      437        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 320 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s0.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 21:54:09 A100-v23-j9e10-rearr-s0: DONE  rearrange_blocks/on n=20  prog=0.00
```

## A100-v23-j9e10-rearr-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s1.log):
```
[decide] 2026-12-06 13:44:34 joint9_e10/on rearrange_blocks seed=4300081 frame=384/700 hist=3 policy=0.6s elapsed=288s
[closed-loop] 2026-12-06 13:44:42 done  joint9_e10/on rearrange_blocks seed=4300081 success=True targets=391/700 reward=1.0 lift=0.12123483419418335  350s
[closed-loop] 2026-12-06 13:44:42 start joint9_e10/on rearrange_blocks seed=4300091 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300091
[decide] 2026-12-06 13:45:42 joint9_e10/on rearrange_blocks seed=4300091 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 13:46:04 joint9_e10/on rearrange_blocks seed=4300091 frame=32/700 hist=2 policy=0.7s elapsed=29s
[decide] 2026-12-06 13:46:28 joint9_e10/on rearrange_blocks seed=4300091 frame=64/700 hist=3 policy=0.7s elapsed=53s
[decide] 2026-12-06 13:46:52 joint9_e10/on rearrange_blocks seed=4300091 frame=96/700 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-06 13:47:16 joint9_e10/on rearrange_blocks seed=4300091 frame=128/700 hist=3 policy=0.6s elapsed=100s
[decide] 2026-12-06 13:47:39 joint9_e10/on rearrange_blocks seed=4300091 frame=160/700 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-06 13:48:01 joint9_e10/on rearrange_blocks seed=4300091 frame=192/700 hist=3 policy=0.6s elapsed=146s
[decide] 2026-12-06 13:48:25 joint9_e10/on rearrange_blocks seed=4300091 frame=224/700 hist=3 policy=0.6s elapsed=170s
[decide] 2026-12-06 13:48:51 joint9_e10/on rearrange_blocks seed=4300091 frame=256/700 hist=3 policy=0.6s elapsed=196s
[decide] 2026-12-06 13:49:12 joint9_e10/on rearrange_blocks seed=4300091 frame=288/700 hist=3 policy=0.6s elapsed=217s
[decide] 2026-12-06 13:49:35 joint9_e10/on rearrange_blocks seed=4300091 frame=320/700 hist=3 policy=0.6s elapsed=240s
[decide] 2026-12-06 13:49:58 joint9_e10/on rearrange_blocks seed=4300091 frame=352/700 hist=3 policy=0.7s elapsed=263s
[decide] 2026-12-06 13:50:22 joint9_e10/on rearrange_blocks seed=4300091 frame=384/700 hist=3 policy=0.6s elapsed=287s
[closed-loop] 2026-12-06 13:50:32 done  joint9_e10/on rearrange_blocks seed=4300091 success=True targets=393/700 reward=1.0 lift=0.12277203798294067  350s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  19     0.84  [0.62,0.94]      1.00    0.84      438        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 319 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s1.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 21:50:50 A100-v23-j9e10-rearr-s1: DONE  rearrange_blocks/on n=19  prog=0.00
```

## A100-v23-j9e10-rearr-s2 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s2.log):
```
[decide] 2026-12-06 14:49:26 joint9_e10/on rearrange_blocks seed=4300082 frame=384/700 hist=3 policy=0.6s elapsed=286s
[closed-loop] 2026-12-06 14:49:36 done  joint9_e10/on rearrange_blocks seed=4300082 success=True targets=393/700 reward=1.0 lift=0.12335634231567383  352s
[closed-loop] 2026-12-06 14:49:36 start joint9_e10/on rearrange_blocks seed=4300092 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300092
[decide] 2026-12-06 14:50:38 joint9_e10/on rearrange_blocks seed=4300092 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 14:51:00 joint9_e10/on rearrange_blocks seed=4300092 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 14:51:24 joint9_e10/on rearrange_blocks seed=4300092 frame=64/700 hist=3 policy=0.6s elapsed=52s
[decide] 2026-12-06 14:51:47 joint9_e10/on rearrange_blocks seed=4300092 frame=96/700 hist=3 policy=0.6s elapsed=75s
[decide] 2026-12-06 14:52:09 joint9_e10/on rearrange_blocks seed=4300092 frame=128/700 hist=3 policy=0.6s elapsed=98s
[decide] 2026-12-06 14:52:31 joint9_e10/on rearrange_blocks seed=4300092 frame=160/700 hist=3 policy=0.6s elapsed=120s
[decide] 2026-12-06 14:52:53 joint9_e10/on rearrange_blocks seed=4300092 frame=192/700 hist=3 policy=0.6s elapsed=141s
[decide] 2026-12-06 14:53:16 joint9_e10/on rearrange_blocks seed=4300092 frame=224/700 hist=3 policy=0.6s elapsed=164s
[decide] 2026-12-06 14:53:42 joint9_e10/on rearrange_blocks seed=4300092 frame=256/700 hist=3 policy=0.6s elapsed=191s
[decide] 2026-12-06 14:54:04 joint9_e10/on rearrange_blocks seed=4300092 frame=288/700 hist=3 policy=0.6s elapsed=213s
[decide] 2026-12-06 14:54:28 joint9_e10/on rearrange_blocks seed=4300092 frame=320/700 hist=3 policy=0.6s elapsed=237s
[decide] 2026-12-06 14:54:53 joint9_e10/on rearrange_blocks seed=4300092 frame=352/700 hist=3 policy=0.6s elapsed=261s
[decide] 2026-12-06 14:55:17 joint9_e10/on rearrange_blocks seed=4300092 frame=384/700 hist=3 policy=0.6s elapsed=285s
[closed-loop] 2026-12-06 14:55:19 done  joint9_e10/on rearrange_blocks seed=4300092 success=True targets=385/700 reward=1.0 lift=0.12589913606643677  343s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  39     0.87  [0.73,0.94]      1.00    0.87      430        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 339 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s2.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 22:55:43 A100-v23-j9e10-rearr-s2: DONE  rearrange_blocks/on n=39  prog=0.00
```

## A100-v23-j9e10-rearr-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s3.log):
```
[decide] 2026-12-06 14:56:25 joint9_e10/on rearrange_blocks seed=4300093 frame=192/700 hist=3 policy=0.6s elapsed=143s
[decide] 2026-12-06 14:56:49 joint9_e10/on rearrange_blocks seed=4300093 frame=224/700 hist=3 policy=0.6s elapsed=167s
[decide] 2026-12-06 14:57:13 joint9_e10/on rearrange_blocks seed=4300093 frame=256/700 hist=3 policy=0.6s elapsed=192s
[decide] 2026-12-06 14:57:37 joint9_e10/on rearrange_blocks seed=4300093 frame=288/700 hist=3 policy=0.7s elapsed=215s
[decide] 2026-12-06 14:57:58 joint9_e10/on rearrange_blocks seed=4300093 frame=320/700 hist=3 policy=0.6s elapsed=237s
[decide] 2026-12-06 14:58:23 joint9_e10/on rearrange_blocks seed=4300093 frame=352/700 hist=3 policy=0.6s elapsed=261s
[decide] 2026-12-06 14:58:48 joint9_e10/on rearrange_blocks seed=4300093 frame=384/700 hist=3 policy=0.7s elapsed=286s
[decide] 2026-12-06 14:59:18 joint9_e10/on rearrange_blocks seed=4300093 frame=416/700 hist=3 policy=0.6s elapsed=316s
[decide] 2026-12-06 14:59:42 joint9_e10/on rearrange_blocks seed=4300093 frame=448/700 hist=3 policy=0.6s elapsed=340s
[decide] 2026-12-06 15:00:04 joint9_e10/on rearrange_blocks seed=4300093 frame=480/700 hist=3 policy=0.6s elapsed=362s
[decide] 2026-12-06 15:00:26 joint9_e10/on rearrange_blocks seed=4300093 frame=512/700 hist=3 policy=0.6s elapsed=384s
[decide] 2026-12-06 15:00:50 joint9_e10/on rearrange_blocks seed=4300093 frame=544/700 hist=3 policy=0.6s elapsed=408s
[decide] 2026-12-06 15:01:14 joint9_e10/on rearrange_blocks seed=4300093 frame=576/700 hist=3 policy=0.6s elapsed=432s
[decide] 2026-12-06 15:01:38 joint9_e10/on rearrange_blocks seed=4300093 frame=608/700 hist=3 policy=0.6s elapsed=456s
[decide] 2026-12-06 15:02:01 joint9_e10/on rearrange_blocks seed=4300093 frame=640/700 hist=3 policy=0.6s elapsed=479s
[decide] 2026-12-06 15:02:22 joint9_e10/on rearrange_blocks seed=4300093 frame=672/700 hist=3 policy=0.7s elapsed=501s
[closed-loop] 2026-12-06 15:02:45 done  joint9_e10/on rearrange_blocks seed=4300093 success=False targets=700/700 reward=0.0 lift=0.1181408166885376  577s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  40     0.85  [0.71,0.93]      1.00    0.85      437        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 340 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s3.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 23:03:10 A100-v23-j9e10-rearr-s3: DONE  rearrange_blocks/on n=40  prog=0.00
```

## A100-v23-j9e10-rearr-s4 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s4.log):
```
[decide] 2026-12-06 15:50:14 joint9_e10/on rearrange_blocks seed=4300084 frame=352/700 hist=3 policy=0.7s elapsed=265s
[closed-loop] 2026-12-06 15:50:34 done  joint9_e10/on rearrange_blocks seed=4300084 success=True targets=376/700 reward=1.0 lift=0.12140434980392456  340s
[closed-loop] 2026-12-06 15:50:34 start joint9_e10/on rearrange_blocks seed=4300094 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300094
[decide] 2026-12-06 15:51:36 joint9_e10/on rearrange_blocks seed=4300094 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 15:51:58 joint9_e10/on rearrange_blocks seed=4300094 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 15:52:23 joint9_e10/on rearrange_blocks seed=4300094 frame=64/700 hist=3 policy=0.6s elapsed=54s
[decide] 2026-12-06 15:52:50 joint9_e10/on rearrange_blocks seed=4300094 frame=96/700 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-06 15:53:12 joint9_e10/on rearrange_blocks seed=4300094 frame=128/700 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-06 15:53:35 joint9_e10/on rearrange_blocks seed=4300094 frame=160/700 hist=3 policy=0.6s elapsed=126s
[decide] 2026-12-06 15:53:57 joint9_e10/on rearrange_blocks seed=4300094 frame=192/700 hist=3 policy=0.6s elapsed=148s
[decide] 2026-12-06 15:54:19 joint9_e10/on rearrange_blocks seed=4300094 frame=224/700 hist=3 policy=0.6s elapsed=170s
[decide] 2026-12-06 15:54:41 joint9_e10/on rearrange_blocks seed=4300094 frame=256/700 hist=3 policy=0.7s elapsed=192s
[decide] 2026-12-06 15:55:03 joint9_e10/on rearrange_blocks seed=4300094 frame=288/700 hist=3 policy=0.6s elapsed=214s
[decide] 2026-12-06 15:55:27 joint9_e10/on rearrange_blocks seed=4300094 frame=320/700 hist=3 policy=0.6s elapsed=238s
[decide] 2026-12-06 15:55:52 joint9_e10/on rearrange_blocks seed=4300094 frame=352/700 hist=3 policy=0.6s elapsed=263s
[decide] 2026-12-06 15:56:16 joint9_e10/on rearrange_blocks seed=4300094 frame=384/700 hist=3 policy=0.6s elapsed=287s
[closed-loop] 2026-12-06 15:56:26 done  joint9_e10/on rearrange_blocks seed=4300094 success=True targets=393/700 reward=1.0 lift=0.12231951951980591  352s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  58     0.90  [0.79,0.95]      1.00    0.90      421        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 358 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s4.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 23:56:55 A100-v23-j9e10-rearr-s4: DONE  rearrange_blocks/on n=58  prog=0.00
```

## A100-v23-j9e10-rearr-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s5.log):
```
[decide] 2026-12-06 16:01:18 joint9_e10/on rearrange_blocks seed=4300085 frame=672/700 hist=3 policy=0.6s elapsed=504s
[closed-loop] 2026-12-06 16:01:41 done  joint9_e10/on rearrange_blocks seed=4300085 success=False targets=700/700 reward=0.0 lift=0.12488377094268799  583s
[closed-loop] 2026-12-06 16:01:41 start joint9_e10/on rearrange_blocks seed=4300095 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300095
[decide] 2026-12-06 16:02:44 joint9_e10/on rearrange_blocks seed=4300095 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 16:03:06 joint9_e10/on rearrange_blocks seed=4300095 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 16:03:29 joint9_e10/on rearrange_blocks seed=4300095 frame=64/700 hist=3 policy=0.7s elapsed=53s
[decide] 2026-12-06 16:03:54 joint9_e10/on rearrange_blocks seed=4300095 frame=96/700 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-06 16:04:17 joint9_e10/on rearrange_blocks seed=4300095 frame=128/700 hist=3 policy=0.6s elapsed=101s
[decide] 2026-12-06 16:04:42 joint9_e10/on rearrange_blocks seed=4300095 frame=160/700 hist=3 policy=0.6s elapsed=125s
[decide] 2026-12-06 16:05:04 joint9_e10/on rearrange_blocks seed=4300095 frame=192/700 hist=3 policy=0.6s elapsed=148s
[decide] 2026-12-06 16:05:27 joint9_e10/on rearrange_blocks seed=4300095 frame=224/700 hist=3 policy=0.6s elapsed=171s
[decide] 2026-12-06 16:05:49 joint9_e10/on rearrange_blocks seed=4300095 frame=256/700 hist=3 policy=0.6s elapsed=193s
[decide] 2026-12-06 16:06:11 joint9_e10/on rearrange_blocks seed=4300095 frame=288/700 hist=3 policy=0.6s elapsed=215s
[decide] 2026-12-06 16:06:34 joint9_e10/on rearrange_blocks seed=4300095 frame=320/700 hist=3 policy=0.6s elapsed=238s
[decide] 2026-12-06 16:06:57 joint9_e10/on rearrange_blocks seed=4300095 frame=352/700 hist=3 policy=0.6s elapsed=261s
[decide] 2026-12-06 16:07:21 joint9_e10/on rearrange_blocks seed=4300095 frame=384/700 hist=3 policy=0.6s elapsed=285s
[closed-loop] 2026-12-06 16:07:31 done  joint9_e10/on rearrange_blocks seed=4300095 success=True targets=393/700 reward=1.0 lift=0.12534475326538086  349s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  60     0.88  [0.78,0.94]      1.00    0.88      425        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 360 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s5.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-07 00:08:02 A100-v23-j9e10-rearr-s5: DONE  rearrange_blocks/on n=60  prog=0.00
```

## A100-v23-j9e10-rearr-s6 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s6.log):
```
[decide] 2026-12-06 16:59:33 joint9_e10/on rearrange_blocks seed=4300086 frame=384/700 hist=3 policy=0.6s elapsed=288s
[closed-loop] 2026-12-06 16:59:40 done  joint9_e10/on rearrange_blocks seed=4300086 success=True targets=392/700 reward=1.0 lift=0.12284374237060547  338s
[closed-loop] 2026-12-06 16:59:40 start joint9_e10/on rearrange_blocks seed=4300096 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300096
[decide] 2026-12-06 17:00:42 joint9_e10/on rearrange_blocks seed=4300096 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 17:01:04 joint9_e10/on rearrange_blocks seed=4300096 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 17:01:28 joint9_e10/on rearrange_blocks seed=4300096 frame=64/700 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-06 17:01:52 joint9_e10/on rearrange_blocks seed=4300096 frame=96/700 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-06 17:02:20 joint9_e10/on rearrange_blocks seed=4300096 frame=128/700 hist=3 policy=0.6s elapsed=106s
[decide] 2026-12-06 17:02:44 joint9_e10/on rearrange_blocks seed=4300096 frame=160/700 hist=3 policy=0.6s elapsed=129s
[decide] 2026-12-06 17:03:05 joint9_e10/on rearrange_blocks seed=4300096 frame=192/700 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-06 17:03:28 joint9_e10/on rearrange_blocks seed=4300096 frame=224/700 hist=3 policy=0.6s elapsed=173s
[decide] 2026-12-06 17:03:50 joint9_e10/on rearrange_blocks seed=4300096 frame=256/700 hist=3 policy=0.6s elapsed=195s
[decide] 2026-12-06 17:04:11 joint9_e10/on rearrange_blocks seed=4300096 frame=288/700 hist=3 policy=0.7s elapsed=216s
[decide] 2026-12-06 17:04:34 joint9_e10/on rearrange_blocks seed=4300096 frame=320/700 hist=3 policy=0.7s elapsed=239s
[decide] 2026-12-06 17:04:57 joint9_e10/on rearrange_blocks seed=4300096 frame=352/700 hist=3 policy=0.7s elapsed=262s
[decide] 2026-12-06 17:05:22 joint9_e10/on rearrange_blocks seed=4300096 frame=384/700 hist=3 policy=0.6s elapsed=287s
[closed-loop] 2026-12-06 17:05:25 done  joint9_e10/on rearrange_blocks seed=4300096 success=True targets=385/700 reward=1.0 lift=0.12388449907302856  345s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  78     0.87  [0.78,0.93]      1.00    0.87      429        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 378 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s6.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-07 01:06:01 A100-v23-j9e10-rearr-s6: DONE  rearrange_blocks/on n=78  prog=0.00
```

## A100-v23-j9e10-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s7.log):
```
[decide] 2026-12-06 17:07:19 joint9_e10/on rearrange_blocks seed=4300087 frame=384/700 hist=3 policy=0.6s elapsed=283s
[closed-loop] 2026-12-06 17:07:29 done  joint9_e10/on rearrange_blocks seed=4300087 success=True targets=393/700 reward=1.0 lift=0.12628889083862305  333s
[closed-loop] 2026-12-06 17:07:29 start joint9_e10/on rearrange_blocks seed=4300097 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300097
[decide] 2026-12-06 17:08:44 joint9_e10/on rearrange_blocks seed=4300097 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 17:09:06 joint9_e10/on rearrange_blocks seed=4300097 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 17:09:31 joint9_e10/on rearrange_blocks seed=4300097 frame=64/700 hist=3 policy=0.7s elapsed=54s
[decide] 2026-12-06 17:09:58 joint9_e10/on rearrange_blocks seed=4300097 frame=96/700 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-06 17:10:20 joint9_e10/on rearrange_blocks seed=4300097 frame=128/700 hist=3 policy=0.6s elapsed=103s
[decide] 2026-12-06 17:10:42 joint9_e10/on rearrange_blocks seed=4300097 frame=160/700 hist=3 policy=0.6s elapsed=125s
[decide] 2026-12-06 17:11:04 joint9_e10/on rearrange_blocks seed=4300097 frame=192/700 hist=3 policy=0.6s elapsed=147s
[decide] 2026-12-06 17:11:26 joint9_e10/on rearrange_blocks seed=4300097 frame=224/700 hist=3 policy=0.6s elapsed=169s
[decide] 2026-12-06 17:11:47 joint9_e10/on rearrange_blocks seed=4300097 frame=256/700 hist=3 policy=0.6s elapsed=191s
[decide] 2026-12-06 17:12:09 joint9_e10/on rearrange_blocks seed=4300097 frame=288/700 hist=3 policy=0.6s elapsed=212s
[decide] 2026-12-06 17:12:33 joint9_e10/on rearrange_blocks seed=4300097 frame=320/700 hist=3 policy=0.6s elapsed=236s
[decide] 2026-12-06 17:12:58 joint9_e10/on rearrange_blocks seed=4300097 frame=352/700 hist=3 policy=0.6s elapsed=261s
[decide] 2026-12-06 17:13:22 joint9_e10/on rearrange_blocks seed=4300097 frame=384/700 hist=3 policy=0.6s elapsed=285s
[closed-loop] 2026-12-06 17:13:38 done  joint9_e10/on rearrange_blocks seed=4300097 success=True targets=401/700 reward=1.0 lift=0.12435150146484375  369s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e10/on           put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      339        -        -        -    0.7
joint9_e10/on           rearrange_blocks  80     0.88  [0.78,0.93]      1.00    0.88      428        -        -        -    0.6
joint9_e10/on           swap_T           100     0.87  [0.79,0.92]         -    0.87      333        -        -        -    0.8
joint9_e10/on           swap_blocks      100     0.81  [0.72,0.87]      0.97    0.81      681        -        -        -    0.6

[summary] 380 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s7.log):
```
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/migration/raid_runtime_v1/payload/memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-07 01:14:14 A100-v23-j9e10-rearr-s7: DONE  rearrange_blocks/on n=80  prog=0.00
```

## A100-v23-j9e10-rearr-s8 (running, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s8.log):
```
[decide] 2026-12-06 17:29:21 joint9_e10/on rearrange_blocks seed=4300028 frame=640/700 hist=3 policy=0.6s elapsed=475s
[decide] 2026-12-06 17:29:46 joint9_e10/on rearrange_blocks seed=4300028 frame=672/700 hist=3 policy=0.6s elapsed=500s
[closed-loop] 2026-12-06 17:30:09 done  joint9_e10/on rearrange_blocks seed=4300028 success=False targets=700/700 reward=0.0 lift=0.1214979887008667  576s
[closed-loop] 2026-12-06 17:30:09 start joint9_e10/on rearrange_blocks seed=4300038 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300038
[decide] 2026-12-06 17:31:11 joint9_e10/on rearrange_blocks seed=4300038 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 17:31:33 joint9_e10/on rearrange_blocks seed=4300038 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 17:31:57 joint9_e10/on rearrange_blocks seed=4300038 frame=64/700 hist=3 policy=0.6s elapsed=53s
[decide] 2026-12-06 17:32:20 joint9_e10/on rearrange_blocks seed=4300038 frame=96/700 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-06 17:32:44 joint9_e10/on rearrange_blocks seed=4300038 frame=128/700 hist=3 policy=0.7s elapsed=100s
[decide] 2026-12-06 17:33:07 joint9_e10/on rearrange_blocks seed=4300038 frame=160/700 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-06 17:33:29 joint9_e10/on rearrange_blocks seed=4300038 frame=192/700 hist=3 policy=0.7s elapsed=145s
[decide] 2026-12-06 17:33:56 joint9_e10/on rearrange_blocks seed=4300038 frame=224/700 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-06 17:34:17 joint9_e10/on rearrange_blocks seed=4300038 frame=256/700 hist=3 policy=0.6s elapsed=194s
[decide] 2026-12-06 17:34:39 joint9_e10/on rearrange_blocks seed=4300038 frame=288/700 hist=3 policy=0.6s elapsed=216s
[decide] 2026-12-06 17:35:02 joint9_e10/on rearrange_blocks seed=4300038 frame=320/700 hist=3 policy=0.6s elapsed=238s
[decide] 2026-12-06 17:35:25 joint9_e10/on rearrange_blocks seed=4300038 frame=352/700 hist=3 policy=0.6s elapsed=261s
[closed-loop] 2026-12-06 17:35:50 done  joint9_e10/on rearrange_blocks seed=4300038 success=True targets=384/700 reward=1.0 lift=0.12305110692977905  342s
[closed-loop] 2026-12-06 17:35:50 start joint9_e10/on rearrange_blocks seed=4300048 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300048
[decide] 2026-12-06 17:36:39 joint9_e10/on rearrange_blocks seed=4300048 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 17:37:01 joint9_e10/on rearrange_blocks seed=4300048 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 17:37:24 joint9_e10/on rearrange_blocks seed=4300048 frame=64/700 hist=3 policy=0.6s elapsed=52s
[decide] 2026-12-06 17:37:48 joint9_e10/on rearrange_blocks seed=4300048 frame=96/700 hist=3 policy=0.6s elapsed=77s
[decide] 2026-12-06 17:38:12 joint9_e10/on rearrange_blocks seed=4300048 frame=128/700 hist=3 policy=0.6s elapsed=100s
[decide] 2026-12-06 17:38:35 joint9_e10/on rearrange_blocks seed=4300048 frame=160/700 hist=3 policy=0.6s elapsed=123s
[decide] 2026-12-06 17:38:57 joint9_e10/on rearrange_blocks seed=4300048 frame=192/700 hist=3 policy=0.6s elapsed=145s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s8.log):
```

[pool] 2026-12-07 01:07:16 exec A100-v23-j9e10-rearr-s8 GPU 1 
[pool] 2026-12-07 01:07:25 A100-v23-j9e10-rearr-s8: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s8.log
```

## A100-v23-j9e10-rearr-s9 (running, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s9.log):
```
[decide] 2026-12-06 17:30:40 joint9_e10/on rearrange_blocks seed=4300019 frame=160/700 hist=3 policy=0.6s elapsed=130s
[decide] 2026-12-06 17:31:02 joint9_e10/on rearrange_blocks seed=4300019 frame=192/700 hist=3 policy=0.6s elapsed=151s
[decide] 2026-12-06 17:31:24 joint9_e10/on rearrange_blocks seed=4300019 frame=224/700 hist=3 policy=0.6s elapsed=174s
[decide] 2026-12-06 17:31:46 joint9_e10/on rearrange_blocks seed=4300019 frame=256/700 hist=3 policy=0.6s elapsed=196s
[decide] 2026-12-06 17:32:08 joint9_e10/on rearrange_blocks seed=4300019 frame=288/700 hist=3 policy=0.6s elapsed=218s
[decide] 2026-12-06 17:32:30 joint9_e10/on rearrange_blocks seed=4300019 frame=320/700 hist=3 policy=0.6s elapsed=240s
[decide] 2026-12-06 17:32:54 joint9_e10/on rearrange_blocks seed=4300019 frame=352/700 hist=3 policy=0.6s elapsed=263s
[decide] 2026-12-06 17:33:17 joint9_e10/on rearrange_blocks seed=4300019 frame=384/700 hist=3 policy=0.6s elapsed=287s
[closed-loop] 2026-12-06 17:33:30 done  joint9_e10/on rearrange_blocks seed=4300019 success=True targets=398/700 reward=1.0 lift=0.12243098020553589  365s
[closed-loop] 2026-12-06 17:33:30 start joint9_e10/on rearrange_blocks seed=4300029 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300029
[decide] 2026-12-06 17:34:18 joint9_e10/on rearrange_blocks seed=4300029 frame=0/700 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-06 17:34:40 joint9_e10/on rearrange_blocks seed=4300029 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-06 17:35:04 joint9_e10/on rearrange_blocks seed=4300029 frame=64/700 hist=3 policy=0.7s elapsed=53s
[decide] 2026-12-06 17:35:27 joint9_e10/on rearrange_blocks seed=4300029 frame=96/700 hist=3 policy=0.6s elapsed=76s
[decide] 2026-12-06 17:35:49 joint9_e10/on rearrange_blocks seed=4300029 frame=128/700 hist=3 policy=0.6s elapsed=98s
[decide] 2026-12-06 17:36:17 joint9_e10/on rearrange_blocks seed=4300029 frame=160/700 hist=3 policy=0.6s elapsed=126s
[decide] 2026-12-06 17:36:38 joint9_e10/on rearrange_blocks seed=4300029 frame=192/700 hist=3 policy=0.6s elapsed=147s
[decide] 2026-12-06 17:37:01 joint9_e10/on rearrange_blocks seed=4300029 frame=224/700 hist=3 policy=0.6s elapsed=170s
[decide] 2026-12-06 17:37:22 joint9_e10/on rearrange_blocks seed=4300029 frame=256/700 hist=3 policy=0.6s elapsed=191s
[decide] 2026-12-06 17:37:45 joint9_e10/on rearrange_blocks seed=4300029 frame=288/700 hist=3 policy=0.6s elapsed=214s
[decide] 2026-12-06 17:38:09 joint9_e10/on rearrange_blocks seed=4300029 frame=320/700 hist=3 policy=0.6s elapsed=238s
[decide] 2026-12-06 17:38:34 joint9_e10/on rearrange_blocks seed=4300029 frame=352/700 hist=3 policy=0.6s elapsed=263s
[decide] 2026-12-06 17:38:58 joint9_e10/on rearrange_blocks seed=4300029 frame=384/700 hist=3 policy=0.6s elapsed=287s
[closed-loop] 2026-12-06 17:39:03 done  joint9_e10/on rearrange_blocks seed=4300029 success=True targets=387/700 reward=1.0 lift=0.12049669027328491  333s
[closed-loop] 2026-12-06 17:39:03 start joint9_e10/on rearrange_blocks seed=4300039 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/a100v23/joint9_e10/on/rearrange_blocks/seed_4300039
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-v23-j9e10-rearr-s9.log):
```

[pool] 2026-12-07 01:15:58 exec A100-v23-j9e10-rearr-s9 GPU 0 
[pool] 2026-12-07 01:16:08 A100-v23-j9e10-rearr-s9: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-v23-j9e10-rearr-s9.log
```

## A100-V23-j9e10-desc-putswap (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-V23-j9e10-desc-putswap.log):
```

[queue5] 2026-12-06 21:32:26 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_describe.py a100v23 joint9_e10 put_back_block swap_blocks
[desc] a100v23:joint9_e10 put_back_block: 100/100
[desc] a100v23:joint9_e10 swap_blocks: 81/100
V23 DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A100-V23-j9e10-desc-putswap.log):
```

[pool] 2026-12-06 21:32:16 exec A100-V23-j9e10-desc-putswap GPU None 
[pool] 2026-12-06 21:32:26 A100-V23-j9e10-desc-putswap: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A100-V23-j9e10-desc-putswap.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-V23-j9e10-desc-putswap.md
[queue5] 2026-12-06 21:32:37 A100-V23-j9e10-desc-putswap: PASS  rc=0
```

## verdicts in the last 24.0 h

- A100-v23-j9e10-put-s2: **DONE** (2026-12-06 02:21:08) put_back_block/on n=30 lifted=30 centre=30 pressed=30 stage1=30 regrasp=30 returned=30 success=30 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s2.md
- A100-v23-j9e10-put-s3: **DONE** (2026-12-06 03:23:21) put_back_block/on n=40 lifted=40 centre=40 pressed=40 stage1=40 regrasp=40 returned=40 success=40 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s3.md
- A100-v23-j9e10-put-s4: **DONE** (2026-12-06 04:20:55) put_back_block/on n=52 lifted=52 centre=52 pressed=52 stage1=52 regrasp=52 returned=52 success=52 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s4.md
- A100-v23-j9e10-put-s5: **DONE** (2026-12-06 05:02:01) put_back_block/on n=67 lifted=67 centre=67 pressed=67 stage1=67 regrasp=67 returned=67 success=67 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s5.md
- A100-v23-j9e10-put-s6: **DONE** (2026-12-06 05:17:55) put_back_block/on n=72 lifted=72 centre=72 pressed=72 stage1=72 regrasp=72 returned=72 success=72 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s6.md
- A100-v23-j9e10-put-s7: **DONE** (2026-12-06 05:59:21) put_back_block/on n=87 lifted=87 centre=87 pressed=87 stage1=87 regrasp=87 returned=87 success=87 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s7.md
- A100-v23-j9e10-put-s8: **DONE** (2026-12-06 06:15:22) put_back_block/on n=92 lifted=92 centre=92 pressed=92 stage1=92 regrasp=92 returned=92 success=92 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s8.md
- A100-v23-j9e10-put-s9: **DONE** (2026-12-06 06:56:35) put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-put-s9.md
- A100-v23-j9e10-swap-s0: **DONE** (2026-12-06 07:52:47) swap_blocks/on n=15 lifted=14 s1=14 s2=14 s3=13 pressed=15 success=13 prog=0.90
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s0.md
- A100-v23-j9e10-swap-s1: **DONE** (2026-12-06 08:44:10) swap_blocks/on n=24 lifted=23 s1=23 s2=23 s3=22 pressed=24 success=20 prog=0.92
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s1.md
- A100-v23-j9e10-swap-s2: **DONE** (2026-12-06 09:46:36) swap_blocks/on n=36 lifted=35 s1=34 s2=34 s3=31 pressed=36 success=29 prog=0.90
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s2.md
- A100-v23-j9e10-swap-s3: **DONE** (2026-12-06 10:21:30) swap_blocks/on n=42 lifted=41 s1=40 s2=39 s3=35 pressed=42 success=33 prog=0.88
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s3.md
- A100-v23-j9e10-swap-s4: **DONE** (2026-12-06 11:23:39) swap_blocks/on n=55 lifted=54 s1=53 s2=52 s3=47 pressed=55 success=45 prog=0.90
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s4.md
- A100-v23-j9e10-swap-s5: **DONE** (2026-12-06 11:59:22) swap_blocks/on n=63 lifted=62 s1=61 s2=60 s3=55 pressed=63 success=53 prog=0.92
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s5.md
- A100-v23-j9e10-swap-s6: **DONE** (2026-12-06 13:16:59) swap_blocks/on n=77 lifted=74 s1=71 s2=70 s3=64 pressed=77 success=61 prog=0.87
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s6.md
- A100-v23-j9e10-swap-s7: **DONE** (2026-12-06 13:47:06) swap_blocks/on n=82 lifted=79 s1=76 s2=74 s3=68 pressed=82 success=64 prog=0.87
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s7.md
- A100-v23-j9e10-swap-s8: **DONE** (2026-12-06 14:57:06) swap_blocks/on n=96 lifted=93 s1=90 s2=88 s3=81 pressed=96 success=77 prog=0.89
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s8.md
- A100-v23-j9e10-swap-s9: **DONE** (2026-12-06 15:27:17) swap_blocks/on n=100 lifted=97 s1=94 s2=92 s3=85 pressed=100 success=81 prog=0.89
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-v23-j9e10-swap-s9.md
- A100-v23-j9e10-swapT-s0: **DONE** (2026-12-06 15:56:05) swap_T/on n=14  prog=0.00
- A100-v23-j9e10-swapT-s1: **DONE** (2026-12-06 16:29:45) swap_T/on n=24  prog=0.00
- A100-v23-j9e10-swapT-s2: **DONE** (2026-12-06 17:08:05) swap_T/on n=35  prog=0.00
- A100-v23-j9e10-swapT-s3: **DONE** (2026-12-06 17:34:23) swap_T/on n=42  prog=0.00
- A100-v23-j9e10-swapT-s4: **DONE** (2026-12-06 18:22:15) swap_T/on n=56  prog=0.00
- A100-v23-j9e10-swapT-s5: **DONE** (2026-12-06 18:39:35) swap_T/on n=61  prog=0.00
- A100-v23-j9e10-swapT-s6: **DONE** (2026-12-06 19:34:46) swap_T/on n=78  prog=0.00
- A100-v23-j9e10-swapT-s7: **DONE** (2026-12-06 19:45:25) swap_T/on n=80  prog=0.00
- A100-v23-j9e10-swapT-s8: **DONE** (2026-12-06 20:44:15) swap_T/on n=99  prog=0.00
- A100-v23-j9e10-swapT-s9: **DONE** (2026-12-06 20:46:09) swap_T/on n=100  prog=0.00
- A100-v23-j9e10-rearr-s0: **DONE** (2026-12-06 21:53:59) rearrange_blocks/on n=20  prog=0.00
- A100-v23-j9e10-rearr-s1: **DONE** (2026-12-06 21:50:39) rearrange_blocks/on n=19  prog=0.00
- A100-v23-j9e10-rearr-s2: **DONE** (2026-12-06 22:55:33) rearrange_blocks/on n=39  prog=0.00
- A100-v23-j9e10-rearr-s3: **DONE** (2026-12-06 23:03:00) rearrange_blocks/on n=40  prog=0.00
- A100-v23-j9e10-rearr-s4: **DONE** (2026-12-06 23:56:45) rearrange_blocks/on n=58  prog=0.00
- A100-v23-j9e10-rearr-s5: **DONE** (2026-12-07 00:07:52) rearrange_blocks/on n=60  prog=0.00
- A100-v23-j9e10-rearr-s6: **DONE** (2026-12-07 01:05:51) rearrange_blocks/on n=78  prog=0.00
- A100-v23-j9e10-rearr-s7: **DONE** (2026-12-07 01:14:04) rearrange_blocks/on n=80  prog=0.00
- A100-V23-j9e10-desc-putswap: **PASS** (2026-12-06 21:32:27) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A100-V23-j9e10-desc-putswap.md

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-05 23:06:34 A100-v23-j9e10-put-s0: started on GPU 0 (attempt 1, exec pid 1506027)
[pool] 2026-12-06 00:10:11 A100-v23-j9e10-put-s1: started on GPU 0 (attempt 1, exec pid 1509526)
[pool] 2026-12-06 01:16:09 A100-v23-j9e10-put-s2: started on GPU 0 (attempt 1, exec pid 1513247)
[pool] 2026-12-06 02:22:47 A100-v23-j9e10-put-s3: started on GPU 0 (attempt 1, exec pid 1516747)
[pool] 2026-12-06 03:25:12 A100-v23-j9e10-put-s4: started on GPU 0 (attempt 1, exec pid 1520255)
[pool] 2026-12-06 04:06:05 A100-v23-j9e10-put-s5: started on GPU 1 (attempt 1, exec pid 1522862)
[pool] 2026-12-06 04:22:48 A100-v23-j9e10-put-s6: started on GPU 0 (attempt 1, exec pid 1524669)
[pool] 2026-12-06 05:03:31 A100-v23-j9e10-put-s7: started on GPU 1 (attempt 1, exec pid 1529202)
[pool] 2026-12-06 05:19:37 A100-v23-j9e10-put-s8: started on GPU 0 (attempt 1, exec pid 1531008)
[pool] 2026-12-06 06:01:02 A100-v23-j9e10-put-s9: started on GPU 1 (attempt 1, exec pid 1535542)
[pool] 2026-12-06 06:17:05 A100-v23-j9e10-swap-s0: started on GPU 0 (attempt 1, exec pid 1537103)
[pool] 2026-12-06 06:57:57 A100-v23-j9e10-swap-s1: started on GPU 1 (attempt 1, exec pid 1541091)
[pool] 2026-12-06 07:54:40 A100-v23-j9e10-swap-s2: started on GPU 0 (attempt 1, exec pid 1544885)
[pool] 2026-12-06 08:46:07 A100-v23-j9e10-swap-s3: started on GPU 1 (attempt 1, exec pid 1547886)
[pool] 2026-12-06 09:48:20 A100-v23-j9e10-swap-s4: started on GPU 0 (attempt 1, exec pid 1551958)
[pool] 2026-12-06 10:23:09 A100-v23-j9e10-swap-s5: started on GPU 1 (attempt 1, exec pid 1554376)
[pool] 2026-12-06 11:25:20 A100-v23-j9e10-swap-s6: started on GPU 0 (attempt 1, exec pid 1558951)
[pool] 2026-12-06 12:00:49 A100-v23-j9e10-swap-s7: started on GPU 1 (attempt 1, exec pid 1561376)
[pool] 2026-12-06 13:18:22 A100-v23-j9e10-swap-s8: started on GPU 0 (attempt 1, exec pid 1566023)
[pool] 2026-12-06 13:48:34 A100-v23-j9e10-swap-s9: started on GPU 1 (attempt 1, exec pid 1567888)
[pool] 2026-12-06 14:58:50 A100-v23-j9e10-swapT-s0: started on GPU 0 (attempt 1, exec pid 1572833)
[pool] 2026-12-06 15:28:53 A100-v23-j9e10-swapT-s1: started on GPU 1 (attempt 1, exec pid 1575630)
[pool] 2026-12-06 15:58:12 A100-v23-j9e10-swapT-s2: started on GPU 0 (attempt 1, exec pid 1578420)
[pool] 2026-12-06 16:31:37 A100-v23-j9e10-swapT-s3: started on GPU 1 (attempt 1, exec pid 1581874)
[pool] 2026-12-06 17:09:50 A100-v23-j9e10-swapT-s4: started on GPU 0 (attempt 1, exec pid 1585365)
[pool] 2026-12-06 17:36:27 A100-v23-j9e10-swapT-s5: started on GPU 1 (attempt 1, exec pid 1587755)
[pool] 2026-12-06 18:24:06 A100-v23-j9e10-swapT-s6: started on GPU 0 (attempt 1, exec pid 1592364)
[pool] 2026-12-06 18:41:20 A100-v23-j9e10-swapT-s7: started on GPU 1 (attempt 1, exec pid 1593945)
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

disk free: 478G
