# pool5 report 2026-12-13 01:19:36 (GPU18)

```
== pool5 2026-12-13 01:19:36 on GPU18: dispatcher pid 1533 ALIVE (last beat 2026-12-13 01:19:36); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:   6180/46068 MiB,  85% busy  -> A40-v25-press-gen-w0
   GPU 1:   6178/46068 MiB,  80% busy  -> A40-v25-press-gen-w1
   GPU 2:  19161/46068 MiB,  76% busy  -> A40-d24b-joint9_e30-batt-s7
   GPU 3:  19255/46068 MiB,  93% busy  -> A40-d24b-joint9_e30-batt-s6
   GPU 4:   6196/46068 MiB, 100% busy  -> A40-v25-press-gen-w3
   GPU 5:  19161/46068 MiB,  48% busy  -> A40-d24b-joint9_e30-batt-s8
   GPU 6:   5544/46068 MiB,   4% busy  -> A40-v25-press-gen-w2
   GPU 7:  12897/46068 MiB,  21% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   queue5 lane processes: 
   tasks: 5462 done, 26 running, 1065 pending, 255 on hold

RUNNING
  A40-fetch-rearr_pw_long-e60 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_h100_long_s18-e60 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_h100_long-e60 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-swapT_joint3_ow-e30 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_long-e45 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_h100_long_s18-e45 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_h100_long-e45 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-press_dense-e30 shell       GPU None  attempt 1  since 12-12 14:45  [pool]    last write 3 min ago
  A40-fetch-press_evframes-e30 shell       GPU None  attempt 1  since 12-12 14:45  [pool]    last write 3 min ago
  A40-v25-press-gen-w0 shell       GPU 0  attempt 1  since 12-12 15:08  [pool]    last write 2 min ago
  A40-v25-press-gen-w1 shell       GPU 1  attempt 1  since 12-12 15:22  [pool]    last write 7 min ago
  A40-v25-press-gen-w2 shell       GPU 6  attempt 1  since 12-12 15:22  [pool]    last write 7 min ago
  A40-v25-press-gen-w3 shell       GPU 4  attempt 1  since 12-12 15:40  [pool]    last write 9 min ago
  A40-v25-genprogress-2 shell       GPU None  attempt 1  since 12-13 00:36  [pool]    last write 13 min ago
  A40-fetch-joint4_s19-e30 shell       GPU None  attempt 1  since 12-10 12:42  [pool]    last write 5 min ago
  A40-fetch-ar_joint4_s18-e30 shell       GPU None  attempt 1  since 12-10 12:42  [pool]    last write 0 min ago
  A40-fetch-press_g400_s18-e10 shell       GPU None  attempt 1  since 12-11 06:43  [pool]    last write 5 min ago
  A40-fetch-swapT_joint3_ow-e10 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-swapT_joint3_ow-e20 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-fetch-rearr_pw_h100_s19-e30 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 5 min ago
  A40-fetch-rearr_pw_h100_s20-e30 shell       GPU None  attempt 3  since 12-07 14:49  [pool]    last write 0 min ago
  A40-HF-autoprune-loop3 shell       GPU None  attempt 1  since 12-07 14:49  [pool]    last write 20 min ago
  A40-HF-autoprune-loop4 shell       GPU None  attempt 1  since 12-07 14:49  [pool]    last write 12 min ago
  A40-d24b-joint9_e30-batt-s6 closed_loop GPU 3  attempt 1  since 12-13 00:32  [pool]  9/10 episodes  ETA 12-13 01:24 (0.1 h)    last write 0 min ago
  A40-d24b-joint9_e30-batt-s7 closed_loop GPU 2  attempt 1  since 12-13 00:41  [pool]  7/10 episodes  ETA 12-13 01:33 (0.2 h)    last write 0 min ago
  A40-d24b-joint9_e30-batt-s8 closed_loop GPU 5  attempt 1  since 12-13 01:04  [pool]  3/10 episodes  ETA 12-13 01:47 (0.5 h)    last write 0 min ago

QUEUE (pool lanes, in start order)
  A40-fetch-ranking_drop-e30 shell       on hold
  A40-v21-ranking_drop-smoke closed_loop on hold
  A40-v21-ranking_drop-s0 closed_loop on hold
  A40-v21-ranking_drop-s1 closed_loop on hold
  A40-v21-ranking_drop-s2 closed_loop on hold
  A40-v21-ranking_drop-s3 closed_loop on hold
  A40-v21-ranking_drop-s4 closed_loop on hold
  A40-v21-ranking_drop-s5 closed_loop on hold
  A40-v21-ranking_drop-s6 closed_loop on hold
  A40-v21-ranking_drop-s7 closed_loop on hold
  A40-v21-ranking_drop-s8 closed_loop on hold
  A40-v21-ranking_drop-s9 closed_loop on hold
  A40-V21-C24B-verdict shell       on hold
  A40-v22-rearr_pw_long-e60-smoke closed_loop after A40-fetch-rearr_pw_long-e60
  A40-v22-rearr_pw_long-e60-rearr-s0 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s1 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s2 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s3 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s4 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s5 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s6 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s7 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s8 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-v22-rearr_pw_long-e60-rearr-s9 closed_loop after A40-v22-rearr_pw_long-e60-smoke
  A40-V22-C27-verdict shell       after A40-v22-rearr_pw_long-e60-rearr-s0, A40-v22-rearr_pw_long-e60-rearr-s1, A40-v22-rearr_pw_long-e60-rearr-s2, A40-v22-rearr_pw_long-e60-rearr-s3, A40-v22-rearr_pw_long-e60-rearr-s4, A40-v22-rearr_pw_long-e60-rearr-s5, A40-v22-rearr_pw_long-e60-rearr-s6, A40-v22-rearr_pw_long-e60-rearr-s7, A40-v22-rearr_pw_long-e60-rearr-s8, A40-v22-rearr_pw_long-e60-rearr-s9
  A40-V22-C27-gate-r2 shell       after A40-V22-C27-verdict
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s0 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s1 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s2 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s3 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s4 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s5 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s6 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s7 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s8 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long_s18-e60-rearr-s9 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s0 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s1 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s2 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s3 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s4 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s5 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s6 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s7 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s8 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_long-e60-rearr-s9 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s0 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s1 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s2 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s3 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s4 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s5 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s6 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s7 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s8 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_s18-e30-rearr-s9 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s0 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s1 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s2 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s3 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s4 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s5 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s6 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s7 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s8 closed_loop after A40-V22-C27-gate-r2
  A40-v22r2-rearr_pw_rp-e30-rearr-s9 closed_loop after A40-V22-C27-gate-r2
  A40-V22-C27-ext-verdict shell       after A40-v22r2-rearr_pw_long_s18-e60-rearr-s0, A40-v22r2-rearr_pw_long_s18-e60-rearr-s1, A40-v22r2-rearr_pw_long_s18-e60-rearr-s2, A40-v22r2-rearr_pw_long_s18-e60-rearr-s3, A40-v22r2-rearr_pw_long_s18-e60-rearr-s4, A40-v22r2-rearr_pw_long_s18-e60-rearr-s5, A40-v22r2-rearr_pw_long_s18-e60-rearr-s6, A40-v22r2-rearr_pw_long_s18-e60-rearr-s7, A40-v22r2-rearr_pw_long_s18-e60-rearr-s8, A40-v22r2-rearr_pw_long_s18-e60-rearr-s9, A40-v22r2-rearr_pw_long-e60-rearr-s0, A40-v22r2-rearr_pw_long-e60-rearr-s1, A40-v22r2-rearr_pw_long-e60-rearr-s2, A40-v22r2-rearr_pw_long-e60-rearr-s3, A40-v22r2-rearr_pw_long-e60-rearr-s4, A40-v22r2-rearr_pw_long-e60-rearr-s5, A40-v22r2-rearr_pw_long-e60-rearr-s6, A40-v22r2-rearr_pw_long-e60-rearr-s7, A40-v22r2-rearr_pw_long-e60-rearr-s8, A40-v22r2-rearr_pw_long-e60-rearr-s9, A40-v22r2-rearr_pw_s18-e30-rearr-s0, A40-v22r2-rearr_pw_s18-e30-rearr-s1, A40-v22r2-rearr_pw_s18-e30-rearr-s2, A40-v22r2-rearr_pw_s18-e30-rearr-s3, A40-v22r2-rearr_pw_s18-e30-rearr-s4, A40-v22r2-rearr_pw_s18-e30-rearr-s5, A40-v22r2-rearr_pw_s18-e30-rearr-s6, A40-v22r2-rearr_pw_s18-e30-rearr-s7, A40-v22r2-rearr_pw_s18-e30-rearr-s8, A40-v22r2-rearr_pw_s18-e30-rearr-s9, A40-v22r2-rearr_pw_rp-e30-rearr-s0, A40-v22r2-rearr_pw_rp-e30-rearr-s1, A40-v22r2-rearr_pw_rp-e30-rearr-s2, A40-v22r2-rearr_pw_rp-e30-rearr-s3, A40-v22r2-rearr_pw_rp-e30-rearr-s4, A40-v22r2-rearr_pw_rp-e30-rearr-s5, A40-v22r2-rearr_pw_rp-e30-rearr-s6, A40-v22r2-rearr_pw_rp-e30-rearr-s7, A40-v22r2-rearr_pw_rp-e30-rearr-s8, A40-v22r2-rearr_pw_rp-e30-rearr-s9
  A40-v22-rearr_pw_h100_long_s18-e60-smoke closed_loop after A40-fetch-rearr_pw_h100_long_s18-e60
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-v22-rearr_pw_h100_long_s18-e60-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_long_s18-e60-smoke
  A40-V22-C27B-s18   shell       after A40-v22-rearr_pw_h100_long_s18-e60-rearr-s0, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s1, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s2, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s3, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s4, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s5, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s6, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s7, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s8, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s9
  A40-v22-rearr_pw_h100_long-e60-smoke closed_loop after A40-fetch-rearr_pw_h100_long-e60
  A40-v22-rearr_pw_h100_long-e60-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-v22-rearr_pw_h100_long-e60-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_long-e60-smoke
  A40-V22-C27B-verdict shell       after A40-v22-rearr_pw_h100_long-e60-rearr-s0, A40-v22-rearr_pw_h100_long-e60-rearr-s1, A40-v22-rearr_pw_h100_long-e60-rearr-s2, A40-v22-rearr_pw_h100_long-e60-rearr-s3, A40-v22-rearr_pw_h100_long-e60-rearr-s4, A40-v22-rearr_pw_h100_long-e60-rearr-s5, A40-v22-rearr_pw_h100_long-e60-rearr-s6, A40-v22-rearr_pw_h100_long-e60-rearr-s7, A40-v22-rearr_pw_h100_long-e60-rearr-s8, A40-v22-rearr_pw_h100_long-e60-rearr-s9, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s0, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s1, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s2, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s3, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s4, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s5, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s6, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s7, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s8, A40-v22-rearr_pw_h100_long_s18-e60-rearr-s9
  A40-v22-swapT_joint3_ow-e30-smoke closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swapT-s0 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s1 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s2 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s3 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s4 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s5 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s6 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s7 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s8 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-swapT-s9 closed_loop after A40-v22-swapT_joint3_ow-e30-smoke
  A40-v22-swapT_joint3_ow-e30-put-s0 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s1 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s2 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s3 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s4 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s5 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s6 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s7 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s8 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-put-s9 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s0 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s1 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s2 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s3 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s4 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s5 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s6 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s7 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s8 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-v22-swapT_joint3_ow-e30-swap-s9 closed_loop after A40-fetch-swapT_joint3_ow-e30
  A40-V22-C37-verdict shell       after A40-v22-swapT_joint3_ow-e30-swapT-s0, A40-v22-swapT_joint3_ow-e30-swapT-s1, A40-v22-swapT_joint3_ow-e30-swapT-s2, A40-v22-swapT_joint3_ow-e30-swapT-s3, A40-v22-swapT_joint3_ow-e30-swapT-s4, A40-v22-swapT_joint3_ow-e30-swapT-s5, A40-v22-swapT_joint3_ow-e30-swapT-s6, A40-v22-swapT_joint3_ow-e30-swapT-s7, A40-v22-swapT_joint3_ow-e30-swapT-s8, A40-v22-swapT_joint3_ow-e30-swapT-s9, A40-v22-swapT_joint3_ow-e30-put-s0, A40-v22-swapT_joint3_ow-e30-put-s1, A40-v22-swapT_joint3_ow-e30-put-s2, A40-v22-swapT_joint3_ow-e30-put-s3, A40-v22-swapT_joint3_ow-e30-put-s4, A40-v22-swapT_joint3_ow-e30-put-s5, A40-v22-swapT_joint3_ow-e30-put-s6, A40-v22-swapT_joint3_ow-e30-put-s7, A40-v22-swapT_joint3_ow-e30-put-s8, A40-v22-swapT_joint3_ow-e30-put-s9, A40-v22-swapT_joint3_ow-e30-swap-s0, A40-v22-swapT_joint3_ow-e30-swap-s1, A40-v22-swapT_joint3_ow-e30-swap-s2, A40-v22-swapT_joint3_ow-e30-swap-s3, A40-v22-swapT_joint3_ow-e30-swap-s4, A40-v22-swapT_joint3_ow-e30-swap-s5, A40-v22-swapT_joint3_ow-e30-swap-s6, A40-v22-swapT_joint3_ow-e30-swap-s7, A40-v22-swapT_joint3_ow-e30-swap-s8, A40-v22-swapT_joint3_ow-e30-swap-s9
  A40-V22-C37-gate-r2 shell       after A40-V22-C37-verdict
  A40-v22r2-swapT_joint3_ow-e30-swapT-s0 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s1 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s2 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s3 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s4 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s5 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s6 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s7 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s8 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3_ow-e30-swapT-s9 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s0 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s1 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s2 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s3 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s4 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s5 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s6 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s7 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s8 closed_loop after A40-V22-C37-gate-r2
  A40-v22r2-swapT_joint3-e30-swapT-s9 closed_loop after A40-V22-C37-gate-r2
  A40-V22-C37-ext-verdict shell       after A40-v22r2-swapT_joint3_ow-e30-swapT-s0, A40-v22r2-swapT_joint3_ow-e30-swapT-s1, A40-v22r2-swapT_joint3_ow-e30-swapT-s2, A40-v22r2-swapT_joint3_ow-e30-swapT-s3, A40-v22r2-swapT_joint3_ow-e30-swapT-s4, A40-v22r2-swapT_joint3_ow-e30-swapT-s5, A40-v22r2-swapT_joint3_ow-e30-swapT-s6, A40-v22r2-swapT_joint3_ow-e30-swapT-s7, A40-v22r2-swapT_joint3_ow-e30-swapT-s8, A40-v22r2-swapT_joint3_ow-e30-swapT-s9, A40-v22r2-swapT_joint3-e30-swapT-s0, A40-v22r2-swapT_joint3-e30-swapT-s1, A40-v22r2-swapT_joint3-e30-swapT-s2, A40-v22r2-swapT_joint3-e30-swapT-s3, A40-v22r2-swapT_joint3-e30-swapT-s4, A40-v22r2-swapT_joint3-e30-swapT-s5, A40-v22r2-swapT_joint3-e30-swapT-s6, A40-v22r2-swapT_joint3-e30-swapT-s7, A40-v22r2-swapT_joint3-e30-swapT-s8, A40-v22r2-swapT_joint3-e30-swapT-s9
  A40-d8x-long17_x16-a0 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-a1 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-a2 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-a3 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-a4 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-b0 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-b1 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-b2 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-b3 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-b4 closed_loop after A40-fetch-rearr_pw_long-e60
  A40-d8x-long17_x16-report shell       after A40-d8x-long17_x16-a0, A40-d8x-long17_x16-a1, A40-d8x-long17_x16-a2, A40-d8x-long17_x16-a3, A40-d8x-long17_x16-a4, A40-d8x-long17_x16-b0, A40-d8x-long17_x16-b1, A40-d8x-long17_x16-b2, A40-d8x-long17_x16-b3, A40-d8x-long17_x16-b4
  A40-v22-rearr_pw_long-e45-smoke closed_loop after A40-fetch-rearr_pw_long-e45
  A40-v22-rearr_pw_long-e45-rearr-s0 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s1 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s2 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s3 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s4 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s5 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s6 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s7 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s8 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-v22-rearr_pw_long-e45-rearr-s9 closed_loop after A40-v22-rearr_pw_long-e45-smoke
  A40-V22-DESC-c27_e45 shell       after A40-v22-rearr_pw_long-e45-rearr-s0, A40-v22-rearr_pw_long-e45-rearr-s1, A40-v22-rearr_pw_long-e45-rearr-s2, A40-v22-rearr_pw_long-e45-rearr-s3, A40-v22-rearr_pw_long-e45-rearr-s4, A40-v22-rearr_pw_long-e45-rearr-s5, A40-v22-rearr_pw_long-e45-rearr-s6, A40-v22-rearr_pw_long-e45-rearr-s7, A40-v22-rearr_pw_long-e45-rearr-s8, A40-v22-rearr_pw_long-e45-rearr-s9
  A40-v22-rearr_pw_h100_long_s18-e45-smoke closed_loop after A40-fetch-rearr_pw_h100_long_s18-e45
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long_s18-e45-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_long_s18-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-smoke closed_loop after A40-fetch-rearr_pw_h100_long-e45
  A40-v22-rearr_pw_h100_long-e45-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-v22-rearr_pw_h100_long-e45-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_long-e45-smoke
  A40-V22-DESC-c27b_e45 shell       after A40-v22-rearr_pw_h100_long_s18-e45-rearr-s0, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s1, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s2, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s3, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s4, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s5, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s6, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s7, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s8, A40-v22-rearr_pw_h100_long_s18-e45-rearr-s9, A40-v22-rearr_pw_h100_long-e45-rearr-s0, A40-v22-rearr_pw_h100_long-e45-rearr-s1, A40-v22-rearr_pw_h100_long-e45-rearr-s2, A40-v22-rearr_pw_h100_long-e45-rearr-s3, A40-v22-rearr_pw_h100_long-e45-rearr-s4, A40-v22-rearr_pw_h100_long-e45-rearr-s5, A40-v22-rearr_pw_h100_long-e45-rearr-s6, A40-v22-rearr_pw_h100_long-e45-rearr-s7, A40-v22-rearr_pw_h100_long-e45-rearr-s8, A40-v22-rearr_pw_h100_long-e45-rearr-s9
  A40-v25-press_dense-e30-smoke closed_loop after A40-fetch-press_dense-e30
  A40-v25-press_dense-e30-press-s0 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s1 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s2 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s3 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s4 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s5 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s6 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s7 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s8 closed_loop after A40-v25-press_dense-e30-smoke
  A40-v25-press_dense-e30-press-s9 closed_loop after A40-v25-press_dense-e30-smoke
  A40-V25-C51-verdict shell       after A40-v25-press_dense-e30-press-s0, A40-v25-press_dense-e30-press-s1, A40-v25-press_dense-e30-press-s2, A40-v25-press_dense-e30-press-s3, A40-v25-press_dense-e30-press-s4, A40-v25-press_dense-e30-press-s5, A40-v25-press_dense-e30-press-s6, A40-v25-press_dense-e30-press-s7, A40-v25-press_dense-e30-press-s8, A40-v25-press_dense-e30-press-s9
  A40-V25-C51-gate-r2 shell       after A40-V25-C51-verdict
  A40-v25r2-press_dense-e30-press-s0 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s1 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s2 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s3 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s4 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s5 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s6 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s7 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s8 closed_loop after A40-V25-C51-gate-r2
  A40-v25r2-press_dense-e30-press-s9 closed_loop after A40-V25-C51-gate-r2
  A40-V25-C51-ext-verdict shell       after A40-v25r2-press_dense-e30-press-s0, A40-v25r2-press_dense-e30-press-s1, A40-v25r2-press_dense-e30-press-s2, A40-v25r2-press_dense-e30-press-s3, A40-v25r2-press_dense-e30-press-s4, A40-v25r2-press_dense-e30-press-s5, A40-v25r2-press_dense-e30-press-s6, A40-v25r2-press_dense-e30-press-s7, A40-v25r2-press_dense-e30-press-s8, A40-v25r2-press_dense-e30-press-s9
  A40-v25-press_evframes-e30-smoke closed_loop after A40-fetch-press_evframes-e30
  A40-v25-press_evframes-e30-press-s0 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s1 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s2 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s3 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s4 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s5 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s6 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s7 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s8 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-v25-press_evframes-e30-press-s9 closed_loop after A40-v25-press_evframes-e30-smoke
  A40-V25-C52-verdict shell       after A40-v25-press_evframes-e30-press-s0, A40-v25-press_evframes-e30-press-s1, A40-v25-press_evframes-e30-press-s2, A40-v25-press_evframes-e30-press-s3, A40-v25-press_evframes-e30-press-s4, A40-v25-press_evframes-e30-press-s5, A40-v25-press_evframes-e30-press-s6, A40-v25-press_evframes-e30-press-s7, A40-v25-press_evframes-e30-press-s8, A40-v25-press_evframes-e30-press-s9
  A40-V25-C52-gate-r2 shell       after A40-V25-C52-verdict
  A40-v25r2-press_evframes-e30-press-s0 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s1 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s2 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s3 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s4 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s5 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s6 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s7 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s8 closed_loop after A40-V25-C52-gate-r2
  A40-v25r2-press_evframes-e30-press-s9 closed_loop after A40-V25-C52-gate-r2
  A40-V25-C52-ext-verdict shell       after A40-v25r2-press_evframes-e30-press-s0, A40-v25r2-press_evframes-e30-press-s1, A40-v25r2-press_evframes-e30-press-s2, A40-v25r2-press_evframes-e30-press-s3, A40-v25r2-press_evframes-e30-press-s4, A40-v25r2-press_evframes-e30-press-s5, A40-v25r2-press_evframes-e30-press-s6, A40-v25r2-press_evframes-e30-press-s7, A40-v25r2-press_evframes-e30-press-s8, A40-v25r2-press_evframes-e30-press-s9
  A40-v25-press-finish shell       after A40-v25-press-gen-w0, A40-v25-press-gen-w1, A40-v25-press-gen-w2, A40-v25-press-gen-w3
  A40-v25-genprogress-3 shell       after A40-v25-genprogress-2
  A40-v25-genprogress-4 shell       after A40-v25-genprogress-3
  A40-v25-genprogress-5 shell       after A40-v25-genprogress-4
  A40-v25-genprogress-6 shell       after A40-v25-genprogress-5
  A40-v25-genprogress-7 shell       after A40-v25-genprogress-6
  A40-v25-genprogress-8 shell       after A40-v25-genprogress-7
  A40-v23-joint9-e10-put-s0 closed_loop on hold
  A40-v23-joint9-e10-put-s1 closed_loop on hold
  A40-v23-joint9-e10-put-s2 closed_loop on hold
  A40-v23-joint9-e10-put-s3 closed_loop on hold
  A40-v23-joint9-e10-put-s4 closed_loop on hold
  A40-v23-joint9-e10-put-s5 closed_loop on hold
  A40-v23-joint9-e10-put-s6 closed_loop on hold
  A40-v23-joint9-e10-put-s7 closed_loop on hold
  A40-v23-joint9-e10-put-s8 closed_loop on hold
  A40-v23-joint9-e10-put-s9 closed_loop on hold
  A40-v23-joint9-e10-swap-s0 closed_loop on hold
  A40-v23-joint9-e10-swap-s1 closed_loop on hold
  A40-v23-joint9-e10-swap-s2 closed_loop on hold
  A40-v23-joint9-e10-swap-s3 closed_loop on hold
  A40-v23-joint9-e10-swap-s4 closed_loop on hold
  A40-v23-joint9-e10-swap-s5 closed_loop on hold
  A40-v23-joint9-e10-swap-s6 closed_loop on hold
  A40-v23-joint9-e10-swap-s7 closed_loop on hold
  A40-v23-joint9-e10-swap-s8 closed_loop on hold
  A40-v23-joint9-e10-swap-s9 closed_loop on hold
  A40-v23-joint9-e10-rearr-s0 closed_loop on hold
  A40-v23-joint9-e10-rearr-s1 closed_loop on hold
  A40-v23-joint9-e10-rearr-s2 closed_loop on hold
  A40-v23-joint9-e10-rearr-s3 closed_loop on hold
  A40-v23-joint9-e10-rearr-s4 closed_loop on hold
  A40-v23-joint9-e10-rearr-s5 closed_loop on hold
  A40-v23-joint9-e10-rearr-s6 closed_loop on hold
  A40-v23-joint9-e10-rearr-s7 closed_loop on hold
  A40-v23-joint9-e10-rearr-s8 closed_loop on hold
  A40-v23-joint9-e10-rearr-s9 closed_loop on hold
  A40-v23-joint9-e10-swapT-s0 closed_loop on hold
  A40-v23-joint9-e10-swapT-s1 closed_loop on hold
  A40-v23-joint9-e10-swapT-s2 closed_loop on hold
  A40-v23-joint9-e10-swapT-s3 closed_loop on hold
  A40-v23-joint9-e10-swapT-s4 closed_loop on hold
  A40-v23-joint9-e10-swapT-s5 closed_loop on hold
  A40-v23-joint9-e10-swapT-s6 closed_loop on hold
  A40-v23-joint9-e10-swapT-s7 closed_loop on hold
  A40-v23-joint9-e10-swapT-s8 closed_loop on hold
  A40-v23-joint9-e10-swapT-s9 closed_loop on hold
  A40-v24fb-joint4_s19-e30-smoke closed_loop after A40-fetch-joint4_s19-e30
  A40-v24fb-joint4_s19-e30-swapT-s0 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s1 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s2 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s3 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s4 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s5 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s6 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s7 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s8 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT-s9 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s0 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s1 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s2 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s3 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s4 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s5 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s6 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s7 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s8 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-rearr-s9 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s0 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s1 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s2 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s3 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s4 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s5 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s6 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s7 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s8 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-put-s9 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s0 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s1 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s2 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s3 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s4 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s5 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s6 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s7 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s8 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swap-s9 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s0 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s1 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s2 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s3 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s4 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s5 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s6 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s7 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s8 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-v24fb-joint4_s19-e30-swapT50-s9 closed_loop after A40-v24fb-joint4_s19-e30-smoke
  A40-V24FB-DESC-joint4_s19 shell       after A40-v24fb-joint4_s19-e30-swapT-s0, A40-v24fb-joint4_s19-e30-swapT-s1, A40-v24fb-joint4_s19-e30-swapT-s2, A40-v24fb-joint4_s19-e30-swapT-s3, A40-v24fb-joint4_s19-e30-swapT-s4, A40-v24fb-joint4_s19-e30-swapT-s5, A40-v24fb-joint4_s19-e30-swapT-s6, A40-v24fb-joint4_s19-e30-swapT-s7, A40-v24fb-joint4_s19-e30-swapT-s8, A40-v24fb-joint4_s19-e30-swapT-s9, A40-v24fb-joint4_s19-e30-rearr-s0, A40-v24fb-joint4_s19-e30-rearr-s1, A40-v24fb-joint4_s19-e30-rearr-s2, A40-v24fb-joint4_s19-e30-rearr-s3, A40-v24fb-joint4_s19-e30-rearr-s4, A40-v24fb-joint4_s19-e30-rearr-s5, A40-v24fb-joint4_s19-e30-rearr-s6, A40-v24fb-joint4_s19-e30-rearr-s7, A40-v24fb-joint4_s19-e30-rearr-s8, A40-v24fb-joint4_s19-e30-rearr-s9, A40-v24fb-joint4_s19-e30-put-s0, A40-v24fb-joint4_s19-e30-put-s1, A40-v24fb-joint4_s19-e30-put-s2, A40-v24fb-joint4_s19-e30-put-s3, A40-v24fb-joint4_s19-e30-put-s4, A40-v24fb-joint4_s19-e30-put-s5, A40-v24fb-joint4_s19-e30-put-s6, A40-v24fb-joint4_s19-e30-put-s7, A40-v24fb-joint4_s19-e30-put-s8, A40-v24fb-joint4_s19-e30-put-s9, A40-v24fb-joint4_s19-e30-swap-s0, A40-v24fb-joint4_s19-e30-swap-s1, A40-v24fb-joint4_s19-e30-swap-s2, A40-v24fb-joint4_s19-e30-swap-s3, A40-v24fb-joint4_s19-e30-swap-s4, A40-v24fb-joint4_s19-e30-swap-s5, A40-v24fb-joint4_s19-e30-swap-s6, A40-v24fb-joint4_s19-e30-swap-s7, A40-v24fb-joint4_s19-e30-swap-s8, A40-v24fb-joint4_s19-e30-swap-s9, A40-v24fb-joint4_s19-e30-swapT50-s0, A40-v24fb-joint4_s19-e30-swapT50-s1, A40-v24fb-joint4_s19-e30-swapT50-s2, A40-v24fb-joint4_s19-e30-swapT50-s3, A40-v24fb-joint4_s19-e30-swapT50-s4, A40-v24fb-joint4_s19-e30-swapT50-s5, A40-v24fb-joint4_s19-e30-swapT50-s6, A40-v24fb-joint4_s19-e30-swapT50-s7, A40-v24fb-joint4_s19-e30-swapT50-s8, A40-v24fb-joint4_s19-e30-swapT50-s9
  A40-v24fb-ar_joint4_s18-e30-smoke closed_loop after A40-fetch-ar_joint4_s18-e30
  A40-v24fb-ar_joint4_s18-e30-swapT-s0 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s1 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s2 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s3 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s4 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s5 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s6 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s7 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s8 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swapT-s9 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s0 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s1 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s2 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s3 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s4 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s5 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s6 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s7 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s8 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-rearr-s9 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s0 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s1 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s2 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s3 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s4 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s5 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s6 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s7 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s8 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-put-s9 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s0 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s1 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s2 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s3 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s4 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s5 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s6 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s7 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s8 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-v24fb-ar_joint4_s18-e30-swap-s9 closed_loop after A40-v24fb-ar_joint4_s18-e30-smoke
  A40-V24FB-DESC-ar_joint4_s18 shell       after A40-v24fb-ar_joint4_s18-e30-swapT-s0, A40-v24fb-ar_joint4_s18-e30-swapT-s1, A40-v24fb-ar_joint4_s18-e30-swapT-s2, A40-v24fb-ar_joint4_s18-e30-swapT-s3, A40-v24fb-ar_joint4_s18-e30-swapT-s4, A40-v24fb-ar_joint4_s18-e30-swapT-s5, A40-v24fb-ar_joint4_s18-e30-swapT-s6, A40-v24fb-ar_joint4_s18-e30-swapT-s7, A40-v24fb-ar_joint4_s18-e30-swapT-s8, A40-v24fb-ar_joint4_s18-e30-swapT-s9, A40-v24fb-ar_joint4_s18-e30-rearr-s0, A40-v24fb-ar_joint4_s18-e30-rearr-s1, A40-v24fb-ar_joint4_s18-e30-rearr-s2, A40-v24fb-ar_joint4_s18-e30-rearr-s3, A40-v24fb-ar_joint4_s18-e30-rearr-s4, A40-v24fb-ar_joint4_s18-e30-rearr-s5, A40-v24fb-ar_joint4_s18-e30-rearr-s6, A40-v24fb-ar_joint4_s18-e30-rearr-s7, A40-v24fb-ar_joint4_s18-e30-rearr-s8, A40-v24fb-ar_joint4_s18-e30-rearr-s9, A40-v24fb-ar_joint4_s18-e30-put-s0, A40-v24fb-ar_joint4_s18-e30-put-s1, A40-v24fb-ar_joint4_s18-e30-put-s2, A40-v24fb-ar_joint4_s18-e30-put-s3, A40-v24fb-ar_joint4_s18-e30-put-s4, A40-v24fb-ar_joint4_s18-e30-put-s5, A40-v24fb-ar_joint4_s18-e30-put-s6, A40-v24fb-ar_joint4_s18-e30-put-s7, A40-v24fb-ar_joint4_s18-e30-put-s8, A40-v24fb-ar_joint4_s18-e30-put-s9, A40-v24fb-ar_joint4_s18-e30-swap-s0, A40-v24fb-ar_joint4_s18-e30-swap-s1, A40-v24fb-ar_joint4_s18-e30-swap-s2, A40-v24fb-ar_joint4_s18-e30-swap-s3, A40-v24fb-ar_joint4_s18-e30-swap-s4, A40-v24fb-ar_joint4_s18-e30-swap-s5, A40-v24fb-ar_joint4_s18-e30-swap-s6, A40-v24fb-ar_joint4_s18-e30-swap-s7, A40-v24fb-ar_joint4_s18-e30-swap-s8, A40-v24fb-ar_joint4_s18-e30-swap-s9
  A40-V23-C44-pooled shell       after A40-v24fb-ar_joint4_s18-e30-rearr-s0, A40-v24fb-ar_joint4_s18-e30-rearr-s1, A40-v24fb-ar_joint4_s18-e30-rearr-s2, A40-v24fb-ar_joint4_s18-e30-rearr-s3, A40-v24fb-ar_joint4_s18-e30-rearr-s4, A40-v24fb-ar_joint4_s18-e30-rearr-s5, A40-v24fb-ar_joint4_s18-e30-rearr-s6, A40-v24fb-ar_joint4_s18-e30-rearr-s7, A40-v24fb-ar_joint4_s18-e30-rearr-s8, A40-v24fb-ar_joint4_s18-e30-rearr-s9, A40-v24fb-ar_joint4_s18-e30-swapT-s0, A40-v24fb-ar_joint4_s18-e30-swapT-s1, A40-v24fb-ar_joint4_s18-e30-swapT-s2, A40-v24fb-ar_joint4_s18-e30-swapT-s3, A40-v24fb-ar_joint4_s18-e30-swapT-s4, A40-v24fb-ar_joint4_s18-e30-swapT-s5, A40-v24fb-ar_joint4_s18-e30-swapT-s6, A40-v24fb-ar_joint4_s18-e30-swapT-s7, A40-v24fb-ar_joint4_s18-e30-swapT-s8, A40-v24fb-ar_joint4_s18-e30-swapT-s9
  A40-v24fb-press_g400_s18-e10-smoke closed_loop after A40-fetch-press_g400_s18-e10
  A40-v24fb-press_g400_s18-e10-press-s0 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s1 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s2 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s3 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s4 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s5 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s6 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s7 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s8 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-v24fb-press_g400_s18-e10-press-s9 closed_loop after A40-v24fb-press_g400_s18-e10-smoke
  A40-V24FB-DESC-press_g400_s18 shell       after A40-v24fb-press_g400_s18-e10-press-s0, A40-v24fb-press_g400_s18-e10-press-s1, A40-v24fb-press_g400_s18-e10-press-s2, A40-v24fb-press_g400_s18-e10-press-s3, A40-v24fb-press_g400_s18-e10-press-s4, A40-v24fb-press_g400_s18-e10-press-s5, A40-v24fb-press_g400_s18-e10-press-s6, A40-v24fb-press_g400_s18-e10-press-s7, A40-v24fb-press_g400_s18-e10-press-s8, A40-v24fb-press_g400_s18-e10-press-s9
  A40-R2-arprop-PickXtimes shell       on hold
  A40-R2-arprop-PickXtimes-r2 shell       on hold
  A40-R2-ar-BinFill  shell       on hold
  A40-R2-ar-BinFill-r2 shell       on hold
  A40-R2-arprop-BinFill shell       on hold
  A40-R2-arprop-BinFill-r2 shell       on hold
  A40-R2-verdict     shell       on hold
  A40-R2-clock-PickXtimes shell       on hold
  A40-R2-clock-PickXtimes-r2 shell       on hold
  A40-R2-clock-BinFill shell       on hold
  A40-R2-clock-BinFill-r2 shell       on hold
  A40-R2-arprop-PickXtimes-r3 shell       on hold
  A40-R2-ar-PickXtimes-r3 shell       on hold
  A40-R2-arprop-BinFill-r3 shell       on hold
  A40-R2-ar-BinFill-r3 shell       on hold
  A40-R2-verdict-final shell       on hold
  A40-v22-swapT_joint3_ow-e10-smoke closed_loop after A40-fetch-swapT_joint3_ow-e10
  A40-v22-swapT_joint3_ow-e10-swapT-s0 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s1 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s2 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s3 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s4 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s5 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s6 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s7 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s8 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e10-swapT-s9 closed_loop after A40-v22-swapT_joint3_ow-e10-smoke
  A40-v22-swapT_joint3_ow-e20-smoke closed_loop after A40-fetch-swapT_joint3_ow-e20
  A40-v22-swapT_joint3_ow-e20-swapT-s0 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s1 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s2 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s3 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s4 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s5 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s6 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s7 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s8 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-v22-swapT_joint3_ow-e20-swapT-s9 closed_loop after A40-v22-swapT_joint3_ow-e20-smoke
  A40-V22-DESC-c37_e10e20 shell       after A40-v22-swapT_joint3_ow-e10-swapT-s0, A40-v22-swapT_joint3_ow-e10-swapT-s1, A40-v22-swapT_joint3_ow-e10-swapT-s2, A40-v22-swapT_joint3_ow-e10-swapT-s3, A40-v22-swapT_joint3_ow-e10-swapT-s4, A40-v22-swapT_joint3_ow-e10-swapT-s5, A40-v22-swapT_joint3_ow-e10-swapT-s6, A40-v22-swapT_joint3_ow-e10-swapT-s7, A40-v22-swapT_joint3_ow-e10-swapT-s8, A40-v22-swapT_joint3_ow-e10-swapT-s9, A40-v22-swapT_joint3_ow-e20-swapT-s0, A40-v22-swapT_joint3_ow-e20-swapT-s1, A40-v22-swapT_joint3_ow-e20-swapT-s2, A40-v22-swapT_joint3_ow-e20-swapT-s3, A40-v22-swapT_joint3_ow-e20-swapT-s4, A40-v22-swapT_joint3_ow-e20-swapT-s5, A40-v22-swapT_joint3_ow-e20-swapT-s6, A40-v22-swapT_joint3_ow-e20-swapT-s7, A40-v22-swapT_joint3_ow-e20-swapT-s8, A40-v22-swapT_joint3_ow-e20-swapT-s9
  A40-v22-rearr_pw_h100_s19-e30-smoke closed_loop after A40-fetch-rearr_pw_h100_s19-e30
  A40-v22-rearr_pw_h100_s19-e30-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s19-e30-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_s19-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-smoke closed_loop after A40-fetch-rearr_pw_h100_s20-e30
  A40-v22-rearr_pw_h100_s20-e30-rearr-s0 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s1 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s2 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s3 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s4 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s5 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s6 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s7 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s8 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-v22-rearr_pw_h100_s20-e30-rearr-s9 closed_loop after A40-v22-rearr_pw_h100_s20-e30-smoke
  A40-V22-DESC-fill_rearr shell       after A40-v22-rearr_pw_h100_s19-e30-rearr-s0, A40-v22-rearr_pw_h100_s19-e30-rearr-s1, A40-v22-rearr_pw_h100_s19-e30-rearr-s2, A40-v22-rearr_pw_h100_s19-e30-rearr-s3, A40-v22-rearr_pw_h100_s19-e30-rearr-s4, A40-v22-rearr_pw_h100_s19-e30-rearr-s5, A40-v22-rearr_pw_h100_s19-e30-rearr-s6, A40-v22-rearr_pw_h100_s19-e30-rearr-s7, A40-v22-rearr_pw_h100_s19-e30-rearr-s8, A40-v22-rearr_pw_h100_s19-e30-rearr-s9, A40-v22-rearr_pw_h100_s20-e30-rearr-s0, A40-v22-rearr_pw_h100_s20-e30-rearr-s1, A40-v22-rearr_pw_h100_s20-e30-rearr-s2, A40-v22-rearr_pw_h100_s20-e30-rearr-s3, A40-v22-rearr_pw_h100_s20-e30-rearr-s4, A40-v22-rearr_pw_h100_s20-e30-rearr-s5, A40-v22-rearr_pw_h100_s20-e30-rearr-s6, A40-v22-rearr_pw_h100_s20-e30-rearr-s7, A40-v22-rearr_pw_h100_s20-e30-rearr-s8, A40-v22-rearr_pw_h100_s20-e30-rearr-s9
  A40-E22-clock-p256-vis-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-put-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-put-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-put-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-put-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-vis-put-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-put-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-put-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-put-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-put-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p256-hid-put-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-vis-put-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-vis-put-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-vis-put-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-vis-put-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-vis-put-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-hid-put-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-hid-put-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-hid-put-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-hid-put-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p256-hid-put-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-vis-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-vis-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-vis-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-vis-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-vis-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-hid-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-hid-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-hid-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-hid-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-clock-p1024-hid-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-vis-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-vis-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-vis-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-vis-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-vis-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-hid-swap-s0 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-hid-swap-s1 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-hid-swap-s2 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-hid-swap-s3 closed_loop on hold  [10/10 episodes already done]
  A40-E22-ledger-p1024-hid-swap-s4 closed_loop on hold  [10/10 episodes already done]
  A40-MAIN2-rearrange_ar-rearr-s0 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s1 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s2 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s3 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s4 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s5 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s6 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s7 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s8 closed_loop on hold
  A40-MAIN2-rearrange_ar-rearr-s9 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s0 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s1 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s2 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s3 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s4 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s5 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s6 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s7 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s8 closed_loop on hold
  A40-MAIN2-swapT_ar-swapT-s9 closed_loop on hold
  A40-c24b-audit-off-s0 closed_loop on hold
  A40-c24b-audit-off-s1 closed_loop on hold
  A40-c24b-audit-off-s2 closed_loop on hold
  A40-c24b-audit-mfirst-s0 closed_loop on hold
  A40-c24b-audit-mfirst-s1 closed_loop on hold
  A40-c24b-audit-mfirst-s2 closed_loop on hold
  A40-c24b-audit-mnear-s0 closed_loop on hold
  A40-c24b-audit-mnear-s1 closed_loop on hold
  A40-c24b-audit-mnear-s2 closed_loop on hold
  A40-V21-C24B-report shell       on hold
  A40-d24b-joint9_e30-batt-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-swapT50-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-press-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-joint9_e30-cover-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24b-report-j9row shell       after A40-d24b-joint9_e30-batt-s6, A40-d24b-joint9_e30-batt-s7, A40-d24b-joint9_e30-batt-s8, A40-d24b-joint9_e30-batt-s9, A40-d24b-joint9_e30-swapT50-s0, A40-d24b-joint9_e30-swapT50-s1, A40-d24b-joint9_e30-swapT50-s2, A40-d24b-joint9_e30-swapT50-s3, A40-d24b-joint9_e30-swapT50-s4, A40-d24b-joint9_e30-swapT50-s5, A40-d24b-joint9_e30-swapT50-s6, A40-d24b-joint9_e30-swapT50-s7, A40-d24b-joint9_e30-swapT50-s8, A40-d24b-joint9_e30-swapT50-s9, A40-d24b-joint9_e30-press-s0, A40-d24b-joint9_e30-press-s1, A40-d24b-joint9_e30-press-s2, A40-d24b-joint9_e30-press-s3, A40-d24b-joint9_e30-press-s4, A40-d24b-joint9_e30-press-s5, A40-d24b-joint9_e30-press-s6, A40-d24b-joint9_e30-press-s7, A40-d24b-joint9_e30-press-s8, A40-d24b-joint9_e30-press-s9, A40-d24b-joint9_e30-cover-s0, A40-d24b-joint9_e30-cover-s1, A40-d24b-joint9_e30-cover-s2, A40-d24b-joint9_e30-cover-s3, A40-d24b-joint9_e30-cover-s4, A40-d24b-joint9_e30-cover-s5, A40-d24b-joint9_e30-cover-s6, A40-d24b-joint9_e30-cover-s7, A40-d24b-joint9_e30-cover-s8, A40-d24b-joint9_e30-cover-s9

FAILURES SEEN (latest per task)
  A40-V21-C23-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-HF-autoprune-loop attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-fetch-ranking_drop-e30 attempt 1: exec process died without a verdict (killed / crash / container restart)  -> now pending
  A40-v20joint3-put-s0 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-rearr_pw_s18_rp-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_rp-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_long_s18-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_long-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_pw_h100_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_h100-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_h100_long_s18-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_pw_h100_long-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-obs_cf800-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_joint3-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-V22-C32-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-fetch-swapT_joint3_ow-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-press_cd-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-V22-C31-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-v22-swapT_ow-r2-s8 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_ow-r2-s9 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_arprop_h2-r2-s0 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-swapT_ar_ow-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-V22-C36B-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-fetch-swapT_ar_ow_s18-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-d8-swapT_x16-s0 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-d8-swapT-report attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-swapT_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-swapT_x32-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-swapT_s50-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-swapT-report100 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x16-s1 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x16-s4 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x32-s0 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x32-s1 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x32-s2 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x32-s3 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x32-s4 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_s50-s0 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_s50-s1 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_s50-s2 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_s50-s3 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_s50-s4 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-press_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-press_x32-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-press_s50-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8r-press_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8r-press_x32-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8r-press_s50-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-rearr18_x16-s0 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-rearr18_x16-s1 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-rearr18_x16-s2 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-rearr18_x16-s3 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-rearr18_x16-s4 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d8-rearr18_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8x-rank_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8x-joint3_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8x-obs800_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8x-s1600_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d9-rearr_pw_e30-off-s0 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d9-rearr_pw_e30-off-s1 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d9-rearr_pw_e30-off-s2 attempt 3: rc=1: Python exception  -> now done ERROR
  A40-d9-rearr_pw_e30-off-s3 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_e30-off-s4 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_s18_e30-off-s0 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_s18_e30-off-s1 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_s18_e30-off-s2 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_s18_e30-off-s3 attempt 3: rc=1: Python exception  -> now done DONE
  A40-d9-rearr_pw_s18_e30-off-s4 attempt 3: rc=1: Python exception  -> now done DONE
  A40-v22-press_cd-e10-s6 attempt 2: 8 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-press_cd-e10-s7 attempt 2: 8 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-press_cd-e10-s8 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-press_cd-e10-s9 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-press_cd-e20 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-v22-press_cd-e20-s0 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-press_cd-e20-s1 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-press_cd-e20-s2 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-rearr_pw_long_s18-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_long-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_pw_h100_long_s18-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_pw_h100_long-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_ar_pw_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_arprop_pw_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearrange_ar_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearrange_arprop_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-v23-joint4p-e30-press-s2 attempt 2: 3 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-press-s3 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-press-s4 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-press-s5 attempt 2: 8 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-press-s6 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-press-s7 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e30-put-s7 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-V23-C39-gate-r2-press attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C39-gate-r2-rearr attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C39-gate-r2-put attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C39-gate-r2-swap attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C38-gate-avg3 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C38-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-swapT attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-rearr attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-put attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-swap attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-put attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-swap attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-rearr attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-swapT attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-rank attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-press attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C42-gate-r2-obs attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-v23-press_g400-e10-press-s0 attempt 2: 3 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s1 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s2 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s3 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-V23-C46-gate-r2-rank attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C46-gate-r2-put attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C46-gate-r2-swap attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C44-gate-r2-rearr attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C44-gate-r2-swapT attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d18-gate       attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-c47-gen-ranking attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-c47-gen-ranking-2 attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-v23-rank_joint4-e10-rank-s4 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s5 attempt 2: 7 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s6 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s7 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-V24-C49-gate-ext attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d8-g400_x16-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d21-prov2-gate attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V24-C47T-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V24-C47R-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-R2-ar-PickXtimes attempt 3: rc=1: missing file  -> now done ERROR
  A40-R2-ar-PickXtimes-r2 attempt 3: rc=1: missing file  -> now done ERROR
  A40-R2-arprop-PickXtimes attempt 1: rc=1: missing file  -> now pending
  A40-v23-joint4p-e10-rearr-s0 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e10-rearr-s4 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e10-rearr-s5 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e10-rearr-s6 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e10-rearr-s7 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-joint4p-e20-press-s8 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-ranking_v3a_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-ranking_v3a_s18-e20 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-swapT_joint3_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-v22-swapT_joint3_s18-e30-put-s4 attempt 2: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_joint3_s18-e30-put-s5 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_joint3_s18-e30-put-s6 attempt 2: 3 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_joint3_s18-e30-put-s7 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v22-swapT_joint3_s18-e30-put-s8 attempt 2: 7 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-rearr_joint3-e10 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_joint3-e20 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-swapT_joint3_ow-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-swapT_joint3_ow-e20 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-obs_cf800-e5 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_s19-e30 attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-fetch-rearr_pw_h100_s19-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-rearr_pw_h100_s20-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
  A40-fetch-swapT_ar_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-ranking_arprop_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-v20told10-s0   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s1   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s2   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s3   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s4   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s5   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s6   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s7   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s8   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told10-s9   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s0   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s1   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s2   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s3   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s4   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s5   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s6   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s7   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s8   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-v20told20-s9   attempt 3: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done INCONCLUSIVE
  A40-fetch-cover_none-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  T2                 attempt 2: rc=1: non-zero exit  -> now done PASS
  PB-events2         attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-parity          attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-parity2         attempt 3: rc=1: non-zero exit  -> now done ERROR
  PB-plan            attempt 3: rc=2: non-zero exit  -> now done PASS
  PB-s1-A            attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-MAIN-cover_ar30-s9 attempt 2: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_ar30-s5 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_ar30-s6 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_ar30-s7 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_ar30-s8 attempt 2: 5 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_ar30-s9 attempt 2: 7 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-MAIN-obs_arprop30-s2 attempt 2: 9 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-prop10   attempt 2: stalled: nothing written for 120 min  -> now done PASS
  A40-fetch-prop20   attempt 2: stalled: nothing written for 120 min  -> now done PASS
  A40-fetch-ar10     attempt 2: stalled: nothing written for 120 min  -> now done PASS
  A40-fetch-ar20     attempt 2: stalled: nothing written for 120 min  -> now done PASS
  A40-E5-index-matters attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E5b-clock-put  attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-fetch-rearrange_arprop-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-ar2_arev-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-ar2_tw-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-Z6-occupancy   attempt 3: rc=2: non-zero exit  -> now done ERROR
  A40-E22a-fetch-all attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-battery_count-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-v21-rearr_arprop_pw-e10-s4 attempt 3: rc=1: Python exception  -> now done DONE
  A40-v21-obs_cf200-e20-s7 attempt 3: rc=1: Python exception  -> now done DONE
  A40-v21-obs_cf200-e20-s9 attempt 2: rc=1: Python exception  -> now done DONE
  A40-fs-obs_s800-e5-s2 attempt 2: 10 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-obs_s800_20-e20 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-obs_s800_s18-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-obs_s1600-e5 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-obs_s1600-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-d11-ar2s18-e30-put-s0 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s1 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s2 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s3 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s4 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s5 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s6 attempt 2: rc=1: Python exception  -> now done DONE
  A40-d11-ar2s18-e30-put-s7 attempt 2: rc=1: Python exception  -> now done DONE
  A40-stepa-cover_arprop_e20-s0 attempt 2: rc=1: GPU out of memory  -> now done DONE
  A40-E22h-fetch-hid2 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-robomme-v3c-events-check attempt 3: rc=1: non-zero exit  -> now done ERROR

LATEST VERDICTS
  12-12 23:48  A40-v24fb-swapT_g400_s18-e10-swapT50-s7 DONE          swap_T/on n=85  prog=0.00
  12-13 00:14  A40-v24fb-swapT_g400_s18-e10-swapT50-s8 DONE          swap_T/on n=99  prog=0.00
  12-13 00:15  A40-v24fb-swapT_g400_s18-e10-swapT50-s9 DONE          swap_T/on n=100  prog=0.00
  12-13 00:15  A40-V24FB-DESC-swapT_g400_s18 PASS          rc=0
  12-13 00:30  A40-d24b-joint9_e30-batt-s4 DONE          battery_try/on n=51  prog=0.00
  12-13 00:35  A40-v25-genprogress-1 PASS          rc=0
  12-13 00:39  A40-d24b-joint9_e30-batt-s3 DONE          battery_try/on n=56  prog=0.00
  12-13 01:02  A40-d24b-joint9_e30-batt-s5 DONE          battery_try/on n=70  prog=0.00
```

## A40-fetch-ranking_drop-e30 (pending, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:27",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ranking_drop-e30.log):
```
[fetch] 2026-11-29 03:07:16 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:12:17 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:17:17 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:22:18 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:27:19 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:32:19 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:37:20 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:42:21 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:47:21 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:52:22 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 03:57:23 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:02:24 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:07:24 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:12:25 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:17:25 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:22:26 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:27:26 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:32:27 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:37:28 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:42:28 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:47:29 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:52:29 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 04:57:30 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 05:02:30 waiting for exports/ranking_drop_e30 on the relay
[fetch] 2026-11-29 05:07:31 waiting for exports/ranking_drop_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-ranking_drop-e30.log):
```

[pool] 2026-11-27 11:26:44 exec A40-fetch-ranking_drop-e30 GPU None 
[pool] 2026-11-27 11:26:47 A40-fetch-ranking_drop-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ranking_drop-e30.log
```

## A40-fetch-rearr_pw_long-e60 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:32",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log):
```
[fetch] 2026-12-12 15:19:32 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:24:32 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:29:33 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:34:33 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:39:34 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:44:34 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:49:35 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:54:35 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 15:59:36 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:04:36 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:09:37 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:14:37 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:19:38 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:24:39 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:29:39 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:34:40 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:39:40 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:44:41 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:49:41 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:54:42 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 16:59:42 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 17:04:43 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 17:09:44 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 17:14:44 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-12 17:19:45 waiting for exports/rearr_pw_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e60.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-07 14:49:30 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log
```

## A40-fetch-rearr_pw_h100_long_s18-e60 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:32",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:24:30 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:34:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:44:32 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:09:35 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:19:36 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:29:37 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:39:38 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:44:39 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:54:40 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 17:04:41 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 17:14:42 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-07 14:49:31 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log
```

## A40-fetch-rearr_pw_h100_long-e60 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:32",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:24:30 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:34:31 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:44:33 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:09:35 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:19:36 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:29:37 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:39:39 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:44:39 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:54:40 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 17:04:41 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 17:14:43 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/rearr_pw_h100_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e60.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-07 14:49:33 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log
```

## A40-fetch-swapT_joint3_ow-e30 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:32",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log):
```
[fetch] 2026-12-12 15:19:31 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:24:31 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:29:32 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:34:32 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:39:33 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:44:33 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:49:34 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 15:59:35 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:04:36 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:09:36 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:14:37 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:19:37 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:24:38 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:29:38 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:34:39 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:39:39 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:44:40 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:49:41 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:54:41 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 16:59:42 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 17:04:42 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 17:09:43 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 17:14:43 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-12 17:19:44 waiting for exports/swapT_joint3_ow_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e30.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-07 14:49:32 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log
```

## A40-fetch-rearr_pw_long-e45 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:33",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log):
```
[fetch] 2026-12-12 15:19:32 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:24:33 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:29:33 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:34:34 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:39:34 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:44:35 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:49:36 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:54:36 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 15:59:37 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:04:37 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:09:38 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:14:38 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:19:39 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:24:39 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:29:40 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:34:41 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:39:41 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:44:42 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:49:42 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:54:43 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 16:59:44 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 17:04:44 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 17:09:45 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 17:14:45 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-12 17:19:46 waiting for exports/rearr_pw_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e45.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-07 14:49:31 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log
```

## A40-fetch-rearr_pw_h100_long_s18-e45 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:33",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:24:31 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:34:32 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:44:33 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:09:36 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:19:37 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:29:38 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:39:39 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:44:40 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:54:41 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 17:04:42 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 17:14:43 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-07 14:49:30 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log
```

## A40-fetch-rearr_pw_h100_long-e45 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:33",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:18",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:24:31 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:34:32 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:44:33 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:09:35 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:19:37 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:29:38 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:39:39 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:44:39 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:54:40 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 17:04:41 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 17:14:43 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/rearr_pw_h100_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e45.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-07 14:49:31 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log
```

## A40-v23r2-joint9-e30-cover-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s1.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2542 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 01:32:27 A40-v23r2-joint9-e30-cover-s1: DONE  cover_blocks/on n=42  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s2.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2551 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 01:45:41 A40-v23r2-joint9-e30-cover-s2: DONE  cover_blocks/on n=51  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s3 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s3.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2553 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 01:48:54 A40-v23r2-joint9-e30-cover-s3: DONE  cover_blocks/on n=53  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s4 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s4.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2554 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 01:49:28 A40-v23r2-joint9-e30-cover-s4: DONE  cover_blocks/on n=54  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s5 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s5.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2590 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 02:40:58 A40-v23r2-joint9-e30-cover-s5: DONE  cover_blocks/on n=90  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s6.log):
```
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2592 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 02:43:05 A40-v23r2-joint9-e30-cover-s6: DONE  cover_blocks/on n=92  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s7.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on              2     2       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2599 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 02:54:45 A40-v23r2-joint9-e30-cover-s7: DONE  cover_blocks/on n=97  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s8 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s8.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on              4     4       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2604 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 03:02:11 A40-v23r2-joint9-e30-cover-s8: DONE  cover_blocks/on n=100  prog=0.00
```

## A40-v23r2-joint9-e30-cover-s9 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-cover-s9.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on              2     2       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2601 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-cover-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 02:58:07 A40-v23r2-joint9-e30-cover-s9: DONE  cover_blocks/on n=99  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s0 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s0.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on             39    39       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2639 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 03:49:35 A40-v23r2-c42ref-cover_arprop_e30-cover-s0: DONE  cover_blocks/on n=39  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s1.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on             42    42       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2642 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 03:51:50 A40-v23r2-c42ref-cover_arprop_e30-cover-s1: DONE  cover_blocks/on n=42  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s2.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on             49    49       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2649 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 04:04:05 A40-v23r2-c42ref-cover_arprop_e30-cover-s2: DONE  cover_blocks/on n=49  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s3 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s3.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on             51    51       0       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2651 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 04:04:56 A40-v23r2-c42ref-cover_arprop_e30-cover-s3: DONE  cover_blocks/on n=51  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s4.log):
```
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_prop_e30/on          vs joint4_e30/on            100    96       4       0        0  0.125
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  cover_arprop_e30/on      vs joint9_e30/on             54    53       1       0        0  1.000
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2654 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 04:10:41 A40-v23r2-c42ref-cover_arprop_e30-cover-s4: DONE  cover_blocks/on n=54  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s5 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s5.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             14    14       0       0        0  1.000
  battery_arprop_e30/on    vs joint9_e30/on             14    14       0       0        0  1.000
  cover_arprop_e30/on      vs joint9_e30/on             89    86       3       0        0  0.250
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2703 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 04:58:33 A40-v23r2-c42ref-cover_arprop_e30-cover-s5: DONE  cover_blocks/on n=89  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s6.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             15    15       0       0        0  1.000
  battery_arprop_e30/on    vs joint9_e30/on             15    15       0       0        0  1.000
  cover_arprop_e30/on      vs joint9_e30/on             93    90       3       0        0  0.250
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2708 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 05:02:38 A40-v23r2-c42ref-cover_arprop_e30-cover-s6: DONE  cover_blocks/on n=93  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s7.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             26    25       0       0        1  1.000
  battery_arprop_e30/on    vs joint9_e30/on             26    25       0       0        1  1.000
  cover_arprop_e30/on      vs joint9_e30/on             97    93       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2723 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 05:14:34 A40-v23r2-c42ref-cover_arprop_e30-cover-s7: DONE  cover_blocks/on n=97  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s8 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s8.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             26    25       0       0        1  1.000
  battery_arprop_e30/on    vs joint9_e30/on             26    25       0       0        1  1.000
  cover_arprop_e30/on      vs joint9_e30/on             98    94       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2724 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 05:14:46 A40-v23r2-c42ref-cover_arprop_e30-cover-s8: DONE  cover_blocks/on n=98  prog=0.00
```

## A40-v23r2-c42ref-cover_arprop_e30-cover-s9 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-cover_arprop_e30-cover-s9.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             33    32       0       0        1  1.000
  battery_arprop_e30/on    vs joint9_e30/on             33    32       0       0        1  1.000
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2733 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-cover_arprop_e30-cover-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 05:22:38 A40-v23r2-c42ref-cover_arprop_e30-cover-s9: DONE  cover_blocks/on n=100  prog=0.00
```

## A40-V23-C42-ext-verdict-cover (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C42-ext-verdict-cover.log):
```

[queue5] 2026-12-12 05:23:01 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c42

== v23:joint9_e30: success 5; slopes 0.073 / 0.083
{"run": "card 42 joint9 (one model for the nine RMBench tasks; a single training, rule R8)", "tasks": {"put_back_block": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "HOLDS", "reference": "g1:ar2_prop_e30, machine class H200 (old)"}, "swap_blocks": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "HOLDS", "reference": "g1:ar2_prop_e30, machine class H200 (old)"}, "cover_blocks": {"margin": -0.05, "main": {"scenes": 100, "new": 93, "ref": 99, "D": -0.06, "ci95": [-0.12, -0.01], "only_new": 1, "only_ref": 7}, "verdict": "UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension)", "extension": {"r2_finished": {"joint9_e30": 100, "cover_arprop_e30": 100}, "pooled": {"scenes": 200, "new": 189, "ref": 199, "D": -0.05, "ci95": [-0.085, -0.02], "only_new": 1, "only_ref": 11}, "verdict": "UNCERTAIN"}, "reference": "e6:cover_arprop_e30, machine class H200 (new)"}, "battery_try": {"margin": -0.05, "main": {"scenes": 100, "new": 89, "ref": 91, "D": -0.02, "ci95": [-0.08, 0.04], "only_new": 4, "only_ref": 6}, "verdict": "UNCERTAIN", "extension": {"r2_finished": {"joint9_e30": 37, "battery_arprop_e30": 100}, "verdict": "WAIT (r2 evaluations: the pre-set extension)"}, "reference": "e6:battery_arprop_e30, machine class H100 - crosses machine classes (labelled, as registered)"}, "rearrange_blocks": {"margin": -0.1, "main": {"scenes": 100, "new": 94, "ref": 96, "D": -0.02, "ci95": [-0.08, 0.04], "only_new": 4, "only_ref": 6}, "verdict": "HOLDS", "reference": "v22:rearr_joint3_e30, machine class H200 (new)"}, "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 96, "ref": 85, "D": 0.11, "ci95": [0.05, 0.17], "only_new": 11, "only_ref": 0}, "verdict": "HOLDS", "reference": "v20:swapT_joint3_e30, machine class H200 (new)"}, "blocks_ranking_try": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 91, "D": 0.09, "ci95": [0.04, 0.15], "only_new": 9, "only_ref": 0}, "verdict": "HOLDS", "reference": "v20:ranking_v3a_e30, machine class H200 (new)"}, "press_button": {"sesoi": 0.15, "rule": "card 39's MAIN rule, reported beside", "finished": {"joint9_e30": 100, "press_fast_e30": 100}, "main": {"scenes": 100, "new": 5, "ref": 26, "D": -0.21, "ci95": [-0.31, -0.11], "only_new": 4, "only_ref": 25}, "verdict": "NO HELP"}, "observe_and_pickup": {"sesoi": 0.15, "rule": "card 39's MAIN rule, reported beside", "finished": {"joint9_e30": 100, "obs_arprop_e30": 100}, "main": {"scenes": 100, "new": 12, "ref": 16, "D": -0.04, "ci95": [-0.13, 0.05], "only_new": 8, "only_ref": 12}, "verdict": "NO HELP"}}, "card_verdict": "WAIT (battery_try)", "uncertain_after_extension": ["cover_blocks"], "verdict": "WAIT (battery_try) | put_back_block: HOLDS; swap_blocks: HOLDS; cover_blocks: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); battery_try: UNCERTAIN; rearrange_blocks: HOLDS; swap_T: HOLDS; blocks_ranking_try: HOLDS; press_button: NO HELP; observe_and_pickup: NO HELP", "interference_alarm_e20": {"rule": "at e20 any of put_back / swap / cover / battery below 80 on the A40 (scenes 1-100)", "put_back_block": {"success": 100, "finished": 100}, "swap_blocks": {"success": 99, "finished": 100}, "cover_blocks": {"success": 98, "finished": 100}, "battery_try": {"success": 77, "finished": 100}, "fired": ["battery_try"], "state": "FIRED"}, "back_to_fable_condition_7": true, "back_to_fable_condition_9": false, "notify_user": true, "described": {"per_task_success": {"e30": {"put_back_block": {"success": 100, "finished": 100}, "swap_blocks": {"success": 100, "finished": 100}, "cover_blocks": {"success": 93, "finished": 100}, "battery_try": {"success": 89, "finished": 100}, "rearrange_blocks": {"success": 94, "finished": 100}, "swap_T": {"success": 96, "finished": 100}, "blocks_ranking_try": {"success": 100, "finished": 100}, "press_button": {"success": 5, "finis
V23 C42: WAIT (battery_try) | put_back_block: HOLDS; swap_blocks: HOLDS; cover_blocks: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); battery_try: UNCERTAIN; rearrange_blocks: HOLDS; swap_T: HOLDS; blocks_ranking_try: HOLDS; press_button: NO HELP; observe_and_pickup: NO HELP
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C42-ext-verdict-cover.log):
```

[pool] 2026-12-12 05:22:53 exec A40-V23-C42-ext-verdict-cover GPU None 
[pool] 2026-12-12 05:23:01 A40-V23-C42-ext-verdict-cover: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C42-ext-verdict-cover.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C42-ext-verdict-cover.md
[queue5] 2026-12-12 05:36:40 A40-V23-C42-ext-verdict-cover: PASS  rc=0
```

## A40-v23r2-joint9-e30-batt-s0 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s0.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             28    27       0       0        1  1.000
  battery_arprop_e30/on    vs joint9_e30/on             28    27       0       0        1  1.000
  cover_arprop_e30/on      vs joint9_e30/on             99    95       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2727 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:14:58 A40-v23r2-joint9-e30-batt-s0: DONE  battery_try/on n=28  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s1 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s1.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             26    25       0       0        1  1.000
  battery_arprop_e30/on    vs joint9_e30/on             26    25       0       0        1  1.000
  cover_arprop_e30/on      vs joint9_e30/on             96    92       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2722 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:13:07 A40-v23r2-joint9-e30-batt-s1: DONE  battery_try/on n=26  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s2 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s2.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             54    48       1       1        4  1.000
  battery_arprop_e30/on    vs joint9_e30/on             54    49       1       0        4  1.000
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2754 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:35:14 A40-v23r2-joint9-e30-batt-s2: DONE  battery_try/on n=54  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s3.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             82    72       4       1        5  0.375
  battery_arprop_e30/on    vs joint9_e30/on             82    72       4       1        5  0.375
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2782 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:53:50 A40-v23r2-joint9-e30-batt-s3: DONE  battery_try/on n=82  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s4 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s4.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             89    77       5       2        5  0.453
  battery_arprop_e30/on    vs joint9_e30/on             89    78       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2789 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:59:13 A40-v23r2-joint9-e30-batt-s4: DONE  battery_try/on n=89  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s5.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             86    75       5       1        5  0.219
  battery_arprop_e30/on    vs joint9_e30/on             86    75       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2786 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:57:20 A40-v23r2-joint9-e30-batt-s5: DONE  battery_try/on n=86  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s6 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s6.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             99    84       5       5        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on             99    86       5       3        5  0.727
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2799 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:08:28 A40-v23r2-joint9-e30-batt-s6: DONE  battery_try/on n=99  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s7 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s7.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on            100    85       5       5        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on            100    87       5       3        5  0.727
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2800 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:09:16 A40-v23r2-joint9-e30-batt-s7: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s8.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             98    83       5       5        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on             98    85       5       3        5  0.727
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2798 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:08:18 A40-v23r2-joint9-e30-batt-s8: DONE  battery_try/on n=98  prog=0.00
```

## A40-v23r2-joint9-e30-batt-s9 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-joint9-e30-batt-s9.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             96    81       5       5        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on             96    83       5       3        5  0.727
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2796 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-joint9-e30-batt-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:05:58 A40-v23r2-joint9-e30-batt-s9: DONE  battery_try/on n=96  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s0 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s0.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             61    53       2       1        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on             61    54       2       0        5  0.500
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2761 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:40:55 A40-v23r2-c42ref-battery_arprop_e30-batt-s0: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s1 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s1.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             69    60       3       1        5  0.625
  battery_arprop_e30/on    vs joint9_e30/on             69    61       3       0        5  0.250
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2769 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:44:53 A40-v23r2-c42ref-battery_arprop_e30-batt-s1: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s2 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s2.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             75    66       3       1        5  0.625
  battery_arprop_e30/on    vs joint9_e30/on             75    67       3       0        5  0.250
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2775 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:48:52 A40-v23r2-c42ref-battery_arprop_e30-batt-s2: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s3 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s3.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             79    69       4       1        5  0.375
  battery_arprop_e30/on    vs joint9_e30/on             79    70       4       0        5  0.125
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2779 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:52:49 A40-v23r2-c42ref-battery_arprop_e30-batt-s3: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s4 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s4.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             85    74       5       1        5  0.219
  battery_arprop_e30/on    vs joint9_e30/on             85    74       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2785 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:56:46 A40-v23r2-c42ref-battery_arprop_e30-batt-s4: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s5 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s5.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             87    75       5       2        5  0.453
  battery_arprop_e30/on    vs joint9_e30/on             87    76       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2787 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 05:57:30 A40-v23r2-c42ref-battery_arprop_e30-batt-s5: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s6.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             91    78       5       3        5  0.727
  battery_arprop_e30/on    vs joint9_e30/on             91    80       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2791 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:00:53 A40-v23r2-c42ref-battery_arprop_e30-batt-s6: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s7 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s7.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             91    78       5       3        5  0.727
  battery_arprop_e30/on    vs joint9_e30/on             91    80       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2791 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:00:53 A40-v23r2-c42ref-battery_arprop_e30-batt-s7: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s8 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s8.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             92    79       5       3        5  0.727
  battery_arprop_e30/on    vs joint9_e30/on             92    81       5       1        5  0.219
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2792 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:01:36 A40-v23r2-c42ref-battery_arprop_e30-batt-s8: DONE  battery_try/on n=100  prog=0.00
```

## A40-v23r2-c42ref-battery_arprop_e30-batt-s9 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c42ref-battery_arprop_e30-batt-s9.log):
```
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs ar_joint4_e30/on         100    53       2      33       12  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  ar_2task_e30/on          vs joint4_e30/on            100    52       3      44        1  0.000
  ar_joint4_e30/on         vs d1_w_e30/on              100    55      31       4       10  0.000
  ar_joint4_e30/on         vs d1_wn_e30/on             100    63      23       5        9  0.001
  ar_joint4_e30/on         vs joint4_e30/on            100    83       3      13        1  0.021
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  battery_ar_e30/on        vs joint9_e30/on             93    79       5       4        5  1.000
  battery_arprop_e30/on    vs joint9_e30/on             93    81       5       2        5  0.453
  cover_arprop_e30/on      vs joint9_e30/on            100    96       4       0        0  0.125
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  d1_w_e30/on              vs joint4_e30/on            100    55       4      41        0  0.000
  d1_wn_e30/on             vs joint4_e30/on            100    65       3      31        1  0.000
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_fast_long_e90/on   100    12      14      23       51  0.188
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  press_fast_long_e90/on   vs press_g400_e10/on        100    19      16      41       24  0.001
  rank_joint4_e30/on       vs rearr_joint3_e30/on      100    83       6      10        1  0.454
  rank_joint4_e30/on       vs rearr_pw_e30/on          100    81       8       9        2  1.000
  rearr_joint3_e30/on      vs rearr_pw_e30/on          100    84       9       6        1  0.607
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2793 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c42ref-battery_arprop_e30-batt-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 06:02:48 A40-v23r2-c42ref-battery_arprop_e30-batt-s9: DONE  battery_try/on n=100  prog=0.00
```

## A40-V23-C42-ext-verdict-batt (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C42-ext-verdict-batt.log):
```

[queue5] 2026-12-12 06:09:20 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c42

== v23:joint9_e30: success 5; slopes 0.073 / 0.083
{"run": "card 42 joint9 (one model for the nine RMBench tasks; a single training, rule R8)", "tasks": {"put_back_block": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "HOLDS", "reference": "g1:ar2_prop_e30, machine class H200 (old)"}, "swap_blocks": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "HOLDS", "reference": "g1:ar2_prop_e30, machine class H200 (old)"}, "cover_blocks": {"margin": -0.05, "main": {"scenes": 100, "new": 93, "ref": 99, "D": -0.06, "ci95": [-0.12, -0.01], "only_new": 1, "only_ref": 7}, "verdict": "UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension)", "extension": {"r2_finished": {"joint9_e30": 100, "cover_arprop_e30": 100}, "pooled": {"scenes": 200, "new": 189, "ref": 199, "D": -0.05, "ci95": [-0.085, -0.02], "only_new": 1, "only_ref": 11}, "verdict": "UNCERTAIN"}, "reference": "e6:cover_arprop_e30, machine class H200 (new)"}, "battery_try": {"margin": -0.05, "main": {"scenes": 100, "new": 89, "ref": 91, "D": -0.02, "ci95": [-0.08, 0.04], "only_new": 4, "only_ref": 6}, "verdict": "UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension)", "extension": {"r2_finished": {"joint9_e30": 100, "battery_arprop_e30": 100}, "pooled": {"scenes": 200, "new": 179, "ref": 183, "D": -0.02, "ci95": [-0.06, 0.02], "only_new": 7, "only_ref": 11}, "verdict": "UNCERTAIN"}, "reference": "e6:battery_arprop_e30, machine class H100 - crosses machine classes (labelled, as registered)"}, "rearrange_blocks": {"margin": -0.1, "main": {"scenes": 100, "new": 94, "ref": 96, "D": -0.02, "ci95": [-0.08, 0.04], "only_new": 4, "only_ref": 6}, "verdict": "HOLDS", "reference": "v22:rearr_joint3_e30, machine class H200 (new)"}, "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 96, "ref": 85, "D": 0.11, "ci95": [0.05, 0.17], "only_new": 11, "only_ref": 0}, "verdict": "HOLDS", "reference": "v20:swapT_joint3_e30, machine class H200 (new)"}, "blocks_ranking_try": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 91, "D": 0.09, "ci95": [0.04, 0.15], "only_new": 9, "only_ref": 0}, "verdict": "HOLDS", "reference": "v20:ranking_v3a_e30, machine class H200 (new)"}, "press_button": {"sesoi": 0.15, "rule": "card 39's MAIN rule, reported beside", "finished": {"joint9_e30": 100, "press_fast_e30": 100}, "main": {"scenes": 100, "new": 5, "ref": 26, "D": -0.21, "ci95": [-0.31, -0.11], "only_new": 4, "only_ref": 25}, "verdict": "NO HELP"}, "observe_and_pickup": {"sesoi": 0.15, "rule": "card 39's MAIN rule, reported beside", "finished": {"joint9_e30": 100, "obs_arprop_e30": 100}, "main": {"scenes": 100, "new": 12, "ref": 16, "D": -0.04, "ci95": [-0.13, 0.05], "only_new": 8, "only_ref": 12}, "verdict": "NO HELP"}}, "card_verdict": "UNIFIED MODEL HOLDS", "uncertain_after_extension": ["cover_blocks", "battery_try"], "verdict": "UNIFIED MODEL HOLDS | put_back_block: HOLDS; swap_blocks: HOLDS; cover_blocks: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); battery_try: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); rearrange_blocks: HOLDS; swap_T: HOLDS; blocks_ranking_try: HOLDS; press_button: NO HELP; observe_and_pickup: NO HELP", "interference_alarm_e20": {"rule": "at e20 any of put_back / swap / cover / battery below 80 on the A40 (scenes 1-100)", "put_back_block": {"success": 100, "finished": 100}, "swap_blocks": {"success": 99, "finished": 100}, "cover_blocks": {"success": 98, "finished": 100}, "battery_try": {"success": 77, "finished": 100}, "fired": ["battery_try"], "state": "FIRED"}, "back_to_fable_condition_7": true, "back_to_fable_condition_9": true, "notify_user": true, "described": {"per_task_success": {"e30": {"put_back_block": {"success": 100, "finished": 100}, "swap_blocks": {"success": 100, "finished": 100}, "cover_blocks": {"success": 93, "finished": 100}, "battery_try": {"success
V23 C42: UNIFIED MODEL HOLDS | put_back_block: HOLDS; swap_blocks: HOLDS; cover_blocks: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); battery_try: UNCERTAIN at 100 pairs -> UNCERTAIN at 200 pairs (pre-set extension); rearrange_blocks: HOLDS; swap_T: HOLDS; blocks_ranking_try: HOLDS; press_button: NO HELP; observe_and_pickup: NO HELP
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C42-ext-verdict-batt.log):
```

[pool] 2026-12-12 06:09:11 exec A40-V23-C42-ext-verdict-batt GPU None 
[pool] 2026-12-12 06:09:20 A40-V23-C42-ext-verdict-batt: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C42-ext-verdict-batt.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C42-ext-verdict-batt.md
[queue5] 2026-12-12 06:22:59 A40-V23-C42-ext-verdict-batt: PASS  rc=0
```

## A40-fetch-press_dense-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_dense-e30.log):
```
[fetch] 2026-12-12 15:16:15 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:21:16 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:26:16 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:31:17 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:36:17 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:41:18 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:46:18 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:51:19 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 15:56:19 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:01:20 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:06:21 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:11:21 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:16:22 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:21:22 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:26:23 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:31:23 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:36:24 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:41:25 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:46:25 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:51:26 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 16:56:26 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 17:01:27 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 17:06:27 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 17:11:28 waiting for exports/press_dense_e30 on the relay
[fetch] 2026-12-12 17:16:29 waiting for exports/press_dense_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_dense-e30.log):
```

[pool] 2026-12-12 14:45:10 exec A40-fetch-press_dense-e30 GPU None 
[pool] 2026-12-12 14:45:19 A40-fetch-press_dense-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_dense-e30.log
```

## A40-fetch-press_evframes-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_evframes-e30.log):
```
[fetch] 2026-12-12 15:16:15 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:21:16 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:26:16 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:31:17 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:36:17 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:41:18 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:46:18 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:51:19 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 15:56:19 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:01:20 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:06:21 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:11:21 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:16:22 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:21:22 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:26:23 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:31:23 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:36:24 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:41:25 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:46:25 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:51:26 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 16:56:26 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 17:01:27 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 17:06:27 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 17:11:28 waiting for exports/press_evframes_e30 on the relay
[fetch] 2026-12-12 17:16:29 waiting for exports/press_evframes_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_evframes-e30.log):
```

[pool] 2026-12-12 14:45:10 exec A40-fetch-press_evframes-e30 GPU None 
[pool] 2026-12-12 14:45:19 A40-fetch-press_evframes-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_evframes-e30.log
```

## A40-v25-press-official (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-official.log):
```

[queue5] 2026-12-12 14:55:27 $ bash -c cd /workspace/FastWAM-memory2 && bash scripts/fullft/press_gen_more_a40.sh official
[pgen+] 2026-12-12 06:55:29 official: checkout 1686e0e Plan v25 section 3 (ablation 2, zero training): diag; GPU 0
[pgen+] dense_press_button_v1/IDENTITY.json fetched from the cache relay, sha256 ad4259a92e08 as in its manifest -> /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/official_IDENTITY.json
[pgen+] 2026-12-12 06:55:30 official: official demos already here: /workspace/FastWAM-memory2/outputs/memory_v2/press/demo_clean/press_button/aloha_agilex (50 hdf5); reader config /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/official_IDENTITY.json
Terminated
[pgen+] 2026-12-12 06:55:30 official finished, exit code 0; log /workspace/FastWAM-memory2/outputs/fullft/PRESS_GEN_MORE_official_20261212_0655.txt
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-official.log):
```

[pool] 2026-12-12 14:55:18 exec A40-v25-press-official GPU None 
[pool] 2026-12-12 14:55:27 A40-v25-press-official: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-official.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-official.md
[queue5] 2026-12-12 14:55:39 A40-v25-press-official: PASS  rc=0
```

## A40-v25-press-render (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-render.log):
```

[queue5] 2026-12-12 14:56:47 $ bash -c cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES bash scripts/fullft/press_gen_more_a40.sh render
[pgen+] 2026-12-12 06:56:48 render: checkout 1686e0e Plan v25 section 3 (ablation 2, zero training): diag; GPU 0
xargs: echo: terminated by signal 13
Terminated
[pgen+] 2026-12-12 07:06:02 render: render seeds 0 1 2 : gen exit 0
[gencheck] episode 0: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [574, 573]; instruction same True
[gencheck] episode 1: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [525, 526]; instruction same True
[gencheck] episode 2: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [625, 625]; instruction same True
GEN CHECK (background) PASS
[pgen+] 2026-12-12 07:06:06 render: card 8's render gate (background): exit 0
[pgen+] 2026-12-12 07:06:06 render: render gate PASS
Terminated
[pgen+] 2026-12-12 07:06:06 render finished, exit code 0; log /workspace/FastWAM-memory2/outputs/fullft/PRESS_GEN_MORE_render_20261212_0656.txt
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-render.log):
```

[pool] 2026-12-12 14:56:38 exec A40-v25-press-render GPU 0 
[pool] 2026-12-12 14:56:47 A40-v25-press-render: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-render.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-render.md
[queue5] 2026-12-12 15:06:16 A40-v25-press-render: PASS  rc=0
```

## A40-v25-press-gen-w0 (running, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w0.log):
```
[pgen+] 2026-12-12 14:53:11 worker0: alive
[pgen+] 2026-12-12 14:58:11 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 198 hdf5
[pgen+] 2026-12-12 15:08:11 worker0: alive
[pgen+] 2026-12-12 15:08:11 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 202 hdf5
[pgen+] 2026-12-12 15:18:11 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 208 hdf5
[pgen+] 2026-12-12 15:23:11 worker0: alive
[pgen+] 2026-12-12 15:28:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 213 hdf5
[pgen+] 2026-12-12 15:38:11 worker0: alive
[pgen+] 2026-12-12 15:38:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 219 hdf5
[pgen+] 2026-12-12 15:48:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 223 hdf5
[pgen+] 2026-12-12 15:53:11 worker0: alive
[pgen+] 2026-12-12 15:58:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 228 hdf5
[pgen+] 2026-12-12 16:08:11 worker0: alive
[pgen+] 2026-12-12 16:08:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 232 hdf5
[pgen+] 2026-12-12 16:18:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 238 hdf5
[pgen+] 2026-12-12 16:23:11 worker0: alive
[pgen+] 2026-12-12 16:28:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 243 hdf5
[pgen+] 2026-12-12 16:38:11 worker0: alive
[pgen+] 2026-12-12 16:38:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 248 hdf5
[pgen+] 2026-12-12 16:48:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 252 hdf5
[pgen+] 2026-12-12 16:53:11 worker0: alive
[pgen+] 2026-12-12 16:58:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 257 hdf5
[pgen+] 2026-12-12 17:08:11 worker0: alive
[pgen+] 2026-12-12 17:08:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 262 hdf5
[pgen+] 2026-12-12 17:18:12 worker0: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w0: 268 hdf5
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-gen-w0.log):
```

[pool] 2026-12-12 15:08:01 exec A40-v25-press-gen-w0 GPU 0 
[pool] 2026-12-12 15:08:11 A40-v25-press-gen-w0: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w0.log
```

## A40-v25-press-gen-w1 (running, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w1.log):
```
[pgen+] 2026-12-12 14:52:53 worker1: alive
[pgen+] 2026-12-12 14:52:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 196 hdf5
[pgen+] 2026-12-12 15:02:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 201 hdf5
[pgen+] 2026-12-12 15:07:53 worker1: alive
[pgen+] 2026-12-12 15:12:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 206 hdf5
[pgen+] 2026-12-12 15:22:53 worker1: alive
[pgen+] 2026-12-12 15:22:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 211 hdf5
[pgen+] 2026-12-12 15:32:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 217 hdf5
[pgen+] 2026-12-12 15:37:53 worker1: alive
[pgen+] 2026-12-12 15:42:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 222 hdf5
[pgen+] 2026-12-12 15:52:53 worker1: alive
[pgen+] 2026-12-12 15:52:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 227 hdf5
[pgen+] 2026-12-12 16:02:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 231 hdf5
[pgen+] 2026-12-12 16:07:53 worker1: alive
[pgen+] 2026-12-12 16:12:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 236 hdf5
[pgen+] 2026-12-12 16:22:53 worker1: alive
[pgen+] 2026-12-12 16:22:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 242 hdf5
[pgen+] 2026-12-12 16:32:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 247 hdf5
[pgen+] 2026-12-12 16:37:53 worker1: alive
[pgen+] 2026-12-12 16:42:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 254 hdf5
[pgen+] 2026-12-12 16:52:53 worker1: alive
[pgen+] 2026-12-12 16:52:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 259 hdf5
[pgen+] 2026-12-12 17:02:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 264 hdf5
[pgen+] 2026-12-12 17:07:53 worker1: alive
[pgen+] 2026-12-12 17:12:53 worker1: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w1: 270 hdf5
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-gen-w1.log):
```

[pool] 2026-12-12 15:22:43 exec A40-v25-press-gen-w1 GPU 1 
[pool] 2026-12-12 15:22:52 A40-v25-press-gen-w1: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w1.log
```

## A40-v25-press-gen-w2 (running, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w2.log):
```
[pgen+] 2026-12-12 14:52:53 worker2: alive
[pgen+] 2026-12-12 14:52:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 184 hdf5
[pgen+] 2026-12-12 15:02:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 190 hdf5
[pgen+] 2026-12-12 15:07:53 worker2: alive
[pgen+] 2026-12-12 15:12:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 195 hdf5
[pgen+] 2026-12-12 15:22:53 worker2: alive
[pgen+] 2026-12-12 15:22:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 199 hdf5
[pgen+] 2026-12-12 15:32:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 204 hdf5
[pgen+] 2026-12-12 15:37:53 worker2: alive
[pgen+] 2026-12-12 15:42:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 208 hdf5
[pgen+] 2026-12-12 15:52:53 worker2: alive
[pgen+] 2026-12-12 15:52:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 214 hdf5
[pgen+] 2026-12-12 16:02:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 218 hdf5
[pgen+] 2026-12-12 16:07:53 worker2: alive
[pgen+] 2026-12-12 16:12:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 222 hdf5
[pgen+] 2026-12-12 16:22:53 worker2: alive
[pgen+] 2026-12-12 16:22:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 227 hdf5
[pgen+] 2026-12-12 16:32:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 233 hdf5
[pgen+] 2026-12-12 16:37:53 worker2: alive
[pgen+] 2026-12-12 16:42:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 238 hdf5
[pgen+] 2026-12-12 16:52:53 worker2: alive
[pgen+] 2026-12-12 16:52:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 242 hdf5
[pgen+] 2026-12-12 17:02:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 247 hdf5
[pgen+] 2026-12-12 17:07:53 worker2: alive
[pgen+] 2026-12-12 17:12:53 worker2: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w2: 252 hdf5
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-gen-w2.log):
```

[pool] 2026-12-12 15:22:43 exec A40-v25-press-gen-w2 GPU 6 
[pool] 2026-12-12 15:22:53 A40-v25-press-gen-w2: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w2.log
```

## A40-v25-press-gen-w3 (running, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w3.log):
```
[pgen+] 2026-12-12 14:50:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 170 hdf5
[pgen+] 2026-12-12 14:55:51 worker3: alive
[pgen+] 2026-12-12 15:00:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 175 hdf5
[pgen+] 2026-12-12 15:10:51 worker3: alive
[pgen+] 2026-12-12 15:10:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 180 hdf5
[pgen+] 2026-12-12 15:20:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 185 hdf5
[pgen+] 2026-12-12 15:25:51 worker3: alive
[pgen+] 2026-12-12 15:30:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 189 hdf5
[pgen+] 2026-12-12 15:40:51 worker3: alive
[pgen+] 2026-12-12 15:40:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 195 hdf5
[pgen+] 2026-12-12 15:50:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 199 hdf5
[pgen+] 2026-12-12 15:55:51 worker3: alive
[pgen+] 2026-12-12 16:00:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 205 hdf5
[pgen+] 2026-12-12 16:10:51 worker3: alive
[pgen+] 2026-12-12 16:10:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 209 hdf5
[pgen+] 2026-12-12 16:20:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 214 hdf5
[pgen+] 2026-12-12 16:25:52 worker3: alive
[pgen+] 2026-12-12 16:30:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 218 hdf5
[pgen+] 2026-12-12 16:40:52 worker3: alive
[pgen+] 2026-12-12 16:40:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 223 hdf5
[pgen+] 2026-12-12 16:50:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 227 hdf5
[pgen+] 2026-12-12 16:55:52 worker3: alive
[pgen+] 2026-12-12 17:00:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 232 hdf5
[pgen+] 2026-12-12 17:10:52 worker3: alive
[pgen+] 2026-12-12 17:10:52 worker3: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/w3: 237 hdf5
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-gen-w3.log):
```

[pool] 2026-12-12 15:40:42 exec A40-v25-press-gen-w3 GPU 4 
[pool] 2026-12-12 15:40:51 A40-v25-press-gen-w3: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-gen-w3.log
```

## A40-v25-press-probe (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-probe.log):
```

[queue5] 2026-12-12 16:24:42 $ bash -c cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES bash scripts/fullft/press_gen_more_a40.sh probe
[pgen+] 2026-12-12 08:24:42 probe: checkout 3098be0 robomme_gen.py: register RoboMME's environments with; GPU 7
[pgen+] 2026-12-12 08:34:42 probe: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_press_more/probe: 4 hdf5
[pgen+] 2026-12-12 08:39:42 probe: alive
Terminated
[pgen+] 2026-12-12 08:40:40 probe: probe gen exit 0
Terminated
[pgen+] 2026-12-12 08:40:41 probe finished, exit code 0; log /workspace/FastWAM-memory2/outputs/fullft/PRESS_GEN_MORE_probe_20261212_0824.txt
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-press-probe.log):
```

[pool] 2026-12-12 16:24:33 exec A40-v25-press-probe GPU 7 
[pool] 2026-12-12 16:24:42 A40-v25-press-probe: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-press-probe.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-probe.md
[queue5] 2026-12-12 16:40:50 A40-v25-press-probe: PASS  rc=0
```

## A40-v25off-joint9_e30-press-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s0.log):
```
[decide] 2026-12-12 08:34:36 joint9_e30_off/on press_button seed=4300045 frame=896/1500 hist=3 policy=0.6s elapsed=293s
[decide] 2026-12-12 08:34:46 joint9_e30_off/on press_button seed=4300045 frame=928/1500 hist=3 policy=0.6s elapsed=303s
[decide] 2026-12-12 08:34:56 joint9_e30_off/on press_button seed=4300045 frame=960/1500 hist=3 policy=0.6s elapsed=313s
[decide] 2026-12-12 08:35:06 joint9_e30_off/on press_button seed=4300045 frame=992/1500 hist=3 policy=0.6s elapsed=324s
[decide] 2026-12-12 08:35:17 joint9_e30_off/on press_button seed=4300045 frame=1024/1500 hist=3 policy=0.6s elapsed=334s
[decide] 2026-12-12 08:35:27 joint9_e30_off/on press_button seed=4300045 frame=1056/1500 hist=3 policy=0.6s elapsed=344s
[decide] 2026-12-12 08:35:37 joint9_e30_off/on press_button seed=4300045 frame=1088/1500 hist=3 policy=0.6s elapsed=354s
[decide] 2026-12-12 08:35:47 joint9_e30_off/on press_button seed=4300045 frame=1120/1500 hist=3 policy=0.6s elapsed=364s
[decide] 2026-12-12 08:35:57 joint9_e30_off/on press_button seed=4300045 frame=1152/1500 hist=3 policy=0.6s elapsed=374s
[decide] 2026-12-12 08:36:07 joint9_e30_off/on press_button seed=4300045 frame=1184/1500 hist=3 policy=0.6s elapsed=384s
[decide] 2026-12-12 08:36:18 joint9_e30_off/on press_button seed=4300045 frame=1216/1500 hist=3 policy=0.6s elapsed=395s
[decide] 2026-12-12 08:36:28 joint9_e30_off/on press_button seed=4300045 frame=1248/1500 hist=3 policy=0.6s elapsed=405s
[decide] 2026-12-12 08:36:38 joint9_e30_off/on press_button seed=4300045 frame=1280/1500 hist=3 policy=0.6s elapsed=415s
[decide] 2026-12-12 08:36:48 joint9_e30_off/on press_button seed=4300045 frame=1312/1500 hist=3 policy=0.6s elapsed=425s
[decide] 2026-12-12 08:36:59 joint9_e30_off/on press_button seed=4300045 frame=1344/1500 hist=3 policy=0.6s elapsed=436s
[decide] 2026-12-12 08:37:09 joint9_e30_off/on press_button seed=4300045 frame=1376/1500 hist=3 policy=0.6s elapsed=446s
[decide] 2026-12-12 08:37:20 joint9_e30_off/on press_button seed=4300045 frame=1408/1500 hist=3 policy=0.6s elapsed=457s
[decide] 2026-12-12 08:37:30 joint9_e30_off/on press_button seed=4300045 frame=1440/1500 hist=3 policy=0.6s elapsed=467s
[decide] 2026-12-12 08:37:40 joint9_e30_off/on press_button seed=4300045 frame=1472/1500 hist=3 policy=0.6s elapsed=477s
[closed-loop] 2026-12-12 08:37:53 done  joint9_e30_off/on press_button seed=4300045 success=False targets=1500/1500 reward=0.0 lift=None  531s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      40     0.05  [0.01,0.17]         -    0.00     1437        -        -        -    0.6

[summary] 40 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-joint9_e30-press-s0.log):
```

[pool] 2026-12-12 15:03:58 exec A40-v25off-joint9_e30-press-s0 GPU 2 
[pool] 2026-12-12 15:04:07 A40-v25off-joint9_e30-press-s0: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s0.md
[queue5] 2026-12-12 16:40:12 A40-v25off-joint9_e30-press-s0: DONE  press_button/on n=40 pressed=40 n1_correct=6 n2_correct=9 confirmed=40 count_correct=2 success=2 prog=0.26
```

## A40-v25off-joint9_e30-press-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s1.log):
```
[decide] 2026-12-12 08:34:27 joint9_e30_off/on press_button seed=4300046 frame=896/1500 hist=3 policy=0.6s elapsed=293s
[decide] 2026-12-12 08:34:37 joint9_e30_off/on press_button seed=4300046 frame=928/1500 hist=3 policy=0.6s elapsed=303s
[decide] 2026-12-12 08:34:47 joint9_e30_off/on press_button seed=4300046 frame=960/1500 hist=3 policy=0.6s elapsed=313s
[decide] 2026-12-12 08:34:57 joint9_e30_off/on press_button seed=4300046 frame=992/1500 hist=3 policy=0.6s elapsed=323s
[decide] 2026-12-12 08:35:07 joint9_e30_off/on press_button seed=4300046 frame=1024/1500 hist=3 policy=0.6s elapsed=333s
[decide] 2026-12-12 08:35:17 joint9_e30_off/on press_button seed=4300046 frame=1056/1500 hist=3 policy=0.6s elapsed=343s
[decide] 2026-12-12 08:35:27 joint9_e30_off/on press_button seed=4300046 frame=1088/1500 hist=3 policy=0.6s elapsed=353s
[decide] 2026-12-12 08:35:37 joint9_e30_off/on press_button seed=4300046 frame=1120/1500 hist=3 policy=0.6s elapsed=363s
[decide] 2026-12-12 08:35:47 joint9_e30_off/on press_button seed=4300046 frame=1152/1500 hist=3 policy=0.6s elapsed=373s
[decide] 2026-12-12 08:35:57 joint9_e30_off/on press_button seed=4300046 frame=1184/1500 hist=3 policy=0.6s elapsed=383s
[decide] 2026-12-12 08:36:07 joint9_e30_off/on press_button seed=4300046 frame=1216/1500 hist=3 policy=0.6s elapsed=393s
[decide] 2026-12-12 08:36:18 joint9_e30_off/on press_button seed=4300046 frame=1248/1500 hist=3 policy=0.6s elapsed=403s
[decide] 2026-12-12 08:36:28 joint9_e30_off/on press_button seed=4300046 frame=1280/1500 hist=3 policy=0.6s elapsed=414s
[decide] 2026-12-12 08:36:39 joint9_e30_off/on press_button seed=4300046 frame=1312/1500 hist=3 policy=0.6s elapsed=424s
[decide] 2026-12-12 08:36:48 joint9_e30_off/on press_button seed=4300046 frame=1344/1500 hist=3 policy=0.6s elapsed=434s
[decide] 2026-12-12 08:36:59 joint9_e30_off/on press_button seed=4300046 frame=1376/1500 hist=3 policy=0.6s elapsed=445s
[decide] 2026-12-12 08:37:10 joint9_e30_off/on press_button seed=4300046 frame=1408/1500 hist=3 policy=0.6s elapsed=455s
[decide] 2026-12-12 08:37:20 joint9_e30_off/on press_button seed=4300046 frame=1440/1500 hist=3 policy=0.6s elapsed=465s
[decide] 2026-12-12 08:37:30 joint9_e30_off/on press_button seed=4300046 frame=1472/1500 hist=3 policy=0.6s elapsed=475s
[closed-loop] 2026-12-12 08:37:42 done  joint9_e30_off/on press_button seed=4300046 success=False targets=1500/1500 reward=0.0 lift=None  535s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      39     0.05  [0.01,0.17]         -    0.00     1436        -        -        -    0.6

[summary] 39 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-joint9_e30-press-s1.log):
```

[pool] 2026-12-12 15:03:58 exec A40-v25off-joint9_e30-press-s1 GPU 5 
[pool] 2026-12-12 15:04:07 A40-v25off-joint9_e30-press-s1: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s1.md
[queue5] 2026-12-12 16:40:01 A40-v25off-joint9_e30-press-s1: DONE  press_button/on n=39 pressed=39 n1_correct=6 n2_correct=9 confirmed=39 count_correct=2 success=2 prog=0.26
```

## A40-v25off-joint9_e30-press-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s2.log):
```
[decide] 2026-12-12 08:18:40 joint9_e30_off/on press_button seed=4300047 frame=896/1500 hist=3 policy=0.5s elapsed=284s
[decide] 2026-12-12 08:18:54 joint9_e30_off/on press_button seed=4300047 frame=928/1500 hist=3 policy=0.5s elapsed=298s
[decide] 2026-12-12 08:19:04 joint9_e30_off/on press_button seed=4300047 frame=960/1500 hist=3 policy=0.5s elapsed=308s
[decide] 2026-12-12 08:19:14 joint9_e30_off/on press_button seed=4300047 frame=992/1500 hist=3 policy=0.5s elapsed=317s
[decide] 2026-12-12 08:19:24 joint9_e30_off/on press_button seed=4300047 frame=1024/1500 hist=3 policy=0.5s elapsed=327s
[decide] 2026-12-12 08:19:34 joint9_e30_off/on press_button seed=4300047 frame=1056/1500 hist=3 policy=0.6s elapsed=337s
[decide] 2026-12-12 08:19:44 joint9_e30_off/on press_button seed=4300047 frame=1088/1500 hist=3 policy=0.5s elapsed=347s
[decide] 2026-12-12 08:19:56 joint9_e30_off/on press_button seed=4300047 frame=1120/1500 hist=3 policy=0.5s elapsed=359s
[decide] 2026-12-12 08:20:12 joint9_e30_off/on press_button seed=4300047 frame=1152/1500 hist=3 policy=0.5s elapsed=375s
[decide] 2026-12-12 08:20:26 joint9_e30_off/on press_button seed=4300047 frame=1184/1500 hist=3 policy=0.5s elapsed=390s
[decide] 2026-12-12 08:20:36 joint9_e30_off/on press_button seed=4300047 frame=1216/1500 hist=3 policy=0.5s elapsed=399s
[decide] 2026-12-12 08:20:46 joint9_e30_off/on press_button seed=4300047 frame=1248/1500 hist=3 policy=0.5s elapsed=409s
[decide] 2026-12-12 08:20:56 joint9_e30_off/on press_button seed=4300047 frame=1280/1500 hist=3 policy=0.5s elapsed=419s
[decide] 2026-12-12 08:21:05 joint9_e30_off/on press_button seed=4300047 frame=1312/1500 hist=3 policy=0.5s elapsed=428s
[decide] 2026-12-12 08:21:15 joint9_e30_off/on press_button seed=4300047 frame=1344/1500 hist=3 policy=0.6s elapsed=438s
[decide] 2026-12-12 08:21:25 joint9_e30_off/on press_button seed=4300047 frame=1376/1500 hist=3 policy=0.5s elapsed=448s
[decide] 2026-12-12 08:21:35 joint9_e30_off/on press_button seed=4300047 frame=1408/1500 hist=3 policy=0.5s elapsed=458s
[decide] 2026-12-12 08:21:45 joint9_e30_off/on press_button seed=4300047 frame=1440/1500 hist=3 policy=0.5s elapsed=468s
[decide] 2026-12-12 08:21:55 joint9_e30_off/on press_button seed=4300047 frame=1472/1500 hist=3 policy=0.5s elapsed=478s
[closed-loop] 2026-12-12 08:22:07 done  joint9_e30_off/on press_button seed=4300047 success=False targets=1500/1500 reward=0.0 lift=None  529s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      34     0.06  [0.02,0.19]         -    0.00     1426        -        -        -    0.6

[summary] 34 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-joint9_e30-press-s2.log):
```

[pool] 2026-12-12 15:03:58 exec A40-v25off-joint9_e30-press-s2 GPU 7 
[pool] 2026-12-12 15:04:07 A40-v25off-joint9_e30-press-s2: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s2.md
[queue5] 2026-12-12 16:24:06 A40-v25off-joint9_e30-press-s2: DONE  press_button/on n=34 pressed=34 n1_correct=6 n2_correct=8 confirmed=34 count_correct=2 success=2 prog=0.27
```

## A40-v25off-joint9_e30-press-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s3.log):
```
[decide] 2026-12-12 08:32:53 joint9_e30_off/on press_button seed=4300048 frame=896/1500 hist=3 policy=0.5s elapsed=297s
[decide] 2026-12-12 08:33:03 joint9_e30_off/on press_button seed=4300048 frame=928/1500 hist=3 policy=0.5s elapsed=307s
[decide] 2026-12-12 08:33:13 joint9_e30_off/on press_button seed=4300048 frame=960/1500 hist=3 policy=0.6s elapsed=317s
[decide] 2026-12-12 08:33:23 joint9_e30_off/on press_button seed=4300048 frame=992/1500 hist=3 policy=0.5s elapsed=327s
[decide] 2026-12-12 08:33:33 joint9_e30_off/on press_button seed=4300048 frame=1024/1500 hist=3 policy=0.5s elapsed=337s
[decide] 2026-12-12 08:33:43 joint9_e30_off/on press_button seed=4300048 frame=1056/1500 hist=3 policy=0.5s elapsed=347s
[decide] 2026-12-12 08:33:53 joint9_e30_off/on press_button seed=4300048 frame=1088/1500 hist=3 policy=0.5s elapsed=357s
[decide] 2026-12-12 08:34:03 joint9_e30_off/on press_button seed=4300048 frame=1120/1500 hist=3 policy=0.5s elapsed=367s
[decide] 2026-12-12 08:34:12 joint9_e30_off/on press_button seed=4300048 frame=1152/1500 hist=3 policy=0.5s elapsed=376s
[decide] 2026-12-12 08:34:22 joint9_e30_off/on press_button seed=4300048 frame=1184/1500 hist=3 policy=0.5s elapsed=386s
[decide] 2026-12-12 08:34:32 joint9_e30_off/on press_button seed=4300048 frame=1216/1500 hist=3 policy=0.6s elapsed=396s
[decide] 2026-12-12 08:34:42 joint9_e30_off/on press_button seed=4300048 frame=1248/1500 hist=3 policy=0.6s elapsed=406s
[decide] 2026-12-12 08:34:52 joint9_e30_off/on press_button seed=4300048 frame=1280/1500 hist=3 policy=0.5s elapsed=416s
[decide] 2026-12-12 08:35:02 joint9_e30_off/on press_button seed=4300048 frame=1312/1500 hist=3 policy=0.5s elapsed=426s
[decide] 2026-12-12 08:35:12 joint9_e30_off/on press_button seed=4300048 frame=1344/1500 hist=3 policy=0.5s elapsed=436s
[decide] 2026-12-12 08:35:21 joint9_e30_off/on press_button seed=4300048 frame=1376/1500 hist=3 policy=0.5s elapsed=445s
[decide] 2026-12-12 08:35:31 joint9_e30_off/on press_button seed=4300048 frame=1408/1500 hist=3 policy=0.5s elapsed=455s
[decide] 2026-12-12 08:35:41 joint9_e30_off/on press_button seed=4300048 frame=1440/1500 hist=3 policy=0.5s elapsed=465s
[decide] 2026-12-12 08:35:51 joint9_e30_off/on press_button seed=4300048 frame=1472/1500 hist=3 policy=0.5s elapsed=475s
[closed-loop] 2026-12-12 08:36:03 done  joint9_e30_off/on press_button seed=4300048 success=False targets=1500/1500 reward=0.0 lift=None  527s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      38     0.05  [0.01,0.17]         -    0.00     1434        -        -        -    0.6

[summary] 38 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-joint9_e30-press-s3.log):
```

[pool] 2026-12-12 15:04:38 exec A40-v25off-joint9_e30-press-s3 GPU 3 
[pool] 2026-12-12 15:04:48 A40-v25off-joint9_e30-press-s3: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s3.md
[queue5] 2026-12-12 16:38:16 A40-v25off-joint9_e30-press-s3: DONE  press_button/on n=38 pressed=38 n1_correct=6 n2_correct=9 confirmed=38 count_correct=2 success=2 prog=0.26
```

## A40-v25off-joint9_e30-press-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s4.log):
```
[decide] 2026-12-12 10:10:12 joint9_e30_off/on press_button seed=4300049 frame=1024/1500 hist=3 policy=0.6s elapsed=367s
[decide] 2026-12-12 10:10:22 joint9_e30_off/on press_button seed=4300049 frame=1056/1500 hist=3 policy=0.6s elapsed=378s
[decide] 2026-12-12 10:10:33 joint9_e30_off/on press_button seed=4300049 frame=1088/1500 hist=3 policy=0.6s elapsed=389s
[decide] 2026-12-12 10:10:44 joint9_e30_off/on press_button seed=4300049 frame=1120/1500 hist=3 policy=0.6s elapsed=399s
[decide] 2026-12-12 10:10:54 joint9_e30_off/on press_button seed=4300049 frame=1152/1500 hist=3 policy=0.6s elapsed=410s
[decide] 2026-12-12 10:11:05 joint9_e30_off/on press_button seed=4300049 frame=1184/1500 hist=3 policy=0.6s elapsed=420s
[decide] 2026-12-12 10:11:15 joint9_e30_off/on press_button seed=4300049 frame=1216/1500 hist=3 policy=0.6s elapsed=431s
[decide] 2026-12-12 10:11:26 joint9_e30_off/on press_button seed=4300049 frame=1248/1500 hist=3 policy=0.6s elapsed=441s
[decide] 2026-12-12 10:11:36 joint9_e30_off/on press_button seed=4300049 frame=1280/1500 hist=3 policy=0.6s elapsed=452s
[decide] 2026-12-12 10:11:47 joint9_e30_off/on press_button seed=4300049 frame=1312/1500 hist=3 policy=0.6s elapsed=463s
[decide] 2026-12-12 10:11:58 joint9_e30_off/on press_button seed=4300049 frame=1344/1500 hist=3 policy=0.6s elapsed=473s
[decide] 2026-12-12 10:12:08 joint9_e30_off/on press_button seed=4300049 frame=1376/1500 hist=3 policy=0.6s elapsed=484s
[decide] 2026-12-12 10:12:19 joint9_e30_off/on press_button seed=4300049 frame=1408/1500 hist=3 policy=0.6s elapsed=494s
[decide] 2026-12-12 10:12:29 joint9_e30_off/on press_button seed=4300049 frame=1440/1500 hist=3 policy=0.6s elapsed=505s
[decide] 2026-12-12 10:12:40 joint9_e30_off/on press_button seed=4300049 frame=1472/1500 hist=3 policy=0.6s elapsed=515s
[closed-loop] 2026-12-12 10:12:52 done  joint9_e30_off/on press_button seed=4300049 success=False targets=1500/1500 reward=0.0 lift=None  572s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      27     0.00  [0.00,0.12]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     27     0       2       0       25  0.500

[summary] 77 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-joint9_e30-press-s4.log):
```

[pool] 2026-12-12 16:38:29 exec A40-v25off-joint9_e30-press-s4 GPU 3 
[pool] 2026-12-12 16:38:38 A40-v25off-joint9_e30-press-s4: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-joint9_e30-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s4.md
[queue5] 2026-12-12 18:15:47 A40-v25off-joint9_e30-press-s4: DONE  press_button/on n=50 pressed=50 n1_correct=7 n2_correct=13 confirmed=50 count_correct=2 success=2 prog=0.25
```

## A40-v25off-press_fast_e30-press-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s0.log):
```
[decide] 2026-12-12 10:11:25 press_fast_e30_off/on press_button seed=4300045 frame=1024/1500 hist=3 policy=0.6s elapsed=330s
[decide] 2026-12-12 10:11:36 press_fast_e30_off/on press_button seed=4300045 frame=1056/1500 hist=3 policy=0.6s elapsed=340s
[decide] 2026-12-12 10:11:46 press_fast_e30_off/on press_button seed=4300045 frame=1088/1500 hist=3 policy=0.6s elapsed=350s
[decide] 2026-12-12 10:11:56 press_fast_e30_off/on press_button seed=4300045 frame=1120/1500 hist=3 policy=0.6s elapsed=360s
[decide] 2026-12-12 10:12:06 press_fast_e30_off/on press_button seed=4300045 frame=1152/1500 hist=3 policy=0.6s elapsed=371s
[decide] 2026-12-12 10:12:17 press_fast_e30_off/on press_button seed=4300045 frame=1184/1500 hist=3 policy=0.6s elapsed=381s
[decide] 2026-12-12 10:12:27 press_fast_e30_off/on press_button seed=4300045 frame=1216/1500 hist=3 policy=0.5s elapsed=391s
[decide] 2026-12-12 10:12:37 press_fast_e30_off/on press_button seed=4300045 frame=1248/1500 hist=3 policy=0.6s elapsed=401s
[decide] 2026-12-12 10:12:47 press_fast_e30_off/on press_button seed=4300045 frame=1280/1500 hist=3 policy=0.6s elapsed=412s
[decide] 2026-12-12 10:12:57 press_fast_e30_off/on press_button seed=4300045 frame=1312/1500 hist=3 policy=0.6s elapsed=422s
[decide] 2026-12-12 10:13:08 press_fast_e30_off/on press_button seed=4300045 frame=1344/1500 hist=3 policy=0.6s elapsed=432s
[decide] 2026-12-12 10:13:18 press_fast_e30_off/on press_button seed=4300045 frame=1376/1500 hist=3 policy=0.6s elapsed=443s
[decide] 2026-12-12 10:13:29 press_fast_e30_off/on press_button seed=4300045 frame=1408/1500 hist=3 policy=0.6s elapsed=453s
[decide] 2026-12-12 10:13:39 press_fast_e30_off/on press_button seed=4300045 frame=1440/1500 hist=3 policy=0.6s elapsed=463s
[decide] 2026-12-12 10:13:49 press_fast_e30_off/on press_button seed=4300045 frame=1472/1500 hist=3 policy=0.6s elapsed=474s
[closed-loop] 2026-12-12 10:14:02 done  press_fast_e30_off/on press_button seed=4300045 success=False targets=1500/1500 reward=0.0 lift=None  548s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      28     0.00  [0.00,0.12]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     28     0       2       0       26  0.500

[summary] 78 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-press_fast_e30-press-s0.log):
```

[pool] 2026-12-12 16:39:48 exec A40-v25off-press_fast_e30-press-s0 GPU 2 
[pool] 2026-12-12 16:39:58 A40-v25off-press_fast_e30-press-s0: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s0.md
[queue5] 2026-12-12 18:15:48 A40-v25off-press_fast_e30-press-s0: DONE  press_button/on n=28 pressed=28 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
```

## A40-v25off-press_fast_e30-press-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s1.log):
```
[decide] 2026-12-12 10:11:45 press_fast_e30_off/on press_button seed=4300046 frame=1024/1500 hist=3 policy=0.6s elapsed=335s
[decide] 2026-12-12 10:11:55 press_fast_e30_off/on press_button seed=4300046 frame=1056/1500 hist=3 policy=0.6s elapsed=345s
[decide] 2026-12-12 10:12:06 press_fast_e30_off/on press_button seed=4300046 frame=1088/1500 hist=3 policy=0.6s elapsed=355s
[decide] 2026-12-12 10:12:16 press_fast_e30_off/on press_button seed=4300046 frame=1120/1500 hist=3 policy=0.6s elapsed=366s
[decide] 2026-12-12 10:12:26 press_fast_e30_off/on press_button seed=4300046 frame=1152/1500 hist=3 policy=0.6s elapsed=376s
[decide] 2026-12-12 10:12:37 press_fast_e30_off/on press_button seed=4300046 frame=1184/1500 hist=3 policy=0.6s elapsed=386s
[decide] 2026-12-12 10:12:47 press_fast_e30_off/on press_button seed=4300046 frame=1216/1500 hist=3 policy=0.6s elapsed=396s
[decide] 2026-12-12 10:12:57 press_fast_e30_off/on press_button seed=4300046 frame=1248/1500 hist=3 policy=0.6s elapsed=407s
[decide] 2026-12-12 10:13:07 press_fast_e30_off/on press_button seed=4300046 frame=1280/1500 hist=3 policy=0.6s elapsed=417s
[decide] 2026-12-12 10:13:18 press_fast_e30_off/on press_button seed=4300046 frame=1312/1500 hist=3 policy=0.6s elapsed=428s
[decide] 2026-12-12 10:13:28 press_fast_e30_off/on press_button seed=4300046 frame=1344/1500 hist=3 policy=0.6s elapsed=438s
[decide] 2026-12-12 10:13:38 press_fast_e30_off/on press_button seed=4300046 frame=1376/1500 hist=3 policy=0.6s elapsed=448s
[decide] 2026-12-12 10:13:49 press_fast_e30_off/on press_button seed=4300046 frame=1408/1500 hist=3 policy=0.6s elapsed=459s
[decide] 2026-12-12 10:13:59 press_fast_e30_off/on press_button seed=4300046 frame=1440/1500 hist=3 policy=0.6s elapsed=469s
[decide] 2026-12-12 10:14:09 press_fast_e30_off/on press_button seed=4300046 frame=1472/1500 hist=3 policy=0.6s elapsed=479s
[closed-loop] 2026-12-12 10:14:23 done  press_fast_e30_off/on press_button seed=4300046 success=False targets=1500/1500 reward=0.0 lift=None  547s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      29     0.00  [0.00,0.12]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     29     0       2       0       27  0.500

[summary] 79 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-press_fast_e30-press-s1.log):
```

[pool] 2026-12-12 16:39:48 exec A40-v25off-press_fast_e30-press-s1 GPU 5 
[pool] 2026-12-12 16:39:58 A40-v25off-press_fast_e30-press-s1: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s1.md
[queue5] 2026-12-12 18:16:12 A40-v25off-press_fast_e30-press-s1: DONE  press_button/on n=29 pressed=29 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
```

## A40-v25off-press_fast_e30-press-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s2.log):
```
[decide] 2026-12-12 10:11:59 press_fast_e30_off/on press_button seed=4300047 frame=1024/1500 hist=3 policy=0.6s elapsed=362s
[decide] 2026-12-12 10:12:10 press_fast_e30_off/on press_button seed=4300047 frame=1056/1500 hist=3 policy=0.6s elapsed=373s
[decide] 2026-12-12 10:12:22 press_fast_e30_off/on press_button seed=4300047 frame=1088/1500 hist=3 policy=0.6s elapsed=385s
[decide] 2026-12-12 10:12:33 press_fast_e30_off/on press_button seed=4300047 frame=1120/1500 hist=3 policy=0.6s elapsed=395s
[decide] 2026-12-12 10:12:43 press_fast_e30_off/on press_button seed=4300047 frame=1152/1500 hist=3 policy=0.6s elapsed=406s
[decide] 2026-12-12 10:12:55 press_fast_e30_off/on press_button seed=4300047 frame=1184/1500 hist=3 policy=0.6s elapsed=418s
[decide] 2026-12-12 10:13:06 press_fast_e30_off/on press_button seed=4300047 frame=1216/1500 hist=3 policy=0.6s elapsed=429s
[decide] 2026-12-12 10:13:17 press_fast_e30_off/on press_button seed=4300047 frame=1248/1500 hist=3 policy=0.6s elapsed=440s
[decide] 2026-12-12 10:13:27 press_fast_e30_off/on press_button seed=4300047 frame=1280/1500 hist=3 policy=0.6s elapsed=450s
[decide] 2026-12-12 10:13:38 press_fast_e30_off/on press_button seed=4300047 frame=1312/1500 hist=3 policy=0.6s elapsed=461s
[decide] 2026-12-12 10:13:49 press_fast_e30_off/on press_button seed=4300047 frame=1344/1500 hist=3 policy=0.6s elapsed=472s
[decide] 2026-12-12 10:14:01 press_fast_e30_off/on press_button seed=4300047 frame=1376/1500 hist=3 policy=0.6s elapsed=483s
[decide] 2026-12-12 10:14:12 press_fast_e30_off/on press_button seed=4300047 frame=1408/1500 hist=3 policy=0.6s elapsed=495s
[decide] 2026-12-12 10:14:22 press_fast_e30_off/on press_button seed=4300047 frame=1440/1500 hist=3 policy=0.6s elapsed=505s
[decide] 2026-12-12 10:14:34 press_fast_e30_off/on press_button seed=4300047 frame=1472/1500 hist=3 policy=0.6s elapsed=517s
[closed-loop] 2026-12-12 10:14:47 done  press_fast_e30_off/on press_button seed=4300047 success=False targets=1500/1500 reward=0.0 lift=None  588s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      30     0.00  [0.00,0.11]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     30     0       2       0       28  0.500

[summary] 80 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-press_fast_e30-press-s2.log):
```

[pool] 2026-12-12 16:42:28 exec A40-v25off-press_fast_e30-press-s2 GPU 7 
[pool] 2026-12-12 16:42:38 A40-v25off-press_fast_e30-press-s2: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s2.md
[queue5] 2026-12-12 18:16:38 A40-v25off-press_fast_e30-press-s2: DONE  press_button/on n=30 pressed=30 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
```

## A40-v25off-press_fast_e30-press-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s3.log):
```
[decide] 2026-12-12 11:44:51 press_fast_e30_off/on press_button seed=4300048 frame=1024/1500 hist=3 policy=0.5s elapsed=341s
[decide] 2026-12-12 11:45:01 press_fast_e30_off/on press_button seed=4300048 frame=1056/1500 hist=3 policy=0.5s elapsed=350s
[decide] 2026-12-12 11:45:10 press_fast_e30_off/on press_button seed=4300048 frame=1088/1500 hist=3 policy=0.5s elapsed=360s
[decide] 2026-12-12 11:45:20 press_fast_e30_off/on press_button seed=4300048 frame=1120/1500 hist=3 policy=0.5s elapsed=369s
[decide] 2026-12-12 11:45:29 press_fast_e30_off/on press_button seed=4300048 frame=1152/1500 hist=3 policy=0.6s elapsed=379s
[decide] 2026-12-12 11:45:39 press_fast_e30_off/on press_button seed=4300048 frame=1184/1500 hist=3 policy=0.6s elapsed=388s
[decide] 2026-12-12 11:45:49 press_fast_e30_off/on press_button seed=4300048 frame=1216/1500 hist=3 policy=0.5s elapsed=398s
[decide] 2026-12-12 11:45:59 press_fast_e30_off/on press_button seed=4300048 frame=1248/1500 hist=3 policy=0.5s elapsed=408s
[decide] 2026-12-12 11:46:08 press_fast_e30_off/on press_button seed=4300048 frame=1280/1500 hist=3 policy=0.5s elapsed=418s
[decide] 2026-12-12 11:46:18 press_fast_e30_off/on press_button seed=4300048 frame=1312/1500 hist=3 policy=0.5s elapsed=427s
[decide] 2026-12-12 11:46:27 press_fast_e30_off/on press_button seed=4300048 frame=1344/1500 hist=3 policy=0.5s elapsed=437s
[decide] 2026-12-12 11:46:37 press_fast_e30_off/on press_button seed=4300048 frame=1376/1500 hist=3 policy=0.5s elapsed=446s
[decide] 2026-12-12 11:46:46 press_fast_e30_off/on press_button seed=4300048 frame=1408/1500 hist=3 policy=0.5s elapsed=456s
[decide] 2026-12-12 11:46:56 press_fast_e30_off/on press_button seed=4300048 frame=1440/1500 hist=3 policy=0.5s elapsed=465s
[decide] 2026-12-12 11:47:05 press_fast_e30_off/on press_button seed=4300048 frame=1472/1500 hist=3 policy=0.5s elapsed=475s
[closed-loop] 2026-12-12 11:47:17 done  press_fast_e30_off/on press_button seed=4300048 success=False targets=1500/1500 reward=0.0 lift=None  526s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      49     0.00  [0.00,0.07]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     49     0       2       0       47  0.500

[summary] 99 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-press_fast_e30-press-s3.log):
```

[pool] 2026-12-12 18:15:18 exec A40-v25off-press_fast_e30-press-s3 GPU 3 
[pool] 2026-12-12 18:15:28 A40-v25off-press_fast_e30-press-s3: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s3.md
[queue5] 2026-12-12 19:50:08 A40-v25off-press_fast_e30-press-s3: DONE  press_button/on n=49 pressed=49 n1_correct=4 n2_correct=1 confirmed=4 count_correct=0 success=0 prog=0.22
```

## A40-v25off-press_fast_e30-press-s4 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s4.log):
```
[decide] 2026-12-12 11:47:11 press_fast_e30_off/on press_button seed=4300049 frame=1024/1500 hist=3 policy=0.6s elapsed=333s
[decide] 2026-12-12 11:47:21 press_fast_e30_off/on press_button seed=4300049 frame=1056/1500 hist=3 policy=0.6s elapsed=343s
[decide] 2026-12-12 11:47:31 press_fast_e30_off/on press_button seed=4300049 frame=1088/1500 hist=3 policy=0.6s elapsed=353s
[decide] 2026-12-12 11:47:41 press_fast_e30_off/on press_button seed=4300049 frame=1120/1500 hist=3 policy=0.6s elapsed=363s
[decide] 2026-12-12 11:47:51 press_fast_e30_off/on press_button seed=4300049 frame=1152/1500 hist=3 policy=0.6s elapsed=373s
[decide] 2026-12-12 11:48:01 press_fast_e30_off/on press_button seed=4300049 frame=1184/1500 hist=3 policy=0.5s elapsed=383s
[decide] 2026-12-12 11:48:11 press_fast_e30_off/on press_button seed=4300049 frame=1216/1500 hist=3 policy=0.6s elapsed=393s
[decide] 2026-12-12 11:48:21 press_fast_e30_off/on press_button seed=4300049 frame=1248/1500 hist=3 policy=0.6s elapsed=403s
[decide] 2026-12-12 11:48:35 press_fast_e30_off/on press_button seed=4300049 frame=1280/1500 hist=3 policy=0.6s elapsed=417s
[decide] 2026-12-12 11:48:53 press_fast_e30_off/on press_button seed=4300049 frame=1312/1500 hist=3 policy=0.6s elapsed=436s
[decide] 2026-12-12 11:49:04 press_fast_e30_off/on press_button seed=4300049 frame=1344/1500 hist=3 policy=0.6s elapsed=446s
[decide] 2026-12-12 11:49:13 press_fast_e30_off/on press_button seed=4300049 frame=1376/1500 hist=3 policy=0.6s elapsed=456s
[decide] 2026-12-12 11:49:23 press_fast_e30_off/on press_button seed=4300049 frame=1408/1500 hist=3 policy=0.6s elapsed=466s
[decide] 2026-12-12 11:49:33 press_fast_e30_off/on press_button seed=4300049 frame=1440/1500 hist=3 policy=0.6s elapsed=475s
[decide] 2026-12-12 11:49:43 press_fast_e30_off/on press_button seed=4300049 frame=1472/1500 hist=3 policy=0.6s elapsed=486s
[closed-loop] 2026-12-12 11:49:55 done  press_fast_e30_off/on press_button seed=4300049 success=False targets=1500/1500 reward=0.0 lift=None  544s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint9_e30_off/on       press_button      50     0.04  [0.01,0.13]         -    0.00     1450        -        -        -    0.6
press_fast_e30_off/on   press_button      50     0.00  [0.00,0.07]         -    0.00     1500        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint9_e30_off/on        vs press_fast_e30_off/on     50     0       2       0       48  0.500

[summary] 100 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v25off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25off-press_fast_e30-press-s4.log):
```

[pool] 2026-12-12 18:15:58 exec A40-v25off-press_fast_e30-press-s4 GPU 2 
[pool] 2026-12-12 18:16:08 A40-v25off-press_fast_e30-press-s4: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25off-press_fast_e30-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s4.md
[queue5] 2026-12-12 19:52:47 A40-v25off-press_fast_e30-press-s4: DONE  press_button/on n=50 pressed=50 n1_correct=4 n2_correct=1 confirmed=4 count_correct=0 success=0 prog=0.22
```

## A40-D25-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-D25-report.log):
```

[queue5] 2026-12-12 19:51:06 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/diag_v25.py d25

== e17:press_v3c_e30: success 17; slopes 0.996 / 0.953

== v23:joint4p_e30: success 11; slopes 0.551 / 1.115

== v23:joint9_e30: success 5; slopes 0.073 / 0.083

== e17:press_fast_e30: success 26; slopes 1.007 / 1.067

== v23:joint9_e30: success 5; slopes 0.073 / 0.083

== v25off:joint9_e30_off: success 2; slopes 0.106 / 0.012

== e17:press_fast_e30: success 26; slopes 1.007 / 1.067

== v25off:press_fast_e30_off: success 0; slopes 5.066 / 4.504
{"run": "plan v25 section 3, ablation 2: press_button along the number of co-trained tasks (same writer) and with the record off at test time; cover_blocks single vs nine tasks", "press": {"press_v3c_e30": {"what": "single task, v3c writer (17)", "finished": 100, "success": 17, "described": {"n1_error": {"over": 20, "right": 69, "under": 11}, "n2_error": {"over": 61, "right": 25, "under": 14}, "success": 17, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 0.996, "table_card_to_pressed": {"1": {"0": 1, "1": 6, "2": 3}, "2": {"1": 1, "2": 8, "3": 1}, "3": {"2": 2, "3": 12, "4": 1, "8": 1}, "4": {"4": 8, "5": 2}, "5": {"4": 5, "5": 10, "6": 1, "7": 1}, "6": {"6": 9, "7": 3, "8": 1}, "7": {"7": 10, "8": 1, "9": 1, "10": 1}, "8": {"3": 1, "8": 1, "9": 1, "10": 1}, "9": {"8": 1, "9": 5, "10": 1}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 0.953, "table_card_to_pressed": {"1": {"1": 11, "2": 7, "3": 7, "4": 1, "6": 1}, "2": {"1": 6, "2": 4, "3": 5, "4": 2, "7": 1, "11": 1}, "3": {"2": 1, "3": 4, "4": 1, "5": 4, "6": 2, "7": 1, "8": 4, "9": 1, "12": 1}, "4": {"2": 1, "3": 1, "4": 2, "6": 7, "7": 3, "8": 1, "9": 1}, "5": {"3": 2, "5": 1, "6": 3, "8": 2, "13": 1}, "6": {"5": 1, "6": 1, "7": 2, "8": 1}, "7": {"6": 1, "7": 1, "8": 1}, "8": {"8": 1}, "9": {"8": 1}}}, "success": 17}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 3.764, "N1": -0.332, "N2": 0.738}, "r2": 0.451}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 4.018, "N1": -0.042, "N2": 0.696, "n1": -0.308}, "r2": 0.463}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.168, "N1": 0.996}, "r2": 0.844}, "success_by_N1_plus_N2": {"2": "0/2", "3": "0/3", "4": "0/2", "5": "1/10", "6": "2/10", "7": "2/16", "8": "4/13", "9": "2/21", "10": "6/23"}}}, "joint4p_e30": {"what": "four tasks put + swap + rearrange + press, v3c writer (11)", "finished": 100, "success": 11, "described": {"n1_error": {"over": 8, "right": 45, "under": 47}, "n2_error": {"over": 56, "right": 33, "under": 11}, "success": 11, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 0.551, "table_card_to_pressed": {"1": {"1": 8, "2": 2}, "2": {"1": 1, "2": 9}, "3": {"3": 10, "4": 2, "6": 1, "7": 2, "8": 1}, "4": {"2": 1, "3": 2, "4": 7}, "5": {"2": 1, "3": 4, "4": 5, "5": 7}, "6": {"3": 3, "4": 3, "5": 5, "6": 2}, "7": {"2": 1, "3": 2, "4": 1, "5": 6, "6": 2, "7": 1}, "8": {"3": 1, "4": 1, "7": 1, "8": 1}, "9": {"5": 1, "6": 2, "7": 2, "8": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 1.115, "table_card_to_pressed": {"1": {"1": 25, "2": 2}, "2": {"1": 6, "2": 3, "3": 2, "4": 2, "5": 3, "6": 3}, "3": {"3": 1, "5": 8, "6": 3, "7": 4, "8": 3}, "4": {"2": 1, "4": 1, "5": 4, "6": 4, "7": 5, "10": 1}, "5": {"6": 3, "7": 3, "8": 3}, "6": {"4": 1, "5": 1, "6": 1, "7": 1, "8": 1}, "7": {"6": 1, "7": 1, "8": 1}, "8": {"7": 1}, "9": {"9": 1}}}, "success": 11}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 2.165, "N1": -0.187, "N2
DIAG V25 D25: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-D25-report.log):
```

[pool] 2026-12-12 19:50:57 exec A40-D25-report GPU None 
[pool] 2026-12-12 19:51:06 A40-D25-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-D25-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-D25-report.md
[queue5] 2026-12-12 20:33:31 A40-D25-report: PASS  rc=0
```

## A40-v25-genprogress-1 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-genprogress-1.log):
```

[queue5] 2026-12-13 00:35:59 $ bash -c cd /workspace/FastWAM-memory2 && bash scripts/fullft/gen_progress_v25.sh
{"at": "2026-12-12 16:35:59", "press_workers": {"w0": {"hdf5": 247, "finished": false, "newest_min_ago": 0.0}, "w1": {"hdf5": 249, "finished": false, "newest_min_ago": 1.6}, "w2": {"hdf5": 235, "finished": false, "newest_min_ago": 0.4}, "w3": {"hdf5": 220, "finished": false, "newest_min_ago": 1.9}}, "robomme": {"PickXtimes": {"tries": 179, "kept": 179, "gen_json": false}, "BinFill": {"tries": 149, "kept": 127, "gen_json": false}, "convert_records": false}}
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-genprogress-1.log):
```

[pool] 2026-12-13 00:35:50 exec A40-v25-genprogress-1 GPU None 
[pool] 2026-12-13 00:35:59 A40-v25-genprogress-1: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-genprogress-1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-genprogress-1.md
[queue5] 2026-12-13 00:36:08 A40-v25-genprogress-1: PASS  rc=0
```

## A40-v25-genprogress-2 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-genprogress-2.log):
```

[queue5] 2026-12-13 00:36:39 $ bash -c for i in 1 2 3 4 5 6; do sleep 1800; echo waiting $i; done && cd /workspace/FastWAM-memory2 && bash scripts/fullft/gen_progress_v25.sh
waiting 1
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v25-genprogress-2.log):
```

[pool] 2026-12-13 00:36:30 exec A40-v25-genprogress-2 GPU None 
[pool] 2026-12-13 00:36:39 A40-v25-genprogress-2: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v25-genprogress-2.log
```

## A40-fetch-joint4_s19-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s19-e30.log):
```
[fetch] 2026-12-12 15:19:32 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:24:32 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:29:33 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:34:33 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:39:34 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:44:36 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:49:37 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:54:37 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 15:59:38 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:04:38 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:09:39 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:14:40 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:19:40 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:24:41 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:29:41 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:34:42 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:39:42 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:44:43 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:49:43 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:54:44 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 16:59:45 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 17:04:45 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 17:09:46 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 17:14:46 waiting for exports/joint4_s19_e30 on the relay
[fetch] 2026-12-12 17:19:47 waiting for exports/joint4_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint4_s19-e30.log):
```

[pool] 2026-12-10 12:42:39 exec A40-fetch-joint4_s19-e30 GPU None 
[pool] 2026-12-10 12:42:48 A40-fetch-joint4_s19-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s19-e30.log
```

## A40-fetch-swapT_g400_s18-e10 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_g400_s18-e10.log):
```
[fetch] 2026-12-12 10:49:02 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 10:54:02 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 10:59:03 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:04:03 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:09:04 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:14:05 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:19:05 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:24:06 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:29:06 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:34:07 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:39:07 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:44:08 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:49:08 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:54:09 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] 2026-12-12 11:59:09 waiting for exports/swapT_g400_s18_e10 on the relay
[fetch] disk before: /dev/sdb         19T   13T  4.9T  72% /workspace/FastWAM-memory2
[fetch] 2026-12-12 12:04:10 fetching swapT_g400_s18_e10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/swapT_g400_s18_e10/export_e10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/swapT_g400_s18_e10/export_e10.pt (12042506565 bytes)
[relay] get hhyfred/memwam-fullft/exports/swapT_g400_s18_e10/export_e10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/swapT_g400_s18_e10/export_e10.pt.sha256 (80 bytes)
export_e10.pt: OK
total 11760288
drwxr-xr-x   2 root root        4096 Dec 12 12:12 .
drwxr-xr-x 181 root root       12288 Dec 12 12:04 ..
-rw-r--r--   1 root root 12042506565 Dec 12 12:11 export_e10.pt
-rw-r--r--   1 root root          80 Dec 12 12:12 export_e10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_g400_s18-e10.log):
```

[pool] 2026-12-10 12:42:39 exec A40-fetch-swapT_g400_s18-e10 GPU None 
[pool] 2026-12-10 12:42:48 A40-fetch-swapT_g400_s18-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_g400_s18-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-swapT_g400_s18-e10.md
[queue5] 2026-12-12 20:12:19 A40-fetch-swapT_g400_s18-e10: PASS  rc=0
```

## A40-v24fb-swapT_g400_s18-e10-smoke (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-smoke.log):
```
[decide] 2026-12-12 12:38:02 swapT_g400_s18_e10_smoke/on swap_T seed=4300000 frame=256/600 hist=3 policy=0.6s elapsed=103s
[decide] 2026-12-12 12:38:12 swapT_g400_s18_e10_smoke/on swap_T seed=4300000 frame=288/600 hist=3 policy=0.6s elapsed=113s
[closed-loop] 2026-12-12 12:38:16 done  swapT_g400_s18_e10_smoke/on swap_T seed=4300000 success=True targets=291/600 reward=1.0 lift=None  157s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
battery_arprop_s18_e30_smoke/onbattery_try        1     1.00  [0.21,1.00]         -    0.00      578        -        -        -    0.6
obs_arprop_s18_e30_smoke/onobserve_and_pickup   1     0.00  [0.00,0.79]         -    0.00      250        -        -        -    0.5
press_fast_s18_e30_smoke/onpress_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.5
press_g400_20_e20_smoke/onpress_button       1     1.00  [0.21,1.00]         -    0.00      310        -        -        -    0.5
rank_g200_e5_smoke/on   blocks_ranking_try   1     0.00  [0.00,0.79]      1.00    0.00     3500        -        -        -    0.6
swapT_fd_e30_smoke/on   swap_T             1     0.00  [0.00,0.79]         -    0.00      600        -        -        -    0.6
swapT_fd_s18_e30_smoke/onswap_T             1     0.00  [0.00,0.79]         -    0.00      600        -        -        -    0.5
swapT_g400_e10_smoke/on swap_T             1     1.00  [0.21,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_smoke/onswap_T             1     1.00  [0.21,1.00]         -    1.00      291        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30_smoke/on vs press_g400_20_e20_smoke/on   1     0       0       1        0  1.000
  swapT_fd_e30_smoke/on    vs swapT_fd_s18_e30_smoke/on   1     0       0       0        1  1.000
  swapT_fd_e30_smoke/on    vs swapT_g400_e10_smoke/on    1     0       0       1        0  1.000
  swapT_fd_e30_smoke/on    vs swapT_g400_s18_e10_smoke/on   1     0       0       1        0  1.000
  swapT_fd_s18_e30_smoke/on vs swapT_g400_e10_smoke/on    1     0       0       1        0  1.000
  swapT_fd_s18_e30_smoke/on vs swapT_g400_s18_e10_smoke/on   1     0       0       1        0  1.000
  swapT_g400_e10_smoke/on  vs swapT_g400_s18_e10_smoke/on   1     1       0       0        0  1.000

[summary] 9 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 20:38:26 A40-v24fb-swapT_g400_s18-e10-smoke: PASS  swap_T/on n=1  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s0.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            19     1.00  [0.83,1.00]         -    1.00      291        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     19     2       0      17        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     19     2       0      17        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     19    19       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     19    19       0       0        0  1.000

[summary] 1119 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:07:10 A40-v24fb-swapT_g400_s18-e10-swapT-s0: DONE  swap_T/on n=19  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s1.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            20     1.00  [0.84,1.00]         -    1.00      291        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     20     2       0      18        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     20     2       0      18        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     20    20       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     20    20       0       0        0  1.000

[summary] 1120 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:08:58 A40-v24fb-swapT_g400_s18-e10-swapT-s1: DONE  swap_T/on n=20  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s2.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            46     1.00  [0.92,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     46     7       0      39        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     46     8       0      38        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     46    46       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     46    46       0       0        0  1.000

[summary] 1146 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:38:10 A40-v24fb-swapT_g400_s18-e10-swapT-s2: DONE  swap_T/on n=46  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s3.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            48     1.00  [0.93,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     48     7       0      41        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     48     8       0      40        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     48    48       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     48    48       0       0        0  1.000

[summary] 1148 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:39:21 A40-v24fb-swapT_g400_s18-e10-swapT-s3: DONE  swap_T/on n=48  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s4 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s4.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            65     1.00  [0.94,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     65     9       0      56        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     65     9       0      56        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     65    65       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     65    65       0       0        0  1.000

[summary] 1165 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:52:26 A40-v24fb-swapT_g400_s18-e10-swapT-s4: DONE  swap_T/on n=65  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s5 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s5.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            70     1.00  [0.95,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     70    10       0      60        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     70     9       0      61        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     70    70       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     70    70       0       0        0  1.000

[summary] 1170 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 21:56:29 A40-v24fb-swapT_g400_s18-e10-swapT-s5: DONE  swap_T/on n=70  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s6 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s6.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            86     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     86    13       0      73        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     86    10       0      76        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     86    86       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     86    86       0       0        0  1.000

[summary] 1186 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:09:07 A40-v24fb-swapT_g400_s18-e10-swapT-s6: DONE  swap_T/on n=86  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s7 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s7.log):
```
rank_g200_e3/on         blocks_ranking_try 100     0.60  [0.50,0.69]      1.00    0.00     2271        -        -        -    0.6
rank_g200_e5/on         blocks_ranking_try 100     0.61  [0.51,0.70]      1.00    0.00     2134        -        -        -    0.6
swapT_fd_e30/on         swap_T           100     0.15  [0.09,0.23]         -    0.15      554        -        -        -    0.6
swapT_fd_s18_e30/on     swap_T           100     0.13  [0.08,0.21]         -    0.13      562        -        -        -    0.6
swapT_g400_e10/on       swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_e5/on        swap_T           100     1.00  [0.96,1.00]         -    1.00      293        -        -        -    0.6
swapT_g400_s18_e10/on   swap_T            88     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     88    13       0      75        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     88    10       0      78        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     88    88       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     88    88       0       0        0  1.000

[summary] 1188 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:09:46 A40-v24fb-swapT_g400_s18-e10-swapT-s7: DONE  swap_T/on n=88  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s8 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s8.log):
```
swapT_g400_s18_e10/on   swap_T            98     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T             4     1.00  [0.51,1.00]         -    1.00      294        -        -        -    2.4

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on     98    15       0      83        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on   4     0       0       4        0  0.125
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on     98    13       0      85        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on   4     0       0       4        0  0.125
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on     98    98       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on   4     4       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on     98    98       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on   4     4       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on   4     4       0       0        0  1.000

[summary] 1202 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:22:54 A40-v24fb-swapT_g400_s18-e10-swapT-s8: DONE  swap_T/on n=98  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT-s9.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T             6     1.00  [0.61,1.00]         -    1.00      292        -        -        -    2.4

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on   6     0       0       6        0  0.031
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on   6     0       0       6        0  0.031
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on   6     6       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on   6     6       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on   6     6       0       0        0  1.000

[summary] 1206 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:26:52 A40-v24fb-swapT_g400_s18-e10-swapT-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s0.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            30     1.00  [0.89,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  30     5       0      25        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  30     6       0      24        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  30    30       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  30    30       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  30    30       0       0        0  1.000

[summary] 1230 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:51:01 A40-v24fb-swapT_g400_s18-e10-swapT50-s0: DONE  swap_T/on n=30  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s1.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            31     1.00  [0.89,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  31     5       0      26        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  31     6       0      25        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  31    31       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  31    31       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  31    31       0       0        0  1.000

[summary] 1231 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 22:51:50 A40-v24fb-swapT_g400_s18-e10-swapT50-s1: DONE  swap_T/on n=31  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s2 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s2.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            42     1.00  [0.92,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  42     6       0      36        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  42     8       0      34        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  42    42       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  42    42       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  42    42       0       0        0  1.000

[summary] 1242 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:03:28 A40-v24fb-swapT_g400_s18-e10-swapT50-s2: DONE  swap_T/on n=42  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s3.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            46     1.00  [0.92,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  46     7       0      39        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  46     8       0      38        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  46    46       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  46    46       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  46    46       0       0        0  1.000

[summary] 1246 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:07:29 A40-v24fb-swapT_g400_s18-e10-swapT50-s3: DONE  swap_T/on n=46  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s4.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            70     1.00  [0.95,1.00]         -    1.00      293        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  70    11       0      59        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  70     9       0      61        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  70    70       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  70    70       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  70    70       0       0        0  1.000

[summary] 1270 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:32:54 A40-v24fb-swapT_g400_s18-e10-swapT50-s4: DONE  swap_T/on n=70  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s5.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            73     1.00  [0.95,1.00]         -    1.00      293        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  73    11       0      62        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  73     9       0      64        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  73    73       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  73    73       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  73    73       0       0        0  1.000

[summary] 1273 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:34:07 A40-v24fb-swapT_g400_s18-e10-swapT50-s5: DONE  swap_T/on n=73  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s6.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            81     1.00  [0.95,1.00]         -    1.00      293        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  81    11       0      70        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  81     9       0      72        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  81    81       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  81    81       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  81    81       0       0        0  1.000

[summary] 1281 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:44:52 A40-v24fb-swapT_g400_s18-e10-swapT50-s6: DONE  swap_T/on n=81  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s7 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s7.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            85     1.00  [0.96,1.00]         -    1.00      293        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  85    13       0      72        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  85    10       0      75        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  85    85       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  85    85       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  85    85       0       0        0  1.000

[summary] 1285 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 23:48:39 A40-v24fb-swapT_g400_s18-e10-swapT50-s7: DONE  swap_T/on n=85  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s8.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T            99     1.00  [0.96,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on  99    15       0      84        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on  99    13       0      86        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on  99    99       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on  99    99       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on  99    99       0       0        0  1.000

[summary] 1299 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-13 00:14:14 A40-v24fb-swapT_g400_s18-e10-swapT50-s8: DONE  swap_T/on n=99  prog=0.00
```

## A40-v24fb-swapT_g400_s18-e10-swapT50-s9 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24fb-swapT_g400_s18-e10-swapT50-s9.log):
```
swapT_g400_s18_e10/on   swap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    0.6
swapT_g400_s18_e10_s50/onswap_T           100     1.00  [0.96,1.00]         -    1.00      292        -        -        -    2.3

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  press_fast_s18_e30/on    vs press_g400_20_e15/on     100     2       4      44       50  0.000
  press_fast_s18_e30/on    vs press_g400_20_e20/on     100     5       1      45       49  0.000
  press_g400_20_e15/on     vs press_g400_20_e20/on     100    28      18      22       32  0.636
  rank_g200_e3/on          vs rank_g200_e5/on          100    44      16      17       23  1.000
  swapT_fd_e30/on          vs swapT_fd_s18_e30/on      100     5      10       8       77  0.815
  swapT_fd_e30/on          vs swapT_g400_e10/on        100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_e5/on         100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10/on    100    15       0      85        0  0.000
  swapT_fd_e30/on          vs swapT_g400_s18_e10_s50/on 100    15       0      85        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e10/on        100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_e5/on         100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10/on    100    13       0      87        0  0.000
  swapT_fd_s18_e30/on      vs swapT_g400_s18_e10_s50/on 100    13       0      87        0  0.000
  swapT_g400_e10/on        vs swapT_g400_e5/on         100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e10/on        vs swapT_g400_s18_e10_s50/on 100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10/on    100   100       0       0        0  1.000
  swapT_g400_e5/on         vs swapT_g400_s18_e10_s50/on 100   100       0       0        0  1.000
  swapT_g400_s18_e10/on    vs swapT_g400_s18_e10_s50/on 100   100       0       0        0  1.000

[summary] 1300 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24fb-swapT_g400_s18-e10-swapT50-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-13 00:15:14 A40-v24fb-swapT_g400_s18-e10-swapT50-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-V24FB-DESC-swapT_g400_s18 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V24FB-DESC-swapT_g400_s18.log):
```

[queue5] 2026-12-13 00:15:23 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_describe.py v24 swapT_g400_s18_e10 swap_T && cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_describe.py v24 swapT_g400_s18_e10_s50 swap_T
[desc] v24:swapT_g400_s18_e10 swap_T: 100/100
V23 DESCRIBED
[desc] v24:swapT_g400_s18_e10_s50 swap_T: 100/100
V23 DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V24FB-DESC-swapT_g400_s18.log):
```

[pool] 2026-12-13 00:15:14 exec A40-V24FB-DESC-swapT_g400_s18 GPU None 
[pool] 2026-12-13 00:15:23 A40-V24FB-DESC-swapT_g400_s18: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V24FB-DESC-swapT_g400_s18.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V24FB-DESC-swapT_g400_s18.md
[queue5] 2026-12-13 00:15:32 A40-V24FB-DESC-swapT_g400_s18: PASS  rc=0
```

## A40-fetch-ar_joint4_s18-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4_s18-e30.log):
```
[fetch] 2026-12-12 15:19:32 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:24:33 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:29:33 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:34:34 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:39:34 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:44:35 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:49:35 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:54:36 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 15:59:37 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:04:37 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:09:38 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:14:38 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:19:39 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:24:39 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:29:40 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:34:40 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:39:41 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:44:41 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:49:42 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:54:43 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 16:59:43 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 17:04:44 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 17:09:44 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 17:14:45 waiting for exports/ar_joint4_s18_e30 on the relay
[fetch] 2026-12-12 17:19:45 waiting for exports/ar_joint4_s18_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-ar_joint4_s18-e30.log):
```

[pool] 2026-12-10 12:42:39 exec A40-fetch-ar_joint4_s18-e30 GPU None 
[pool] 2026-12-10 12:42:48 A40-fetch-ar_joint4_s18-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4_s18-e30.log
```

## A40-fetch-press_g400_s18-e10 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400_s18-e10.log):
```
[fetch] 2026-12-12 15:19:32 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:24:32 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:29:33 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:34:33 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:39:34 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:44:36 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:49:37 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:54:37 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 15:59:38 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:04:38 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:09:39 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:14:40 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:19:40 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:24:41 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:29:41 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:34:42 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:39:42 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:44:43 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:49:43 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:54:44 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 16:59:45 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 17:04:45 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 17:09:46 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 17:14:46 waiting for exports/press_g400_s18_e10 on the relay
[fetch] 2026-12-12 17:19:47 waiting for exports/press_g400_s18_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_g400_s18-e10.log):
```

[pool] 2026-12-11 06:43:43 exec A40-fetch-press_g400_s18-e10 GPU None 
[pool] 2026-12-11 06:43:52 A40-fetch-press_g400_s18-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400_s18-e10.log
```

## A40-R2-arprop-PickXtimes (pending, attempt 1, GPU 3)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 3,
  "time": "2026-12-07 18:20:08",
  "why": "rc=1: missing file"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-R2-arprop-PickXtimes.log):
```
drwxr-xr-x 161 root root        4096 Dec  7 10:06 ..
-rw-r--r--   1 root root 12042379525 Dec  7 10:19 export_e20.pt
-rw-r--r--   1 root root          80 Dec  7 10:19 export_e20.pt.sha256
[robomme-eval] 2026-12-07 18:20:05 job {"task": "PickXtimes", "dataset": "test", "episodes": null, "max_steps": 1300, "label": "robomme_r2_arprop_e20_PickXtimes"}; export /workspace/FastWAM-memory2/outputs/fullft/exports/robomme_r2_arprop_e20/export_e20.pt
[robomme-eval] 2026-12-07 18:20:08 FAILED (server exit 1; /workspace/FastWAM-memory2/outputs/robomme/closed_loop/robomme_r2_arprop_e20_PickXtimes/policy.log)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/src/fastwam/fullft/robomme_policy.py", line 131, in __init__
    self.model, self.cfg, _ = load_export(checkpoint, device)
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/src/fastwam/fullft/online.py", line 42, in load_export
    model = FullModel.from_release(cfg.model.architecture, cfg.model.base, rule.variant, rule.event_slots,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/src/fastwam/fullft/model.py", line 179, in from_release
    payload = torch.load(base, map_location="cpu", weights_only=True, mmap=True)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/torch/serialization.py", line 1327, in load
    with _open_file_like(f, "rb") as opened_file:
         ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/torch/serialization.py", line 659, in _open_file_like
    return _open_file(name_or_buffer, mode)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/torch/serialization.py", line 640, in __init__
    super().__init__(open(name, mode))
                     ^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/workspace/FastWAM/resources/base/libero_optional_idm_2cam224.pt'
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-R2-arprop-PickXtimes.log):
```

[pool] 2026-12-07 18:06:22 exec A40-R2-arprop-PickXtimes GPU 3 
[pool] 2026-12-07 18:06:31 A40-R2-arprop-PickXtimes: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-R2-arprop-PickXtimes.log
[pool] 2026-12-07 18:20:08 A40-R2-arprop-PickXtimes: attempt 1 failed (rc=1: missing file); retry after 18:30 on any empty GPU
```

## A40-fetch-swapT_joint3_ow-e10 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:34",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:24:30 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:34:31 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:44:32 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:54:34 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:09:35 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:19:36 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:29:37 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:39:38 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:44:39 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:54:40 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 17:04:41 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 17:14:42 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/swapT_joint3_ow_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e10.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-07 14:49:34 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log
```

## A40-fetch-swapT_joint3_ow-e20 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:34",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log):
```
[fetch] 2026-12-12 15:19:30 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:24:30 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:29:31 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:34:31 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:39:32 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:44:32 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:49:33 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:54:33 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 15:59:34 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:04:35 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:09:35 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:14:36 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:19:36 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:24:37 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:29:37 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:34:38 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:39:38 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:44:39 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:49:40 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:54:40 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 16:59:41 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 17:04:41 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 17:09:42 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 17:14:42 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-12 17:19:43 waiting for exports/swapT_joint3_ow_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e20.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-07 14:49:34 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log
```

## A40-fetch-rearr_pw_h100_s19-e30 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:34",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[fetch] 2026-12-12 15:19:34 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:24:34 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:29:35 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:34:35 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:39:36 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:44:37 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:49:37 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:54:38 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 15:59:38 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:04:39 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:09:39 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:14:40 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:19:41 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:24:41 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:29:42 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:34:42 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:39:43 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:44:43 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:49:44 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:54:44 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 16:59:45 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 17:04:45 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 17:09:46 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 17:14:47 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-12 17:19:47 waiting for exports/rearr_pw_h100_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-07 14:49:33 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log
```

## A40-fetch-rearr_pw_h100_s20-e30 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:34",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[fetch] 2026-12-12 15:19:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:24:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:29:32 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:34:32 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:39:33 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:44:33 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:49:34 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:54:35 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 15:59:35 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:04:36 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:09:36 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:14:37 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:19:37 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:24:38 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:29:39 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:34:39 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:39:40 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:44:40 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:49:41 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:54:41 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 16:59:42 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 17:04:42 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 17:09:43 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 17:14:44 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-12 17:19:44 waiting for exports/rearr_pw_h100_s20_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-07 14:49:34 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log
```

## A40-covnone30-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-covnone30-s6.log):
```
swapT_arprop_e30/on     swap_T           100     0.49  [0.39,0.59]         -    0.49      448        -        -        -    0.6
swapT_none_e30/on       swap_T           100     0.05  [0.02,0.11]         -    0.05      585        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_ar_e30/on        vs battery_arprop_e30/on    100    88       3       3        6  1.000
  battery_ar_e30/on        vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_ar_e30/on        vs battery_none_e30/on      100    50      41       4        5  0.000
  battery_arprop_e30/on    vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_arprop_e30/on    vs battery_none_e30/on      100    51      40       3        6  0.000
  battery_clock_e30/on     vs battery_none_e30/on      100    52      44       2        2  0.000
  cover_ar_e30/on          vs cover_arprop_e30/on      100    71       1      28        0  0.000
  cover_ar_e30/on          vs cover_none_e30/on         97     3      68       1       25  0.000
  cover_arprop_e30/on      vs cover_none_e30/on         97     4      92       0        1  0.000
  obs_ar_e30/on            vs obs_arprop_e30/on        100     8       5       8       79  0.581
  ranking_ar_e30/on        vs ranking_arprop_e30/on    100    46      31      19        4  0.119
  ranking_ar_e30/on        vs ranking_none_e30/on      100     4      73       2       21  0.000
  ranking_arprop_e30/on    vs ranking_none_e30/on      100     6      59       0       35  0.000
  rearrange_ar_e30/on      vs rearrange_arprop_e30/on  100    26       3      36       35  0.000
  rearrange_ar_e30/on      vs rearrange_none_e30/on    100     1      28       3       68  0.000
  rearrange_arprop_e30/on  vs rearrange_none_e30/on    100     2      60       2       36  0.000
  swapT_ar_e30/on          vs swapT_arprop_e30/on      100    40      11       9       40  0.824
  swapT_ar_e30/on          vs swapT_none_e30/on        100     1      50       4       45  0.000
  swapT_arprop_e30/on      vs swapT_none_e30/on        100     2      47       3       48  0.000

[summary] 1797 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/e6/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-covnone30-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 07:42:10 A40-covnone30-s6: DONE  cover_blocks/on n=97  prog=0.00
```

## A40-covnone30-s7 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-covnone30-s7.log):
```
swapT_arprop_e30/on     swap_T           100     0.49  [0.39,0.59]         -    0.49      448        -        -        -    0.6
swapT_none_e30/on       swap_T           100     0.05  [0.02,0.11]         -    0.05      585        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_ar_e30/on        vs battery_arprop_e30/on    100    88       3       3        6  1.000
  battery_ar_e30/on        vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_ar_e30/on        vs battery_none_e30/on      100    50      41       4        5  0.000
  battery_arprop_e30/on    vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_arprop_e30/on    vs battery_none_e30/on      100    51      40       3        6  0.000
  battery_clock_e30/on     vs battery_none_e30/on      100    52      44       2        2  0.000
  cover_ar_e30/on          vs cover_arprop_e30/on      100    71       1      28        0  0.000
  cover_ar_e30/on          vs cover_none_e30/on        100     3      69       1       27  0.000
  cover_arprop_e30/on      vs cover_none_e30/on        100     4      95       0        1  0.000
  obs_ar_e30/on            vs obs_arprop_e30/on        100     8       5       8       79  0.581
  ranking_ar_e30/on        vs ranking_arprop_e30/on    100    46      31      19        4  0.119
  ranking_ar_e30/on        vs ranking_none_e30/on      100     4      73       2       21  0.000
  ranking_arprop_e30/on    vs ranking_none_e30/on      100     6      59       0       35  0.000
  rearrange_ar_e30/on      vs rearrange_arprop_e30/on  100    26       3      36       35  0.000
  rearrange_ar_e30/on      vs rearrange_none_e30/on    100     1      28       3       68  0.000
  rearrange_arprop_e30/on  vs rearrange_none_e30/on    100     2      60       2       36  0.000
  swapT_ar_e30/on          vs swapT_arprop_e30/on      100    40      11       9       40  0.824
  swapT_ar_e30/on          vs swapT_none_e30/on        100     1      50       4       45  0.000
  swapT_arprop_e30/on      vs swapT_none_e30/on        100     2      47       3       48  0.000

[summary] 1800 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/e6/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-covnone30-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 07:45:08 A40-covnone30-s7: DONE  cover_blocks/on n=100  prog=0.00
```

## A40-covnone30-s8 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-covnone30-s8.log):
```
swapT_arprop_e30/on     swap_T           100     0.49  [0.39,0.59]         -    0.49      448        -        -        -    0.6
swapT_none_e30/on       swap_T           100     0.05  [0.02,0.11]         -    0.05      585        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_ar_e30/on        vs battery_arprop_e30/on    100    88       3       3        6  1.000
  battery_ar_e30/on        vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_ar_e30/on        vs battery_none_e30/on      100    50      41       4        5  0.000
  battery_arprop_e30/on    vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_arprop_e30/on    vs battery_none_e30/on      100    51      40       3        6  0.000
  battery_clock_e30/on     vs battery_none_e30/on      100    52      44       2        2  0.000
  cover_ar_e30/on          vs cover_arprop_e30/on      100    71       1      28        0  0.000
  cover_ar_e30/on          vs cover_none_e30/on         98     3      68       1       26  0.000
  cover_arprop_e30/on      vs cover_none_e30/on         98     4      93       0        1  0.000
  obs_ar_e30/on            vs obs_arprop_e30/on        100     8       5       8       79  0.581
  ranking_ar_e30/on        vs ranking_arprop_e30/on    100    46      31      19        4  0.119
  ranking_ar_e30/on        vs ranking_none_e30/on      100     4      73       2       21  0.000
  ranking_arprop_e30/on    vs ranking_none_e30/on      100     6      59       0       35  0.000
  rearrange_ar_e30/on      vs rearrange_arprop_e30/on  100    26       3      36       35  0.000
  rearrange_ar_e30/on      vs rearrange_none_e30/on    100     1      28       3       68  0.000
  rearrange_arprop_e30/on  vs rearrange_none_e30/on    100     2      60       2       36  0.000
  swapT_ar_e30/on          vs swapT_arprop_e30/on      100    40      11       9       40  0.824
  swapT_ar_e30/on          vs swapT_none_e30/on        100     1      50       4       45  0.000
  swapT_arprop_e30/on      vs swapT_none_e30/on        100     2      47       3       48  0.000

[summary] 1798 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/e6/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-covnone30-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 07:43:49 A40-covnone30-s8: DONE  cover_blocks/on n=98  prog=0.00
```

## A40-covnone30-s9 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-covnone30-s9.log):
```
swapT_arprop_e30/on     swap_T           100     0.49  [0.39,0.59]         -    0.49      448        -        -        -    0.6
swapT_none_e30/on       swap_T           100     0.05  [0.02,0.11]         -    0.05      585        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_ar_e30/on        vs battery_arprop_e30/on    100    88       3       3        6  1.000
  battery_ar_e30/on        vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_ar_e30/on        vs battery_none_e30/on      100    50      41       4        5  0.000
  battery_arprop_e30/on    vs battery_clock_e30/on     100    91       0       5        4  0.062
  battery_arprop_e30/on    vs battery_none_e30/on      100    51      40       3        6  0.000
  battery_clock_e30/on     vs battery_none_e30/on      100    52      44       2        2  0.000
  cover_ar_e30/on          vs cover_arprop_e30/on      100    71       1      28        0  0.000
  cover_ar_e30/on          vs cover_none_e30/on         99     3      69       1       26  0.000
  cover_arprop_e30/on      vs cover_none_e30/on         99     4      94       0        1  0.000
  obs_ar_e30/on            vs obs_arprop_e30/on        100     8       5       8       79  0.581
  ranking_ar_e30/on        vs ranking_arprop_e30/on    100    46      31      19        4  0.119
  ranking_ar_e30/on        vs ranking_none_e30/on      100     4      73       2       21  0.000
  ranking_arprop_e30/on    vs ranking_none_e30/on      100     6      59       0       35  0.000
  rearrange_ar_e30/on      vs rearrange_arprop_e30/on  100    26       3      36       35  0.000
  rearrange_ar_e30/on      vs rearrange_none_e30/on    100     1      28       3       68  0.000
  rearrange_arprop_e30/on  vs rearrange_none_e30/on    100     2      60       2       36  0.000
  swapT_ar_e30/on          vs swapT_arprop_e30/on      100    40      11       9       40  0.824
  swapT_ar_e30/on          vs swapT_none_e30/on        100     1      50       4       45  0.000
  swapT_arprop_e30/on      vs swapT_none_e30/on        100     2      47       3       48  0.000

[summary] 1799 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/e6/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-covnone30-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'cover_blocks'
[queue5] 2026-12-12 07:44:29 A40-covnone30-s9: DONE  cover_blocks/on n=99  prog=0.00
```

## A40-COVNONE-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-COVNONE-report.log):
```

[queue5] 2026-12-12 07:45:20 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v20_verdict.py covnone
{"run": "main-table cell cover without history (described)", "finished": {"cover_none_e30": 100}, "success_1_100": 4, "against_cover_ar_e30": {"scenes": 100, "new": 4, "ref": 72, "D": -0.68, "ci95": [-0.77, -0.58], "only_new": 1, "only_ref": 69}, "against_cover_arprop_e30": {"scenes": 100, "new": 4, "ref": 99, "D": -0.95, "ci95": [-0.99, -0.9], "only_new": 0, "only_ref": 95}, "verdict": "DESCRIBED"}
V20 COVNONE: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-COVNONE-report.log):
```

[pool] 2026-12-12 07:45:08 exec A40-COVNONE-report GPU None 
[pool] 2026-12-12 07:45:20 A40-COVNONE-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-COVNONE-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-COVNONE-report.md
[queue5] 2026-12-12 07:45:29 A40-COVNONE-report: PASS  rc=0
```

## A40-fetch-obs_s800_s18-e10 (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:49",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-11-30 14:09:42",
  "why": "exec process died without a verdict (killed / crash / container restart)"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:42",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log):
```
[fetch] 2026-12-12 04:58:23 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:03:23 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:08:24 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:13:24 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:18:25 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:23:25 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:28:26 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:33:27 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:38:27 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:43:28 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:48:28 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:53:29 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 05:58:29 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:03:30 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:08:30 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:13:31 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:18:32 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:23:32 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:28:33 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:33:33 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:38:34 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:43:34 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-12 06:48:35 waiting for exports/obs_s800_s18_e10 on the relay

[queue5] 2026-12-12 14:49:34 interrupted at the deadline / timeout
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-obs_s800_s18-e10.log):
```

[pool] 2026-12-06 12:41:49 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-06 12:42:00 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log

[pool] 2026-12-07 14:49:21 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-07 14:49:34 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-obs_s800_s18-e10.md
[queue5] 2026-12-12 14:49:45 A40-fetch-obs_s800_s18-e10: INCONCLUSIVE  rc=-2
```

## A40-FS-report-obs_s800_s18-e10 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-FS-report-obs_s800_s18-e10.log):
```

[queue5] 2026-12-12 14:50:06 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v21_verdict.py fs
{"run": "find-same push (described)", "reference_obs_s800_e10": "49/100", "runs": {"obs_s200_e30": {"finished": 100, "success": 15, "against_obs_s800_e10": {"scenes": 100, "new": 15, "ref": 49, "D": -0.34, "ci95": [-0.45, -0.24], "only_new": 3, "only_ref": 37}, "against_obs_ar_e30": {"scenes": 100, "new": 15, "ref": 13, "D": 0.02, "ci95": [-0.07, 0.11], "only_new": 12, "only_ref": 10}}, "obs_s800_e5": {"finished": 100, "success": 46, "against_obs_s800_e10": {"scenes": 100, "new": 46, "ref": 49, "D": -0.03, "ci95": [-0.14, 0.08], "only_new": 15, "only_ref": 18}, "against_obs_ar_e30": {"scenes": 100, "new": 46, "ref": 13, "D": 0.33, "ci95": [0.21, 0.45], "only_new": 41, "only_ref": 8}}, "obs_s800_e10": {"finished": 100, "success": 49, "against_obs_s800_e10": null, "against_obs_ar_e30": {"scenes": 100, "new": 49, "ref": 13, "D": 0.36, "ci95": [0.24, 0.47], "only_new": 41, "only_ref": 5}}, "obs_s800_20_e10": {"finished": 100, "success": 41, "against_obs_s800_e10": {"scenes": 100, "new": 41, "ref": 49, "D": -0.08, "ci95": [-0.18, 0.02], "only_new": 9, "only_ref": 17}, "against_obs_ar_e30": {"scenes": 100, "new": 41, "ref": 13, "D": 0.28, "ci95": [0.17, 0.39], "only_new": 33, "only_ref": 5}}, "obs_s800_20_e20": {"finished": 100, "success": 48, "against_obs_s800_e10": {"scenes": 100, "new": 48, "ref": 49, "D": -0.01, "ci95": [-0.11, 0.09], "only_new": 13, "only_ref": 14}, "against_obs_ar_e30": {"scenes": 100, "new": 48, "ref": 13, "D": 0.35, "ci95": [0.24, 0.46], "only_new": 39, "only_ref": 4}}, "obs_s1600_e5": {"finished": 100, "success": 76, "against_obs_s800_e10": {"scenes": 100, "new": 76, "ref": 49, "D": 0.27, "ci95": [0.15, 0.39], "only_new": 35, "only_ref": 8}, "against_obs_ar_e30": {"scenes": 100, "new": 76, "ref": 13, "D": 0.63, "ci95": [0.52, 0.73], "only_new": 66, "only_ref": 3}}, "obs_s1600_e10": {"finished": 100, "success": 89, "against_obs_s800_e10": {"scenes": 100, "new": 89, "ref": 49, "D": 0.4, "ci95": [0.3, 0.5], "only_new": 41, "only_ref": 1}, "against_obs_ar_e30": {"scenes": 100, "new": 89, "ref": 13, "D": 0.76, "ci95": [0.67, 0.84], "only_new": 76, "only_ref": 0}}, "obs_cf200_e10": {"finished": 100, "success": 30, "against_obs_s800_e10": {"scenes": 100, "new": 30, "ref": 49, "D": -0.19, "ci95": [-0.32, -0.06], "only_new": 14, "only_ref": 33}, "against_obs_ar_e30": {"scenes": 100, "new": 30, "ref": 13, "D": 0.17, "ci95": [0.06, 0.29], "only_new": 27, "only_ref": 10}}, "obs_cf200_e20": {"finished": 100, "success": 45, "against_obs_s800_e10": {"scenes": 100, "new": 45, "ref": 49, "D": -0.04, "ci95": [-0.15, 0.07], "only_new": 15, "only_ref": 19}, "against_obs_ar_e30": {"scenes": 100, "new": 45, "ref": 13, "D": 0.32, "ci95": [0.21, 0.43], "only_new": 36, "only_ref": 4}}, "obs_cf200_e30": {"finished": 100, "success": 46, "against_obs_s800_e10": {"scenes": 100, "new": 46, "ref": 49, "D": -0.03, "ci95": [-0.15, 0.08], "only_new": 16, "only_ref": 19}, "against_obs_ar_e30": {"scenes": 100, "new": 46, "ref": 13, "D": 0.33, "ci95": [0.23, 0.44], "only_new": 37, "only_ref": 4}}}, "verdict": "DESCRIBED"}
V21 FS: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-FS-report-obs_s800_s18-e10.log):
```

[pool] 2026-12-12 14:49:56 exec A40-FS-report-obs_s800_s18-e10 GPU None 
[pool] 2026-12-12 14:50:06 A40-FS-report-obs_s800_s18-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-FS-report-obs_s800_s18-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-FS-report-obs_s800_s18-e10.md
[queue5] 2026-12-12 14:50:30 A40-FS-report-obs_s800_s18-e10: PASS  rc=0
```

## A40-HF-autoprune-loop3 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-04 17:28:42",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log):
```
[autoprune-loop] 2026-12-12 18:58:58 next check in 60 min
[autoprune-loop] 2026-12-12 19:58:58 usage refresh + check
[autoprune-loop] 2026-12-12 19:59:02 usage refreshed; prune check
HF PRUNE AUTO: 74.7% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 19:59:02 next check in 60 min
[autoprune-loop] 2026-12-12 20:59:02 usage refresh + check
[autoprune-loop] 2026-12-12 20:59:06 usage refreshed; prune check
HF PRUNE AUTO: 75.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 20:59:06 next check in 60 min
[autoprune-loop] 2026-12-12 21:59:06 usage refresh + check
[autoprune-loop] 2026-12-12 21:59:10 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 21:59:10 next check in 60 min
[autoprune-loop] 2026-12-12 22:59:10 usage refresh + check
[autoprune-loop] 2026-12-12 22:59:14 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 22:59:14 next check in 60 min
[autoprune-loop] 2026-12-12 23:59:14 usage refresh + check
[autoprune-loop] 2026-12-12 23:59:18 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 23:59:18 next check in 60 min
[autoprune-loop] 2026-12-13 00:59:18 usage refresh + check
[autoprune-loop] 2026-12-13 00:59:23 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-13 00:59:23 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop3.log):
```
[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-06 12:41:49 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-06 12:42:00 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-07 14:49:21 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-07 14:49:33 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log
```

## A40-HF-autoprune-loop4 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-04 17:28:42",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-07 14:48:02",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log):
```
[autoprune-loop] 2026-12-12 19:07:04 next check in 60 min
[autoprune-loop] 2026-12-12 20:07:04 usage refresh + check
[autoprune-loop] 2026-12-12 20:07:08 usage refreshed; prune check
HF PRUNE AUTO: 75.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 20:07:08 next check in 60 min
[autoprune-loop] 2026-12-12 21:07:08 usage refresh + check
[autoprune-loop] 2026-12-12 21:07:11 usage refreshed; prune check
HF PRUNE AUTO: 75.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 21:07:11 next check in 60 min
[autoprune-loop] 2026-12-12 22:07:11 usage refresh + check
[autoprune-loop] 2026-12-12 22:07:16 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 22:07:16 next check in 60 min
[autoprune-loop] 2026-12-12 23:07:16 usage refresh + check
[autoprune-loop] 2026-12-12 23:07:20 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-12 23:07:20 next check in 60 min
[autoprune-loop] 2026-12-13 00:07:20 usage refresh + check
[autoprune-loop] 2026-12-13 00:07:25 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-13 00:07:25 next check in 60 min
[autoprune-loop] 2026-12-13 01:07:25 usage refresh + check
[autoprune-loop] 2026-12-13 01:07:29 usage refreshed; prune check
HF PRUNE AUTO: 73.4% <= 85 %, nothing to do
[autoprune-loop] 2026-12-13 01:07:29 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop4.log):
```
[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-06 12:41:49 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-06 12:41:59 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-07 14:49:21 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-07 14:49:33 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log
```

## A40-d8-j9e30_s50-s2 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s2.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1847 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 06:48:58 A40-d8-j9e30_s50-s2: DONE  swap_T/on n=57  prog=0.00
```

## A40-d8-j9e30_s50-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s3.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1850 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 06:51:32 A40-d8-j9e30_s50-s3: DONE  swap_T/on n=60  prog=0.00
```

## A40-d8-j9e30_s50-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s4.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1848 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 06:50:49 A40-d8-j9e30_s50-s4: DONE  swap_T/on n=58  prog=0.00
```

## A40-d8-j9e30_s50-s5 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s5.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1849 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 06:51:00 A40-d8-j9e30_s50-s5: DONE  swap_T/on n=59  prog=0.00
```

## A40-d8-j9e30_s50-s6 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s6.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1888 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 07:35:03 A40-d8-j9e30_s50-s6: DONE  swap_T/on n=98  prog=0.00
```

## A40-d8-j9e30_s50-s7 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s7.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1886 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 07:32:57 A40-d8-j9e30_s50-s7: DONE  swap_T/on n=96  prog=0.00
```

## A40-d8-j9e30_s50-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s8.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1890 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 07:37:25 A40-d8-j9e30_s50-s8: DONE  swap_T/on n=100  prog=0.00
```

## A40-d8-j9e30_s50-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-s9.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1889 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 07:37:12 A40-d8-j9e30_s50-s9: DONE  swap_T/on n=99  prog=0.00
```

## A40-d8-j9e30_s50-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-report.log):
```
swapT_x32    1-50: 29 vs 27 of 50 (gain 2; line reached False)
swapT_s50    1-50: 23 vs 27 of 50 (gain -4; line reached False)
press_x16    1-50: 8 vs 13 of 50 (gain -5; line reached False)
press_x32    1-50: 13 vs 13 of 50 (gain 0; line reached False)
press_s50    1-50: 12 vs 13 of 50 (gain -1; line reached False)
rearr18_x16  1-50: 43 vs 31 of 50 (gain 12; line reached True); 1-100 89 vs 61
rearr17_x16  1-50: 45 vs 49 of 50 (gain -4; line reached False); 1-100 88 vs 93
rank_x16     1-50: 35 vs 46 of 50 (gain -11; line reached False)
joint3_x16   1-50: 46 vs 46 of 50 (gain 0; line reached False)
obs800_x16   1-50: 25 vs 27 of 50 (gain -2; line reached False)
cf200_x16    1-50: 35 vs 24 of 50 (gain 11; line reached True); 1-100 71 vs 46
cf800_x16    1-50: 45 vs 35 of 50 (gain 10; line reached True); 1-100 88 vs 69
rj3_x16      1-50: 48 vs 47 of 50 (gain 1; line reached False); 1-100 96 vs 96
long18_x16   1-50: 43 vs 43 of 50 (gain 0; line reached False); 1-100 86 vs 85
long17_x16   no paired episodes yet
s1600_x16    1-50: 43 vs 45 of 50 (gain -2; line reached False)
rp18_x16     1-50: 43 vs 44 of 50 (gain -1; line reached False); 1-100 86 vs 86
rp17_x16     1-50: 38 vs 30 of 50 (gain 8; line reached True); 1-100 79 vs 63
rj3s18_x16   1-50: 45 vs 34 of 50 (gain 11; line reached True); 1-100 90 vs 73
g400_x16     1-50: 25 vs 23 of 50 (gain 2; line reached False)
g400_prov2   1-50: 29 vs 23 of 50 (gain 6; line reached False)
j9e20_s50    1-50: 45 vs 44 of 50 (gain 1; line reached False); 1-100 92 vs 91
j9e30_s50    1-50: 50 vs 50 of 50 (gain 0; line reached False); 1-100 97 vs 96
j4s18_s50    1-50: 41 vs 38 of 45 (gain 3; line reached False); 1-100 74 vs 73
DIAG8 REPORT written /workspace/FastWAM-memory2/outputs/fullft/DIAG_V22_DIAG8.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j9e30_s50-report.log):
```

[pool] 2026-12-12 07:37:54 exec A40-d8-j9e30_s50-report GPU None 
[pool] 2026-12-12 07:38:03 A40-d8-j9e30_s50-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j9e30_s50-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d8-j9e30_s50-report.md
[queue5] 2026-12-12 07:38:31 A40-d8-j9e30_s50-report: PASS  rc=0
```

## A40-d8-j4s18_s50-s9 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j4s18_s50-s9.log):
```
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_e30_x16/on  100    87       9       2        2  0.065
  rearr_joint3_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    84      12       2        2  0.013
  rearr_joint3_s18_e30_x16/on vs rearr_pw_e30_x16/on      100    84       6       4        6  0.754
  rearr_joint3_s18_e30_x16/on vs rearr_pw_long_s18_e60_x16/on 100    80      10       6        4  0.454
  rearr_joint3_s18_e30_x16/on vs rearr_pw_rp_e30_x16/on   100    75      15       4        6  0.019
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_e30_x16/on  100    83       7       6        4  1.000
  rearr_joint3_s18_e30_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    83       7       3        7  0.344
  rearr_pw_e30_x16/on      vs rearr_pw_long_s18_e60_x16/on 100    79       9       7        5  0.804
  rearr_pw_e30_x16/on      vs rearr_pw_rp_e30_x16/on   100    75      13       4        8  0.049
  rearr_pw_e30_x16/on      vs rearr_pw_s18_e30_x16/on  100    79       9      10        2  1.000
  rearr_pw_e30_x16/on      vs rearr_pw_s18_rp_e30_x16/on 100    81       7       5        7  0.774
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_rp_e30_x16/on   100    71      15       8        6  0.210
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_e30_x16/on  100    78       8      11        3  0.648
  rearr_pw_long_s18_e60_x16/on vs rearr_pw_s18_rp_e30_x16/on 100    80       6       6        8  1.000
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_e30_x16/on  100    72       7      17        4  0.064
  rearr_pw_rp_e30_x16/on   vs rearr_pw_s18_rp_e30_x16/on 100    72       7      14        7  0.189
  rearr_pw_s18_e30_x16/on  vs rearr_pw_s18_rp_e30_x16/on 100    81       8       5        6  0.581
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x16/on       50    19       4       7       20  0.549
  swapT_ar_e30_s50/on      vs swapT_ar_e30_x32/on       50    18       5      11       16  0.210
  swapT_ar_e30_s50/on      vs swapT_joint3_e30_x16/on   50    20       3      26        1  0.000
  swapT_ar_e30_x16/on      vs swapT_ar_e30_x32/on       50    22       4       7       17  0.549
  swapT_ar_e30_x16/on      vs swapT_joint3_e30_x16/on   50    24       2      22        2  0.000
  swapT_ar_e30_x32/on      vs swapT_joint3_e30_x16/on   50    26       3      20        1  0.000

[summary] 1900 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d8/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j4s18_s50-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:24:09 A40-d8-j4s18_s50-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-d8-j4s18_s50-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j4s18_s50-report.log):
```
swapT_x32    1-50: 29 vs 27 of 50 (gain 2; line reached False)
swapT_s50    1-50: 23 vs 27 of 50 (gain -4; line reached False)
press_x16    1-50: 8 vs 13 of 50 (gain -5; line reached False)
press_x32    1-50: 13 vs 13 of 50 (gain 0; line reached False)
press_s50    1-50: 12 vs 13 of 50 (gain -1; line reached False)
rearr18_x16  1-50: 43 vs 31 of 50 (gain 12; line reached True); 1-100 89 vs 61
rearr17_x16  1-50: 45 vs 49 of 50 (gain -4; line reached False); 1-100 88 vs 93
rank_x16     1-50: 35 vs 46 of 50 (gain -11; line reached False)
joint3_x16   1-50: 46 vs 46 of 50 (gain 0; line reached False)
obs800_x16   1-50: 25 vs 27 of 50 (gain -2; line reached False)
cf200_x16    1-50: 35 vs 24 of 50 (gain 11; line reached True); 1-100 71 vs 46
cf800_x16    1-50: 45 vs 35 of 50 (gain 10; line reached True); 1-100 88 vs 69
rj3_x16      1-50: 48 vs 47 of 50 (gain 1; line reached False); 1-100 96 vs 96
long18_x16   1-50: 43 vs 43 of 50 (gain 0; line reached False); 1-100 86 vs 85
long17_x16   no paired episodes yet
s1600_x16    1-50: 43 vs 45 of 50 (gain -2; line reached False)
rp18_x16     1-50: 43 vs 44 of 50 (gain -1; line reached False); 1-100 86 vs 86
rp17_x16     1-50: 38 vs 30 of 50 (gain 8; line reached True); 1-100 79 vs 63
rj3s18_x16   1-50: 45 vs 34 of 50 (gain 11; line reached True); 1-100 90 vs 73
g400_x16     1-50: 25 vs 23 of 50 (gain 2; line reached False)
g400_prov2   1-50: 29 vs 23 of 50 (gain 6; line reached False)
j9e20_s50    1-50: 45 vs 44 of 50 (gain 1; line reached False); 1-100 92 vs 91
j9e30_s50    1-50: 50 vs 50 of 50 (gain 0; line reached False); 1-100 97 vs 96
j4s18_s50    1-50: 45 vs 43 of 50 (gain 2; line reached False); 1-100 82 vs 82
DIAG8 REPORT written /workspace/FastWAM-memory2/outputs/fullft/DIAG_V22_DIAG8.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d8-j4s18_s50-report.log):
```

[pool] 2026-12-12 08:24:22 exec A40-d8-j4s18_s50-report GPU None 
[pool] 2026-12-12 08:24:31 A40-d8-j4s18_s50-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d8-j4s18_s50-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d8-j4s18_s50-report.md
[queue5] 2026-12-12 08:24:50 A40-d8-j4s18_s50-report: PASS  rc=0
```

## A40-d24b-joint9_e30-swapT-s0 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s0.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            51     0.98  [0.90,1.00]         -    0.98      299        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          51    42       0       8        1  0.008
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      51    50       0       1        0  1.000
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1551 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:08:43 A40-d24b-joint9_e30-swapT-s0: DONE  swap_T/on n=51  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s1.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            61     0.98  [0.91,1.00]         -    0.98      298        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          61    51       0       9        1  0.004
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      61    60       0       1        0  1.000
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1561 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:13:10 A40-d24b-joint9_e30-swapT-s1: DONE  swap_T/on n=61  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s2.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            58     0.98  [0.91,1.00]         -    0.98      298        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          58    49       0       8        1  0.008
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      58    57       0       1        0  1.000
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1558 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:12:11 A40-d24b-joint9_e30-swapT-s2: DONE  swap_T/on n=58  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s3.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            67     0.99  [0.92,1.00]         -    0.99      298        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          67    57       0       9        1  0.004
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      67    66       0       1        0  1.000
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1567 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:17:14 A40-d24b-joint9_e30-swapT-s3: DONE  swap_T/on n=67  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s4.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            73     0.97  [0.91,0.99]         -    0.97      302        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          73    62       0       9        2  0.004
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      73    71       0       2        0  0.500
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1573 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:20:34 A40-d24b-joint9_e30-swapT-s4: DONE  swap_T/on n=73  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s5.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            71     0.97  [0.90,0.99]         -    0.97      302        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          71    60       0       9        2  0.004
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      71    69       0       2        0  0.500
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1571 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:18:39 A40-d24b-joint9_e30-swapT-s5: DONE  swap_T/on n=71  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s6 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s6.log):
```
joint4_e30_s0/on        rearrange_blocks 100     0.99  [0.95,1.00]      1.00    0.99      393        -        -        -    0.6
joint4_e30_s0/on        swap_T           100     0.85  [0.77,0.91]         -    0.85      339        -        -        -    0.6
joint4_e30_s0/on        swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      595        -        -        -    0.6
joint9_e30_s0/on        swap_T            75     0.96  [0.89,0.99]         -    0.96      306        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          75    63       0       9        3  0.004
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      75    72       0       3        0  0.250
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1575 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:21:53 A40-d24b-joint9_e30-swapT-s6: DONE  swap_T/on n=75  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s7 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s7.log):
```
joint9_e30_s0/on        blocks_ranking_try  11     1.00  [0.74,1.00]      1.00    0.00     1086        -        -        -    0.6
joint9_e30_s0/on        swap_T            99     0.94  [0.87,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          99    83       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     11    11       0       0        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     11    10       1       0        0  1.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      99    93       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1610 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:45:02 A40-d24b-joint9_e30-swapT-s7: DONE  swap_T/on n=99  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s8.log):
```
joint9_e30_s0/on        blocks_ranking_try  11     1.00  [0.74,1.00]      1.00    0.00     1086        -        -        -    0.6
joint9_e30_s0/on        swap_T            98     0.94  [0.87,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on          98    82       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     11    11       0       0        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     11    10       1       0        0  1.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on      98    92       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1609 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:44:40 A40-d24b-joint9_e30-swapT-s8: DONE  swap_T/on n=98  prog=0.00
```

## A40-d24b-joint9_e30-swapT-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swapT-s9.log):
```
joint9_e30_s0/on        blocks_ranking_try  11     1.00  [0.74,1.00]      1.00    0.00     1086        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     11    11       0       0        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     11    10       1       0        0  1.000
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1611 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swapT-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-12 08:46:07 A40-d24b-joint9_e30-swapT-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-d24b-joint9_e30-rank-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s0.log):
```
joint9_e30_s0/on        blocks_ranking_try  52     1.00  [0.93,1.00]      1.00    0.00     1281        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     52    51       1       0        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     52    49       3       0        0  0.250
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1652 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 09:34:42 A40-d24b-joint9_e30-rank-s0: DONE  blocks_ranking_try/on n=52  prog=0.00
```

## A40-d24b-joint9_e30-rank-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s1.log):
```
joint9_e30_s0/on        blocks_ranking_try  81     0.99  [0.93,1.00]      1.00    0.00     1369        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     81    78       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     81    75       5       0        1  0.062
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1681 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:11:07 A40-d24b-joint9_e30-rank-s1: DONE  blocks_ranking_try/on n=81  prog=0.00
```

## A40-d24b-joint9_e30-rank-s2 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s2.log):
```
joint9_e30_s0/on        blocks_ranking_try  64     0.98  [0.92,1.00]      1.00    0.00     1319        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     64    61       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     64    59       4       0        1  0.125
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1664 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 09:48:35 A40-d24b-joint9_e30-rank-s2: DONE  blocks_ranking_try/on n=64  prog=0.00
```

## A40-d24b-joint9_e30-rank-s3 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s3.log):
```
joint9_e30_s0/on        blocks_ranking_try  73     0.99  [0.93,1.00]      1.00    0.00     1350        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     73    70       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     73    68       4       0        1  0.125
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1673 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:00:23 A40-d24b-joint9_e30-rank-s3: DONE  blocks_ranking_try/on n=73  prog=0.00
```

## A40-d24b-joint9_e30-rank-s4 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s4.log):
```
joint9_e30_s0/on        blocks_ranking_try  85     0.99  [0.94,1.00]      1.00    0.00     1389        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     85    82       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     85    79       5       0        1  0.062
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1685 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:17:51 A40-d24b-joint9_e30-rank-s4: DONE  blocks_ranking_try/on n=85  prog=0.00
```

## A40-d24b-joint9_e30-rank-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s5.log):
```
joint9_e30_s0/on        blocks_ranking_try  86     0.99  [0.94,1.00]      1.00    0.00     1395        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     86    83       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     86    80       5       0        1  0.062
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1686 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:19:25 A40-d24b-joint9_e30-rank-s5: DONE  blocks_ranking_try/on n=86  prog=0.00
```

## A40-d24b-joint9_e30-rank-s6 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s6.log):
```
joint9_e30_s0/on        blocks_ranking_try  84     0.99  [0.94,1.00]      1.00    0.00     1383        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     84    81       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     84    78       5       0        1  0.062
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1684 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:16:12 A40-d24b-joint9_e30-rank-s6: DONE  blocks_ranking_try/on n=84  prog=0.00
```

## A40-d24b-joint9_e30-rank-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s7.log):
```
joint9_e30_s0/on        blocks_ranking_try  82     0.99  [0.93,1.00]      1.00    0.00     1375        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     82    79       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     82    76       5       0        1  0.062
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1682 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 10:11:31 A40-d24b-joint9_e30-rank-s7: DONE  blocks_ranking_try/on n=82  prog=0.00
```

## A40-d24b-joint9_e30-rank-s8 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s8.log):
```
joint9_e30_s0/on        blocks_ranking_try 100     0.99  [0.95,1.00]      1.00    0.00     1433        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1700 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 11:23:52 A40-d24b-joint9_e30-rank-s8: DONE  blocks_ranking_try/on n=100  prog=0.00
```

## A40-d24b-joint9_e30-rank-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rank-s9.log):
```
joint9_e30_s0/on        blocks_ranking_try  98     0.99  [0.94,1.00]      1.00    0.00     1433        -        -        -    0.6
joint9_e30_s0/on        swap_T           100     0.94  [0.88,0.97]         -    0.94      312        -        -        -    0.6
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on     98    95       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on     98    90       7       0        1  0.016
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1698 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rank-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-12 11:12:03 A40-d24b-joint9_e30-rank-s9: DONE  blocks_ranking_try/on n=98  prog=0.00
```

## A40-d24b-report-j9 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-report-j9.log):
```

[queue5] 2026-12-12 11:24:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/diag_v24.py d24
{"run": "plan v24 diagnostic 24 (described): the evaluation-seed-0 column", "models": {"swap_T:joint4_e30": {"seed42": {"label": "v23:joint4_e30", "finished": 100, "success": 89}, "seed0": {"label": "d24:joint4_e30_s0", "finished": 100, "success": 85}, "executed_steps": 8, "difference": -4}, "rearrange_blocks:joint4_e30": {"seed42": {"label": "v23:joint4_e30", "finished": 100, "success": 100}, "seed0": {"label": "d24:joint4_e30_s0", "finished": 100, "success": 99}, "executed_steps": 8, "difference": -1}, "put_back_block:joint4_e30": {"seed42": {"label": "v23:joint4_e30", "finished": 100, "success": 100}, "seed0": {"label": "d24:joint4_e30_s0", "finished": 100, "success": 100}, "executed_steps": 8, "difference": 0}, "swap_blocks:joint4_e30": {"seed42": {"label": "v23:joint4_e30", "finished": 100, "success": 99}, "seed0": {"label": "d24:joint4_e30_s0", "finished": 100, "success": 99}, "executed_steps": 8, "difference": 0}, "blocks_ranking_try:ranking_v3a_e30": {"seed42": {"label": "v20:ranking_v3a_e30", "finished": 100, "success": 91}, "seed0": {"label": "d24:ranking_v3a_e30_s0", "finished": 100, "success": 91}, "executed_steps": 8, "difference": 0}, "cover_blocks:cover_arprop_e30": {"seed42": {"label": "e6:cover_arprop_e30", "finished": 100, "success": 99}, "seed0": {"label": "d24:cover_arprop_e30_s0", "finished": 100, "success": 99}, "executed_steps": 8, "difference": 0}, "battery_try:battery_arprop_e30": {"seed42": {"label": "e6:battery_arprop_e30", "finished": 100, "success": 91}, "seed0": {"label": "d24:battery_arprop_e30_s0", "finished": 100, "success": 96}, "executed_steps": 8, "difference": 5}, "battery_try:battery_clock_e30": {"seed42": {"label": "e6:battery_clock_e30", "finished": 100, "success": 96}, "seed0": {"label": "d24:battery_clock_e30_s0", "finished": 100, "success": 96}, "executed_steps": 8, "difference": 0}, "press_button:press_g400_e10": {"seed42": {"label": "v23:press_g400_e10", "finished": 100, "success": 50}, "seed0": {"label": "d24:press_g400_e10_s0", "finished": 100, "success": 54}, "executed_steps": 8, "difference": 4}, "press_button:press_fast_e30": {"seed42": {"label": "e17:press_fast_e30", "finished": 100, "success": 26}, "seed0": {"label": "d24:press_fast_e30_s0", "finished": 100, "success": 21}, "executed_steps": 8, "difference": -5}, "observe_and_pickup:obs_arprop_e30": {"seed42": {"label": "e6:obs_arprop_e30", "finished": 100, "success": 16}, "seed0": {"label": "d24:obs_arprop_e30_s0", "finished": 100, "success": 17}, "executed_steps": 8, "difference": 1}, "observe_and_pickup:obs_cf800_e10_x16": {"seed42": {"label": "d8:obs_cf800_e10_x16", "finished": 100, "success": 88}, "seed0": {"label": "d24:obs_cf800_e10_x16_s0", "finished": 100, "success": 85}, "executed_steps": 16, "difference": -3}}, "d19_rows": {"rearrange_blocks:rearr_joint3_e30": {"seed42": {"label": "v22:rearr_joint3_e30", "finished": 100, "success": 96}, "seed0": {"label": "d19:rearr_joint3_e30_s0", "finished": 100, "success": 94}, "executed_steps": 8,
DIAG V24 D24: DESCRIBED -> /workspace/FastWAM-memory2/outputs/fullft/DIAG_V24_D24.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-report-j9.log):
```

[pool] 2026-12-12 11:24:22 exec A40-d24b-report-j9 GPU None 
[pool] 2026-12-12 11:24:30 A40-d24b-report-j9: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-report-j9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-report-j9.md
[queue5] 2026-12-12 11:24:42 A40-d24b-report-j9: PASS  rc=0
```

## A40-d24b-joint9_e30-obs-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s0.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      74     3      13       8       50  0.383
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   74    12       4      49        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1774 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:01 A40-d24b-joint9_e30-obs-s0: DONE  observe_and_pickup/on n=74  prog=0.00
```

## A40-d24b-joint9_e30-obs-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s1.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      75     3      13       8       51  0.383
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   75    12       4      50        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1775 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:29 A40-d24b-joint9_e30-obs-s1: DONE  observe_and_pickup/on n=75  prog=0.00
```

## A40-d24b-joint9_e30-obs-s2 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s2.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      80     3      13       9       55  0.523
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   80    12       4      55        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1780 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:12:52 A40-d24b-joint9_e30-obs-s2: DONE  observe_and_pickup/on n=80  prog=0.00
```

## A40-d24b-joint9_e30-obs-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s3.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      78     3      13       9       53  0.523
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   78    12       4      53        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1778 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:53 A40-d24b-joint9_e30-obs-s3: DONE  observe_and_pickup/on n=79  prog=0.00
```

## A40-d24b-joint9_e30-obs-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s4.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      72     3      13       8       48  0.383
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   72    12       4      47        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1772 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:10:01 A40-d24b-joint9_e30-obs-s4: DONE  observe_and_pickup/on n=72  prog=0.00
```

## A40-d24b-joint9_e30-obs-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s5.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      77     3      13       9       52  0.523
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   77    12       4      52        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1777 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:49 A40-d24b-joint9_e30-obs-s5: DONE  observe_and_pickup/on n=77  prog=0.00
```

## A40-d24b-joint9_e30-obs-s6 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s6.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      76     3      13       9       51  0.523
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   76    12       4      51        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1776 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:32 A40-d24b-joint9_e30-obs-s6: DONE  observe_and_pickup/on n=76  prog=0.00
```

## A40-d24b-joint9_e30-obs-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s7.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         100    84       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      79     3      13       9       54  0.523
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   79    12       4      54        9  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1779 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:11:54 A40-d24b-joint9_e30-obs-s7: DONE  observe_and_pickup/on n=79  prog=0.00
```

## A40-d24b-joint9_e30-obs-s8 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s8.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         139   123       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1839 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:40:48 A40-d24b-joint9_e30-obs-s8: DONE  observe_and_pickup/on n=100  prog=0.00
```

## A40-d24b-joint9_e30-obs-s9 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-obs-s9.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         137   121       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on      99     5      15      12       67  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on   99    16       4      68       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1836 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-obs-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'observe_and_pickup'
[queue5] 2026-12-12 13:40:18 A40-d24b-joint9_e30-obs-s9: DONE  observe_and_pickup/on n=99  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s0 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s0.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         159   143       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1859 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:50:40 A40-d24b-joint9_e30-rearr-s0: DONE  rearrange_blocks/on n=59  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s1 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s1.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         157   141       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1857 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:50:00 A40-d24b-joint9_e30-rearr-s1: DONE  rearrange_blocks/on n=57  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s2 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s2.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         161   145       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1861 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:51:00 A40-d24b-joint9_e30-rearr-s2: DONE  rearrange_blocks/on n=61  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s3.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         162   146       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1862 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:51:08 A40-d24b-joint9_e30-rearr-s3: DONE  rearrange_blocks/on n=62  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s4.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         163   147       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1863 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:51:23 A40-d24b-joint9_e30-rearr-s4: DONE  rearrange_blocks/on n=63  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s5 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s5.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         164   148       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1864 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 13:51:44 A40-d24b-joint9_e30-rearr-s5: DONE  rearrange_blocks/on n=64  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s6.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         221   205       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1921 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 14:18:52 A40-d24b-joint9_e30-rearr-s6: DONE  rearrange_blocks/on n=93  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s7 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s7.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         218   202       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1918 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 14:18:20 A40-d24b-joint9_e30-rearr-s7: DONE  rearrange_blocks/on n=91  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s8 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s8.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         243   227       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1943 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 14:29:25 A40-d24b-joint9_e30-rearr-s8: DONE  rearrange_blocks/on n=99  prog=0.00
```

## A40-d24b-joint9_e30-rearr-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-rearr-s9.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         244   227       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1944 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-12 14:30:49 A40-d24b-joint9_e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-d24b-joint9_e30-put-s0 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s0.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         238   222       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1938 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s0.log):
```

[pool] 2026-12-12 13:52:29 exec A40-d24b-joint9_e30-put-s0 GPU 5 
[pool] 2026-12-12 13:52:38 A40-d24b-joint9_e30-put-s0: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s0.md
[queue5] 2026-12-12 14:27:17 A40-d24b-joint9_e30-put-s0: DONE  put_back_block/on n=40 lifted=40 centre=40 pressed=40 stage1=40 regrasp=40 returned=40 success=40 prog=1.00
```

## A40-d24b-joint9_e30-put-s1 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s1.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         239   223       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1939 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s1.log):
```

[pool] 2026-12-12 13:53:09 exec A40-d24b-joint9_e30-put-s1 GPU 2 
[pool] 2026-12-12 13:53:18 A40-d24b-joint9_e30-put-s1: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s1.md
[queue5] 2026-12-12 14:27:40 A40-d24b-joint9_e30-put-s1: DONE  put_back_block/on n=41 lifted=41 centre=41 pressed=41 stage1=41 regrasp=41 returned=41 success=41 prog=1.00
```

## A40-d24b-joint9_e30-put-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s2.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         237   221       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1937 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s2.log):
```

[pool] 2026-12-12 13:53:09 exec A40-d24b-joint9_e30-put-s2 GPU 7 
[pool] 2026-12-12 13:53:18 A40-d24b-joint9_e30-put-s2: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s2.md
[queue5] 2026-12-12 14:26:57 A40-d24b-joint9_e30-put-s2: DONE  put_back_block/on n=39 lifted=39 centre=39 pressed=39 stage1=39 regrasp=39 returned=39 success=39 prog=1.00
```

## A40-d24b-joint9_e30-put-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s3.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         241   225       1      10        5  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1941 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s3.log):
```

[pool] 2026-12-12 13:54:27 exec A40-d24b-joint9_e30-put-s3 GPU 3 
[pool] 2026-12-12 13:54:37 A40-d24b-joint9_e30-put-s3: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s3.md
[queue5] 2026-12-12 14:27:58 A40-d24b-joint9_e30-put-s3: DONE  put_back_block/on n=43 lifted=43 centre=43 pressed=43 stage1=43 regrasp=43 returned=43 success=43 prog=1.00
```

## A40-d24b-joint9_e30-put-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s4.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         293   276       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1993 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s4.log):
```

[pool] 2026-12-12 14:19:46 exec A40-d24b-joint9_e30-put-s4 GPU 4 
[pool] 2026-12-12 14:19:55 A40-d24b-joint9_e30-put-s4: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s4.md
[queue5] 2026-12-12 14:53:38 A40-d24b-joint9_e30-put-s4: DONE  put_back_block/on n=86 lifted=86 centre=86 pressed=86 stage1=86 regrasp=86 returned=86 success=86 prog=1.00
```

## A40-d24b-joint9_e30-put-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s5.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         296   279       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 1996 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s5.log):
```

[pool] 2026-12-12 14:20:25 exec A40-d24b-joint9_e30-put-s5 GPU 0 
[pool] 2026-12-12 14:20:36 A40-d24b-joint9_e30-put-s5: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s5.md
[queue5] 2026-12-12 14:55:06 A40-d24b-joint9_e30-put-s5: DONE  put_back_block/on n=88 lifted=88 centre=88 pressed=88 stage1=88 regrasp=88 returned=88 success=88 prog=1.00
```

## A40-d24b-joint9_e30-put-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s6.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         309   292       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2009 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s6.log):
```

[pool] 2026-12-12 14:28:31 exec A40-d24b-joint9_e30-put-s6 GPU 5 
[pool] 2026-12-12 14:28:39 A40-d24b-joint9_e30-put-s6: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s6.md
[queue5] 2026-12-12 15:02:46 A40-d24b-joint9_e30-put-s6: DONE  put_back_block/on n=98 lifted=98 centre=98 pressed=98 stage1=98 regrasp=98 returned=98 success=98 prog=1.00
```

## A40-d24b-joint9_e30-put-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s7.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         308   291       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2008 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s7.log):
```

[pool] 2026-12-12 14:28:31 exec A40-d24b-joint9_e30-put-s7 GPU 7 
[pool] 2026-12-12 14:28:40 A40-d24b-joint9_e30-put-s7: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s7.md
[queue5] 2026-12-12 15:02:24 A40-d24b-joint9_e30-put-s7: DONE  put_back_block/on n=97 lifted=97 centre=97 pressed=97 stage1=97 regrasp=97 returned=97 success=97 prog=1.00
```

## A40-d24b-joint9_e30-put-s8 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s8.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         310   293       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2010 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s8.log):
```

[pool] 2026-12-12 14:29:10 exec A40-d24b-joint9_e30-put-s8 GPU 2 
[pool] 2026-12-12 14:29:19 A40-d24b-joint9_e30-put-s8: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s8.md
[queue5] 2026-12-12 15:02:53 A40-d24b-joint9_e30-put-s8: DONE  put_back_block/on n=99 lifted=99 centre=99 pressed=99 stage1=99 regrasp=99 returned=99 success=99 prog=1.00
```

## A40-d24b-joint9_e30-put-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s9.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         312   295       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2012 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-put-s9.log):
```

[pool] 2026-12-12 14:29:10 exec A40-d24b-joint9_e30-put-s9 GPU 3 
[pool] 2026-12-12 14:29:19 A40-d24b-joint9_e30-put-s9: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-put-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s9.md
[queue5] 2026-12-12 15:03:35 A40-d24b-joint9_e30-put-s9: DONE  put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
```

## A40-d24b-joint9_e30-swap-s0 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s0.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         325   308       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2025 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s0.log):
```

[pool] 2026-12-12 14:31:10 exec A40-d24b-joint9_e30-swap-s0 GPU 6 
[pool] 2026-12-12 14:31:19 A40-d24b-joint9_e30-swap-s0: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s0.md
[queue5] 2026-12-12 15:21:06 A40-d24b-joint9_e30-swap-s0: DONE  swap_blocks/on n=25 lifted=25 s1=25 s2=25 s3=25 pressed=25 success=25 prog=1.00
```

## A40-d24b-joint9_e30-swap-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s1.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         324   307       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2024 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s1.log):
```

[pool] 2026-12-12 14:32:29 exec A40-d24b-joint9_e30-swap-s1 GPU 1 
[pool] 2026-12-12 14:32:40 A40-d24b-joint9_e30-swap-s1: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s1.md
[queue5] 2026-12-12 15:21:02 A40-d24b-joint9_e30-swap-s1: DONE  swap_blocks/on n=24 lifted=24 s1=24 s2=24 s3=24 pressed=24 success=24 prog=1.00
```

## A40-d24b-joint9_e30-swap-s2 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s2.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         330   313       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2030 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s2.log):
```

[pool] 2026-12-12 14:54:38 exec A40-d24b-joint9_e30-swap-s2 GPU 4 
[pool] 2026-12-12 14:54:47 A40-d24b-joint9_e30-swap-s2: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s2.md
[queue5] 2026-12-12 15:39:35 A40-d24b-joint9_e30-swap-s2: DONE  swap_blocks/on n=30 lifted=30 s1=30 s2=30 s3=30 pressed=30 success=30 prog=1.00
```

## A40-d24b-joint9_e30-swap-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s3.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         348   331       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2048 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s3.log):
```

[pool] 2026-12-12 18:16:38 exec A40-d24b-joint9_e30-swap-s3 GPU 5 
[pool] 2026-12-12 18:16:49 A40-d24b-joint9_e30-swap-s3: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s3.md
[queue5] 2026-12-12 19:01:14 A40-d24b-joint9_e30-swap-s3: DONE  swap_blocks/on n=48 lifted=48 s1=48 s2=48 s3=48 pressed=48 success=48 prog=1.00
```

## A40-d24b-joint9_e30-swap-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s4.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         350   333       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2050 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s4.log):
```

[pool] 2026-12-12 18:23:19 exec A40-d24b-joint9_e30-swap-s4 GPU 7 
[pool] 2026-12-12 18:23:28 A40-d24b-joint9_e30-swap-s4: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s4.md
[queue5] 2026-12-12 19:07:47 A40-d24b-joint9_e30-swap-s4: DONE  swap_blocks/on n=50 lifted=50 s1=50 s2=50 s3=50 pressed=50 success=50 prog=1.00
```

## A40-d24b-joint9_e30-swap-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s5.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         368   351       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2068 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s5.log):
```

[pool] 2026-12-12 19:02:29 exec A40-d24b-joint9_e30-swap-s5 GPU 5 
[pool] 2026-12-12 19:02:38 A40-d24b-joint9_e30-swap-s5: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s5.md
[queue5] 2026-12-12 19:46:13 A40-d24b-joint9_e30-swap-s5: DONE  swap_blocks/on n=68 lifted=68 s1=68 s2=68 s3=68 pressed=68 success=68 prog=1.00
```

## A40-d24b-joint9_e30-swap-s6 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s6.log):
```
obs_arprop_e30_s0/on    observe_and_pickup 100     0.17  [0.11,0.26]         -    0.00      227        -        -        -    0.6
obs_cf800_e10_x16_s0/on observe_and_pickup 100     0.85  [0.77,0.91]         -    0.00      131        -        -        -    0.5
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         370   353       1      10        6  0.012
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2070 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s6.log):
```

[pool] 2026-12-12 19:09:07 exec A40-d24b-joint9_e30-swap-s6 GPU 7 
[pool] 2026-12-12 19:09:16 A40-d24b-joint9_e30-swap-s6: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s6.md
[queue5] 2026-12-12 19:53:35 A40-d24b-joint9_e30-swap-s6: DONE  swap_blocks/on n=70 lifted=70 s1=70 s2=70 s3=70 pressed=70 success=70 prog=1.00
```

## A40-d24b-joint9_e30-swap-s7 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s7.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on           8     8       0       0        0  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on           8     8       0       0        0  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         398   380       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2106 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s7.log):
```

[pool] 2026-12-12 19:46:59 exec A40-d24b-joint9_e30-swap-s7 GPU 5 
[pool] 2026-12-12 19:47:08 A40-d24b-joint9_e30-swap-s7: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s7.md
[queue5] 2026-12-12 20:33:28 A40-d24b-joint9_e30-swap-s7: DONE  swap_blocks/on n=98 lifted=98 s1=98 s2=98 s3=98 pressed=98 success=98 prog=1.00
```

## A40-d24b-joint9_e30-swap-s8 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s8.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on           9     9       0       0        0  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on           9     9       0       0        0  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         399   381       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2108 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s8.log):
```

[pool] 2026-12-12 19:49:38 exec A40-d24b-joint9_e30-swap-s8 GPU 3 
[pool] 2026-12-12 19:49:47 A40-d24b-joint9_e30-swap-s8: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s8.md
[queue5] 2026-12-12 20:35:29 A40-d24b-joint9_e30-swap-s8: DONE  swap_blocks/on n=99 lifted=99 s1=99 s2=99 s3=99 pressed=99 success=99 prog=1.00
```

## A40-d24b-joint9_e30-swap-s9 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s9.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on           9     9       0       0        0  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on           9     9       0       0        0  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2109 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-swap-s9.log):
```

[pool] 2026-12-12 19:52:16 exec A40-d24b-joint9_e30-swap-s9 GPU 2 
[pool] 2026-12-12 19:52:26 A40-d24b-joint9_e30-swap-s9: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-swap-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s9.md
[queue5] 2026-12-12 20:36:58 A40-d24b-joint9_e30-swap-s9: DONE  swap_blocks/on n=100 lifted=100 s1=100 s2=100 s3=100 pressed=100 success=100 prog=1.00
```

## A40-d24b-joint9_e30-batt-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s0.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          10    10       0       0        0  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          10    10       0       0        0  1.000
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2110 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 20:37:28 A40-d24b-joint9_e30-batt-s0: DONE  battery_try/on n=10  prog=0.00
```

## A40-d24b-joint9_e30-batt-s1 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s1.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          30    28       1       0        1  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          30    28       2       0        0  0.500
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2130 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 21:25:48 A40-d24b-joint9_e30-batt-s1: DONE  battery_try/on n=30  prog=0.00
```

## A40-d24b-joint9_e30-batt-s2 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s2.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          29    27       1       0        1  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          29    27       2       0        0  0.500
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2129 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-12 21:22:05 A40-d24b-joint9_e30-batt-s2: DONE  battery_try/on n=29  prog=0.00
```

## A40-d24b-joint9_e30-batt-s3 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s3.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          56    53       2       0        1  0.500
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          56    53       3       0        0  0.250
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2156 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-13 00:39:46 A40-d24b-joint9_e30-batt-s3: DONE  battery_try/on n=56  prog=0.00
```

## A40-d24b-joint9_e30-batt-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s4.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          51    49       1       0        1  1.000
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          51    49       2       0        0  0.500
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2151 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-13 00:30:58 A40-d24b-joint9_e30-batt-s4: DONE  battery_try/on n=51  prog=0.00
```

## A40-d24b-joint9_e30-batt-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s5.log):
```
press_fast_e30_s0/on    press_button     100     0.21  [0.14,0.30]         -    0.00     1275        -        -        -    0.6
press_fast_long_e90_s0/onpress_button     100     0.28  [0.20,0.37]         -    0.00     1222        -        -        -    0.6
press_g400_e10_s0/on    press_button     100     0.54  [0.44,0.63]         -    0.00      961        -        -        -    0.6
rank_joint4_e20_s0/on   blocks_ranking_try 100     0.98  [0.93,0.99]      1.00    0.00     1424        -        -        -    0.6
ranking_v3a_e30_s0/on   blocks_ranking_try 100     0.91  [0.84,0.95]      1.00    0.00     1545        -        -        -    0.6
swapT_g400_e10_s0/on    swap_T           100     1.00  [0.96,1.00]         -    1.00      294        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  battery_arprop_e30_s0/on vs battery_clock_e30_s0/on  100    95       1       1        3  1.000
  battery_arprop_e30_s0/on vs joint9_e30_s0/on          69    64       2       0        3  0.500
  battery_clock_e30_s0/on  vs joint9_e30_s0/on          69    63       3       1        2  0.625
  joint4_e30_s0/on         vs joint9_e30_s0/on         400   382       1      11        6  0.006
  joint4_e30_s0/on         vs swapT_g400_e10_s0/on     100    85       0      15        0  0.000
  joint9_e30_s0/on         vs obs_arprop_e30_s0/on     100     5      15      12       68  0.701
  joint9_e30_s0/on         vs obs_cf800_e10_x16_s0/on  100    16       4      69       11  0.000
  joint9_e30_s0/on         vs rank_joint4_e20_s0/on    100    97       2       1        0  1.000
  joint9_e30_s0/on         vs ranking_v3a_e30_s0/on    100    91       8       0        1  0.008
  joint9_e30_s0/on         vs swapT_g400_e10_s0/on     100    94       0       6        0  0.031
  obs_arprop_e30_s0/on     vs obs_cf800_e10_x16_s0/on  100    14       3      71       12  0.000
  press_fast_e30_s0/on     vs press_fast_long_e90_s0/on 100     9      12      19       60  0.281
  press_fast_e30_s0/on     vs press_g400_e10_s0/on     100    12       9      42       37  0.000
  press_fast_long_e90_s0/on vs press_g400_e10_s0/on     100    19       9      35       37  0.000
  rank_joint4_e20_s0/on    vs ranking_v3a_e30_s0/on    100    89       9       2        0  0.065

[summary] 2169 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'battery_try'
[queue5] 2026-12-13 01:02:31 A40-d24b-joint9_e30-batt-s5: DONE  battery_try/on n=70  prog=0.00
```

## A40-d24b-joint9_e30-batt-s6 (running, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s6.log):
```
[closed-loop] 2026-12-12 17:14:43 start joint9_e30_s0/on battery_try seed=100099 target_limit=1000 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/joint9_e30_s0/on/battery_try/seed_100099
[decide] 2026-12-12 17:15:48 joint9_e30_s0/on battery_try seed=100099 frame=0/1000 hist=0 policy=0.4s elapsed=7s
[decide] 2026-12-12 17:15:59 joint9_e30_s0/on battery_try seed=100099 frame=32/1000 hist=2 policy=0.6s elapsed=17s
[decide] 2026-12-12 17:16:10 joint9_e30_s0/on battery_try seed=100099 frame=64/1000 hist=3 policy=0.5s elapsed=28s
[decide] 2026-12-12 17:16:20 joint9_e30_s0/on battery_try seed=100099 frame=96/1000 hist=3 policy=0.6s elapsed=39s
[decide] 2026-12-12 17:16:31 joint9_e30_s0/on battery_try seed=100099 frame=128/1000 hist=3 policy=0.6s elapsed=50s
[decide] 2026-12-12 17:16:43 joint9_e30_s0/on battery_try seed=100099 frame=160/1000 hist=3 policy=0.6s elapsed=62s
[decide] 2026-12-12 17:16:54 joint9_e30_s0/on battery_try seed=100099 frame=192/1000 hist=3 policy=0.6s elapsed=72s
[decide] 2026-12-12 17:17:04 joint9_e30_s0/on battery_try seed=100099 frame=224/1000 hist=3 policy=0.6s elapsed=83s
[decide] 2026-12-12 17:17:15 joint9_e30_s0/on battery_try seed=100099 frame=256/1000 hist=3 policy=0.6s elapsed=94s
[decide] 2026-12-12 17:17:25 joint9_e30_s0/on battery_try seed=100099 frame=288/1000 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-12 17:17:36 joint9_e30_s0/on battery_try seed=100099 frame=320/1000 hist=3 policy=0.6s elapsed=115s
[decide] 2026-12-12 17:17:47 joint9_e30_s0/on battery_try seed=100099 frame=352/1000 hist=3 policy=0.6s elapsed=126s
[decide] 2026-12-12 17:18:01 joint9_e30_s0/on battery_try seed=100099 frame=384/1000 hist=3 policy=0.6s elapsed=139s
[decide] 2026-12-12 17:18:16 joint9_e30_s0/on battery_try seed=100099 frame=416/1000 hist=3 policy=0.6s elapsed=155s
[decide] 2026-12-12 17:18:27 joint9_e30_s0/on battery_try seed=100099 frame=448/1000 hist=3 policy=0.6s elapsed=166s
[decide] 2026-12-12 17:18:37 joint9_e30_s0/on battery_try seed=100099 frame=480/1000 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-12 17:18:47 joint9_e30_s0/on battery_try seed=100099 frame=512/1000 hist=3 policy=0.6s elapsed=186s
[decide] 2026-12-12 17:18:58 joint9_e30_s0/on battery_try seed=100099 frame=544/1000 hist=3 policy=0.6s elapsed=197s
[decide] 2026-12-12 17:19:09 joint9_e30_s0/on battery_try seed=100099 frame=576/1000 hist=3 policy=0.6s elapsed=207s
[decide] 2026-12-12 17:19:19 joint9_e30_s0/on battery_try seed=100099 frame=608/1000 hist=3 policy=0.6s elapsed=218s
[decide] 2026-12-12 17:19:30 joint9_e30_s0/on battery_try seed=100099 frame=640/1000 hist=3 policy=0.5s elapsed=229s
[decide] 2026-12-12 17:19:40 joint9_e30_s0/on battery_try seed=100099 frame=672/1000 hist=3 policy=0.6s elapsed=239s
[decide] 2026-12-12 17:19:50 joint9_e30_s0/on battery_try seed=100099 frame=704/1000 hist=3 policy=0.6s elapsed=249s
[decide] 2026-12-12 17:20:00 joint9_e30_s0/on battery_try seed=100099 frame=736/1000 hist=3 policy=0.6s elapsed=259s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s6.log):
```

[pool] 2026-12-13 00:32:31 exec A40-d24b-joint9_e30-batt-s6 GPU 3 
[pool] 2026-12-13 00:32:42 A40-d24b-joint9_e30-batt-s6: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s6.log
```

## A40-d24b-joint9_e30-batt-s7 (running, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s7.log):
```
[closed-loop] 2026-12-12 17:15:02 done  joint9_e30_s0/on battery_try seed=100068 success=True targets=576/1000 reward=0.0 lift=None  262s
[closed-loop] 2026-12-12 17:15:02 start joint9_e30_s0/on battery_try seed=100078 target_limit=1000 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/joint9_e30_s0/on/battery_try/seed_100078
[decide] 2026-12-12 17:16:00 joint9_e30_s0/on battery_try seed=100078 frame=0/1000 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-12 17:16:10 joint9_e30_s0/on battery_try seed=100078 frame=32/1000 hist=2 policy=0.6s elapsed=16s
[decide] 2026-12-12 17:16:21 joint9_e30_s0/on battery_try seed=100078 frame=64/1000 hist=3 policy=0.6s elapsed=27s
[decide] 2026-12-12 17:16:32 joint9_e30_s0/on battery_try seed=100078 frame=96/1000 hist=3 policy=0.6s elapsed=38s
[decide] 2026-12-12 17:16:43 joint9_e30_s0/on battery_try seed=100078 frame=128/1000 hist=3 policy=0.6s elapsed=49s
[decide] 2026-12-12 17:16:54 joint9_e30_s0/on battery_try seed=100078 frame=160/1000 hist=3 policy=0.6s elapsed=60s
[decide] 2026-12-12 17:17:05 joint9_e30_s0/on battery_try seed=100078 frame=192/1000 hist=3 policy=0.6s elapsed=71s
[decide] 2026-12-12 17:17:15 joint9_e30_s0/on battery_try seed=100078 frame=224/1000 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-12 17:17:26 joint9_e30_s0/on battery_try seed=100078 frame=256/1000 hist=3 policy=0.6s elapsed=92s
[decide] 2026-12-12 17:17:36 joint9_e30_s0/on battery_try seed=100078 frame=288/1000 hist=3 policy=0.6s elapsed=102s
[decide] 2026-12-12 17:17:46 joint9_e30_s0/on battery_try seed=100078 frame=320/1000 hist=3 policy=0.6s elapsed=112s
[decide] 2026-12-12 17:17:59 joint9_e30_s0/on battery_try seed=100078 frame=352/1000 hist=3 policy=0.6s elapsed=125s
[decide] 2026-12-12 17:18:15 joint9_e30_s0/on battery_try seed=100078 frame=384/1000 hist=3 policy=0.6s elapsed=141s
[decide] 2026-12-12 17:18:25 joint9_e30_s0/on battery_try seed=100078 frame=416/1000 hist=3 policy=0.6s elapsed=151s
[decide] 2026-12-12 17:18:36 joint9_e30_s0/on battery_try seed=100078 frame=448/1000 hist=3 policy=0.6s elapsed=162s
[decide] 2026-12-12 17:18:46 joint9_e30_s0/on battery_try seed=100078 frame=480/1000 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-12 17:18:56 joint9_e30_s0/on battery_try seed=100078 frame=512/1000 hist=3 policy=0.6s elapsed=182s
[decide] 2026-12-12 17:19:06 joint9_e30_s0/on battery_try seed=100078 frame=544/1000 hist=3 policy=0.6s elapsed=192s
[decide] 2026-12-12 17:19:17 joint9_e30_s0/on battery_try seed=100078 frame=576/1000 hist=3 policy=0.6s elapsed=203s
[decide] 2026-12-12 17:19:27 joint9_e30_s0/on battery_try seed=100078 frame=608/1000 hist=3 policy=0.6s elapsed=213s
[decide] 2026-12-12 17:19:38 joint9_e30_s0/on battery_try seed=100078 frame=640/1000 hist=3 policy=0.6s elapsed=224s
[decide] 2026-12-12 17:19:48 joint9_e30_s0/on battery_try seed=100078 frame=672/1000 hist=3 policy=0.6s elapsed=234s
[decide] 2026-12-12 17:19:58 joint9_e30_s0/on battery_try seed=100078 frame=704/1000 hist=3 policy=0.6s elapsed=244s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s7.log):
```

[pool] 2026-12-13 00:41:09 exec A40-d24b-joint9_e30-batt-s7 GPU 2 
[pool] 2026-12-13 00:41:18 A40-d24b-joint9_e30-batt-s7: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s7.log
```

## A40-d24b-joint9_e30-batt-s8 (running, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s8.log):
```
[closed-loop] 2026-12-12 17:14:28 done  joint9_e30_s0/on battery_try seed=100018 success=True targets=578/1000 reward=0.0 lift=None  268s
[closed-loop] 2026-12-12 17:14:28 start joint9_e30_s0/on battery_try seed=100028 target_limit=1000 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/joint9_e30_s0/on/battery_try/seed_100028
[decide] 2026-12-12 17:15:35 joint9_e30_s0/on battery_try seed=100028 frame=0/1000 hist=0 policy=0.5s elapsed=12s
[decide] 2026-12-12 17:15:46 joint9_e30_s0/on battery_try seed=100028 frame=32/1000 hist=2 policy=0.6s elapsed=23s
[decide] 2026-12-12 17:15:56 joint9_e30_s0/on battery_try seed=100028 frame=64/1000 hist=3 policy=0.6s elapsed=34s
[decide] 2026-12-12 17:16:08 joint9_e30_s0/on battery_try seed=100028 frame=96/1000 hist=3 policy=0.6s elapsed=45s
[decide] 2026-12-12 17:16:19 joint9_e30_s0/on battery_try seed=100028 frame=128/1000 hist=3 policy=0.5s elapsed=57s
[decide] 2026-12-12 17:16:30 joint9_e30_s0/on battery_try seed=100028 frame=160/1000 hist=3 policy=0.6s elapsed=68s
[decide] 2026-12-12 17:16:41 joint9_e30_s0/on battery_try seed=100028 frame=192/1000 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-12 17:16:52 joint9_e30_s0/on battery_try seed=100028 frame=224/1000 hist=3 policy=0.6s elapsed=89s
[decide] 2026-12-12 17:17:04 joint9_e30_s0/on battery_try seed=100028 frame=256/1000 hist=3 policy=0.6s elapsed=101s
[decide] 2026-12-12 17:17:14 joint9_e30_s0/on battery_try seed=100028 frame=288/1000 hist=3 policy=0.6s elapsed=111s
[decide] 2026-12-12 17:17:24 joint9_e30_s0/on battery_try seed=100028 frame=320/1000 hist=3 policy=0.6s elapsed=121s
[decide] 2026-12-12 17:17:35 joint9_e30_s0/on battery_try seed=100028 frame=352/1000 hist=3 policy=0.6s elapsed=132s
[closed-loop] 2026-12-12 17:17:47 done  joint9_e30_s0/on battery_try seed=100028 success=True targets=378/1000 reward=0.0 lift=None  199s
[closed-loop] 2026-12-12 17:17:47 start joint9_e30_s0/on battery_try seed=100039 target_limit=1000 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/d24/joint9_e30_s0/on/battery_try/seed_100039
[decide] 2026-12-12 17:18:35 joint9_e30_s0/on battery_try seed=100039 frame=0/1000 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-12 17:18:46 joint9_e30_s0/on battery_try seed=100039 frame=32/1000 hist=2 policy=0.5s elapsed=17s
[decide] 2026-12-12 17:18:56 joint9_e30_s0/on battery_try seed=100039 frame=64/1000 hist=3 policy=0.6s elapsed=28s
[decide] 2026-12-12 17:19:07 joint9_e30_s0/on battery_try seed=100039 frame=96/1000 hist=3 policy=0.6s elapsed=38s
[decide] 2026-12-12 17:19:18 joint9_e30_s0/on battery_try seed=100039 frame=128/1000 hist=3 policy=0.6s elapsed=49s
[decide] 2026-12-12 17:19:30 joint9_e30_s0/on battery_try seed=100039 frame=160/1000 hist=3 policy=0.7s elapsed=61s
[decide] 2026-12-12 17:19:40 joint9_e30_s0/on battery_try seed=100039 frame=192/1000 hist=3 policy=0.6s elapsed=71s
[decide] 2026-12-12 17:19:51 joint9_e30_s0/on battery_try seed=100039 frame=224/1000 hist=3 policy=0.6s elapsed=82s
[decide] 2026-12-12 17:20:02 joint9_e30_s0/on battery_try seed=100039 frame=256/1000 hist=3 policy=0.6s elapsed=93s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d24b-joint9_e30-batt-s8.log):
```

[pool] 2026-12-13 01:04:18 exec A40-d24b-joint9_e30-batt-s8 GPU 5 
[pool] 2026-12-13 01:04:28 A40-d24b-joint9_e30-batt-s8: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d24b-joint9_e30-batt-s8.log
```

## verdicts in the last 24.0 h

- A40-v23r2-joint9-e30-cover-s1: **DONE** (2026-12-12 01:32:19) cover_blocks/on n=42  prog=0.00
- A40-v23r2-joint9-e30-cover-s2: **DONE** (2026-12-12 01:45:33) cover_blocks/on n=51  prog=0.00
- A40-v23r2-joint9-e30-cover-s3: **DONE** (2026-12-12 01:48:45) cover_blocks/on n=53  prog=0.00
- A40-v23r2-joint9-e30-cover-s4: **DONE** (2026-12-12 01:49:19) cover_blocks/on n=54  prog=0.00
- A40-v23r2-joint9-e30-cover-s5: **DONE** (2026-12-12 02:40:49) cover_blocks/on n=90  prog=0.00
- A40-v23r2-joint9-e30-cover-s6: **DONE** (2026-12-12 02:42:56) cover_blocks/on n=92  prog=0.00
- A40-v23r2-joint9-e30-cover-s7: **DONE** (2026-12-12 02:54:36) cover_blocks/on n=97  prog=0.00
- A40-v23r2-joint9-e30-cover-s8: **DONE** (2026-12-12 03:02:02) cover_blocks/on n=100  prog=0.00
- A40-v23r2-joint9-e30-cover-s9: **DONE** (2026-12-12 02:57:59) cover_blocks/on n=99  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s0: **DONE** (2026-12-12 03:49:26) cover_blocks/on n=39  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s1: **DONE** (2026-12-12 03:51:41) cover_blocks/on n=42  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s2: **DONE** (2026-12-12 04:03:56) cover_blocks/on n=49  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s3: **DONE** (2026-12-12 04:04:48) cover_blocks/on n=51  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s4: **DONE** (2026-12-12 04:10:33) cover_blocks/on n=54  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s5: **DONE** (2026-12-12 04:58:24) cover_blocks/on n=89  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s6: **DONE** (2026-12-12 05:02:29) cover_blocks/on n=93  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s7: **DONE** (2026-12-12 05:14:25) cover_blocks/on n=97  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s8: **DONE** (2026-12-12 05:14:37) cover_blocks/on n=98  prog=0.00
- A40-v23r2-c42ref-cover_arprop_e30-cover-s9: **DONE** (2026-12-12 05:22:30) cover_blocks/on n=100  prog=0.00
- A40-V23-C42-ext-verdict-cover: **PASS** (2026-12-12 05:36:32) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C42-ext-verdict-cover.md
- A40-v23r2-joint9-e30-batt-s0: **DONE** (2026-12-12 05:14:49) battery_try/on n=28  prog=0.00
- A40-v23r2-joint9-e30-batt-s1: **DONE** (2026-12-12 05:12:58) battery_try/on n=26  prog=0.00
- A40-v23r2-joint9-e30-batt-s2: **DONE** (2026-12-12 05:35:05) battery_try/on n=54  prog=0.00
- A40-v23r2-joint9-e30-batt-s3: **DONE** (2026-12-12 05:53:41) battery_try/on n=82  prog=0.00
- A40-v23r2-joint9-e30-batt-s4: **DONE** (2026-12-12 05:59:04) battery_try/on n=89  prog=0.00
- A40-v23r2-joint9-e30-batt-s5: **DONE** (2026-12-12 05:57:11) battery_try/on n=86  prog=0.00
- A40-v23r2-joint9-e30-batt-s6: **DONE** (2026-12-12 06:08:20) battery_try/on n=99  prog=0.00
- A40-v23r2-joint9-e30-batt-s7: **DONE** (2026-12-12 06:09:07) battery_try/on n=100  prog=0.00
- A40-v23r2-joint9-e30-batt-s8: **DONE** (2026-12-12 06:08:08) battery_try/on n=98  prog=0.00
- A40-v23r2-joint9-e30-batt-s9: **DONE** (2026-12-12 06:05:49) battery_try/on n=96  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s0: **DONE** (2026-12-12 05:40:46) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s1: **DONE** (2026-12-12 05:44:44) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s2: **DONE** (2026-12-12 05:48:43) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s3: **DONE** (2026-12-12 05:52:40) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s4: **DONE** (2026-12-12 05:56:37) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s5: **DONE** (2026-12-12 05:57:21) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s6: **DONE** (2026-12-12 06:00:44) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s7: **DONE** (2026-12-12 06:00:45) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s8: **DONE** (2026-12-12 06:01:27) battery_try/on n=100  prog=0.00
- A40-v23r2-c42ref-battery_arprop_e30-batt-s9: **DONE** (2026-12-12 06:02:39) battery_try/on n=100  prog=0.00
- A40-V23-C42-ext-verdict-batt: **PASS** (2026-12-12 06:22:49) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C42-ext-verdict-batt.md
- A40-v25-press-official: **PASS** (2026-12-12 14:55:30) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-official.md
- A40-v25-press-render: **PASS** (2026-12-12 15:06:07) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-render.md
- A40-v25-press-probe: **PASS** (2026-12-12 16:40:41) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-press-probe.md
- A40-v25off-joint9_e30-press-s0: **DONE** (2026-12-12 16:38:25) press_button/on n=40 pressed=40 n1_correct=6 n2_correct=9 confirmed=40 count_correct=2 success=2 prog=0.26
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s0.md
- A40-v25off-joint9_e30-press-s1: **DONE** (2026-12-12 16:38:13) press_button/on n=39 pressed=39 n1_correct=6 n2_correct=9 confirmed=39 count_correct=2 success=2 prog=0.26
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s1.md
- A40-v25off-joint9_e30-press-s2: **DONE** (2026-12-12 16:22:34) press_button/on n=34 pressed=34 n1_correct=6 n2_correct=8 confirmed=34 count_correct=2 success=2 prog=0.27
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s2.md
- A40-v25off-joint9_e30-press-s3: **DONE** (2026-12-12 16:36:34) press_button/on n=38 pressed=38 n1_correct=6 n2_correct=9 confirmed=38 count_correct=2 success=2 prog=0.26
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s3.md
- A40-v25off-joint9_e30-press-s4: **DONE** (2026-12-12 18:13:32) press_button/on n=50 pressed=50 n1_correct=7 n2_correct=13 confirmed=50 count_correct=2 success=2 prog=0.25
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-joint9_e30-press-s4.md
- A40-v25off-press_fast_e30-press-s0: **DONE** (2026-12-12 18:14:25) press_button/on n=28 pressed=28 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s0.md
- A40-v25off-press_fast_e30-press-s1: **DONE** (2026-12-12 18:14:46) press_button/on n=29 pressed=29 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s1.md
- A40-v25off-press_fast_e30-press-s2: **DONE** (2026-12-12 18:15:11) press_button/on n=30 pressed=30 n1_correct=2 n2_correct=0 confirmed=2 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s2.md
- A40-v25off-press_fast_e30-press-s3: **DONE** (2026-12-12 19:47:56) press_button/on n=49 pressed=49 n1_correct=4 n2_correct=1 confirmed=4 count_correct=0 success=0 prog=0.22
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s3.md
- A40-v25off-press_fast_e30-press-s4: **DONE** (2026-12-12 19:50:35) press_button/on n=50 pressed=50 n1_correct=4 n2_correct=1 confirmed=4 count_correct=0 success=0 prog=0.22
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25off-press_fast_e30-press-s4.md
- A40-D25-report: **PASS** (2026-12-12 20:33:21) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-D25-report.md
- A40-v25-genprogress-1: **PASS** (2026-12-13 00:35:59) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v25-genprogress-1.md
- A40-fetch-swapT_g400_s18-e10: **PASS** (2026-12-12 20:12:09) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-swapT_g400_s18-e10.md
- A40-v24fb-swapT_g400_s18-e10-smoke: **PASS** (2026-12-12 20:38:17) swap_T/on n=1  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s0: **DONE** (2026-12-12 21:07:01) swap_T/on n=19  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s1: **DONE** (2026-12-12 21:08:49) swap_T/on n=20  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s2: **DONE** (2026-12-12 21:38:00) swap_T/on n=46  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s3: **DONE** (2026-12-12 21:39:12) swap_T/on n=48  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s4: **DONE** (2026-12-12 21:52:16) swap_T/on n=65  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s5: **DONE** (2026-12-12 21:56:20) swap_T/on n=70  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s6: **DONE** (2026-12-12 22:08:58) swap_T/on n=86  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s7: **DONE** (2026-12-12 22:09:37) swap_T/on n=88  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s8: **DONE** (2026-12-12 22:22:45) swap_T/on n=98  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT-s9: **DONE** (2026-12-12 22:26:41) swap_T/on n=100  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s0: **DONE** (2026-12-12 22:50:52) swap_T/on n=30  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s1: **DONE** (2026-12-12 22:51:41) swap_T/on n=31  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s2: **DONE** (2026-12-12 23:03:19) swap_T/on n=42  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s3: **DONE** (2026-12-12 23:07:19) swap_T/on n=46  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s4: **DONE** (2026-12-12 23:32:45) swap_T/on n=70  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s5: **DONE** (2026-12-12 23:33:57) swap_T/on n=73  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s6: **DONE** (2026-12-12 23:44:43) swap_T/on n=81  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s7: **DONE** (2026-12-12 23:48:30) swap_T/on n=85  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s8: **DONE** (2026-12-13 00:14:05) swap_T/on n=99  prog=0.00
- A40-v24fb-swapT_g400_s18-e10-swapT50-s9: **DONE** (2026-12-13 00:15:05) swap_T/on n=100  prog=0.00
- A40-V24FB-DESC-swapT_g400_s18: **PASS** (2026-12-13 00:15:23) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V24FB-DESC-swapT_g400_s18.md
- A40-covnone30-s6: **DONE** (2026-12-12 07:42:02) cover_blocks/on n=97  prog=0.00
- A40-covnone30-s7: **DONE** (2026-12-12 07:44:59) cover_blocks/on n=100  prog=0.00
- A40-covnone30-s8: **DONE** (2026-12-12 07:43:41) cover_blocks/on n=98  prog=0.00
- A40-covnone30-s9: **DONE** (2026-12-12 07:44:20) cover_blocks/on n=99  prog=0.00
- A40-COVNONE-report: **PASS** (2026-12-12 07:45:20) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-COVNONE-report.md
- A40-fetch-obs_s800_s18-e10: **INCONCLUSIVE** (2026-12-12 14:49:34) rc=-2
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-obs_s800_s18-e10.md
- A40-fs-obs_s800_s18-e10-s0: **SKIPPED** (2026-12-12 14:49:54) 
- A40-fs-obs_s800_s18-e10-s1: **SKIPPED** (2026-12-12 14:49:54) 
- A40-fs-obs_s800_s18-e10-s2: **SKIPPED** (2026-12-12 14:49:54) 
- A40-fs-obs_s800_s18-e10-s3: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s4: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s5: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s6: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s7: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s8: **SKIPPED** (2026-12-12 14:49:55) 
- A40-fs-obs_s800_s18-e10-s9: **SKIPPED** (2026-12-12 14:49:56) 
- A40-FS-report-obs_s800_s18-e10: **PASS** (2026-12-12 14:50:21) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-FS-report-obs_s800_s18-e10.md
- A40-d8-j9e30_s50-s2: **DONE** (2026-12-12 06:48:50) swap_T/on n=57  prog=0.00
- A40-d8-j9e30_s50-s3: **DONE** (2026-12-12 06:51:23) swap_T/on n=60  prog=0.00
- A40-d8-j9e30_s50-s4: **DONE** (2026-12-12 06:50:41) swap_T/on n=58  prog=0.00
- A40-d8-j9e30_s50-s5: **DONE** (2026-12-12 06:50:51) swap_T/on n=59  prog=0.00
- A40-d8-j9e30_s50-s6: **DONE** (2026-12-12 07:34:54) swap_T/on n=98  prog=0.00
- A40-d8-j9e30_s50-s7: **DONE** (2026-12-12 07:32:48) swap_T/on n=96  prog=0.00
- A40-d8-j9e30_s50-s8: **DONE** (2026-12-12 07:37:16) swap_T/on n=100  prog=0.00
- A40-d8-j9e30_s50-s9: **DONE** (2026-12-12 07:37:03) swap_T/on n=99  prog=0.00
- A40-d8-j9e30_s50-report: **PASS** (2026-12-12 07:38:22) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d8-j9e30_s50-report.md
- A40-d8-j4s18_s50-s9: **DONE** (2026-12-12 08:24:00) swap_T/on n=100  prog=0.00
- A40-d8-j4s18_s50-report: **PASS** (2026-12-12 08:24:41) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d8-j4s18_s50-report.md
- A40-d24b-joint9_e30-swapT-s0: **DONE** (2026-12-12 08:08:34) swap_T/on n=51  prog=0.00
- A40-d24b-joint9_e30-swapT-s1: **DONE** (2026-12-12 08:13:01) swap_T/on n=61  prog=0.00
- A40-d24b-joint9_e30-swapT-s2: **DONE** (2026-12-12 08:12:02) swap_T/on n=58  prog=0.00
- A40-d24b-joint9_e30-swapT-s3: **DONE** (2026-12-12 08:17:05) swap_T/on n=67  prog=0.00
- A40-d24b-joint9_e30-swapT-s4: **DONE** (2026-12-12 08:20:25) swap_T/on n=73  prog=0.00
- A40-d24b-joint9_e30-swapT-s5: **DONE** (2026-12-12 08:18:30) swap_T/on n=71  prog=0.00
- A40-d24b-joint9_e30-swapT-s6: **DONE** (2026-12-12 08:21:43) swap_T/on n=75  prog=0.00
- A40-d24b-joint9_e30-swapT-s7: **DONE** (2026-12-12 08:44:54) swap_T/on n=99  prog=0.00
- A40-d24b-joint9_e30-swapT-s8: **DONE** (2026-12-12 08:44:31) swap_T/on n=98  prog=0.00
- A40-d24b-joint9_e30-swapT-s9: **DONE** (2026-12-12 08:45:59) swap_T/on n=100  prog=0.00
- A40-d24b-joint9_e30-rank-s0: **DONE** (2026-12-12 09:34:34) blocks_ranking_try/on n=52  prog=0.00
- A40-d24b-joint9_e30-rank-s1: **DONE** (2026-12-12 10:10:59) blocks_ranking_try/on n=81  prog=0.00
- A40-d24b-joint9_e30-rank-s2: **DONE** (2026-12-12 09:48:24) blocks_ranking_try/on n=64  prog=0.00
- A40-d24b-joint9_e30-rank-s3: **DONE** (2026-12-12 10:00:14) blocks_ranking_try/on n=73  prog=0.00
- A40-d24b-joint9_e30-rank-s4: **DONE** (2026-12-12 10:17:42) blocks_ranking_try/on n=85  prog=0.00
- A40-d24b-joint9_e30-rank-s5: **DONE** (2026-12-12 10:19:16) blocks_ranking_try/on n=86  prog=0.00
- A40-d24b-joint9_e30-rank-s6: **DONE** (2026-12-12 10:16:03) blocks_ranking_try/on n=84  prog=0.00
- A40-d24b-joint9_e30-rank-s7: **DONE** (2026-12-12 10:11:22) blocks_ranking_try/on n=82  prog=0.00
- A40-d24b-joint9_e30-rank-s8: **DONE** (2026-12-12 11:23:44) blocks_ranking_try/on n=100  prog=0.00
- A40-d24b-joint9_e30-rank-s9: **DONE** (2026-12-12 11:11:54) blocks_ranking_try/on n=98  prog=0.00
- A40-d24b-report-j9: **PASS** (2026-12-12 11:24:34) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-report-j9.md
- A40-d24b-joint9_e30-obs-s0: **DONE** (2026-12-12 13:10:52) observe_and_pickup/on n=74  prog=0.00
- A40-d24b-joint9_e30-obs-s1: **DONE** (2026-12-12 13:11:20) observe_and_pickup/on n=75  prog=0.00
- A40-d24b-joint9_e30-obs-s2: **DONE** (2026-12-12 13:12:43) observe_and_pickup/on n=80  prog=0.00
- A40-d24b-joint9_e30-obs-s3: **DONE** (2026-12-12 13:11:44) observe_and_pickup/on n=79  prog=0.00
- A40-d24b-joint9_e30-obs-s4: **DONE** (2026-12-12 13:09:51) observe_and_pickup/on n=72  prog=0.00
- A40-d24b-joint9_e30-obs-s5: **DONE** (2026-12-12 13:11:40) observe_and_pickup/on n=77  prog=0.00
- A40-d24b-joint9_e30-obs-s6: **DONE** (2026-12-12 13:11:23) observe_and_pickup/on n=76  prog=0.00
- A40-d24b-joint9_e30-obs-s7: **DONE** (2026-12-12 13:11:45) observe_and_pickup/on n=79  prog=0.00
- A40-d24b-joint9_e30-obs-s8: **DONE** (2026-12-12 13:40:39) observe_and_pickup/on n=100  prog=0.00
- A40-d24b-joint9_e30-obs-s9: **DONE** (2026-12-12 13:40:09) observe_and_pickup/on n=99  prog=0.00
- A40-d24b-joint9_e30-rearr-s0: **DONE** (2026-12-12 13:50:31) rearrange_blocks/on n=59  prog=0.00
- A40-d24b-joint9_e30-rearr-s1: **DONE** (2026-12-12 13:49:51) rearrange_blocks/on n=57  prog=0.00
- A40-d24b-joint9_e30-rearr-s2: **DONE** (2026-12-12 13:50:51) rearrange_blocks/on n=61  prog=0.00
- A40-d24b-joint9_e30-rearr-s3: **DONE** (2026-12-12 13:50:59) rearrange_blocks/on n=62  prog=0.00
- A40-d24b-joint9_e30-rearr-s4: **DONE** (2026-12-12 13:51:14) rearrange_blocks/on n=63  prog=0.00
- A40-d24b-joint9_e30-rearr-s5: **DONE** (2026-12-12 13:51:34) rearrange_blocks/on n=64  prog=0.00
- A40-d24b-joint9_e30-rearr-s6: **DONE** (2026-12-12 14:18:43) rearrange_blocks/on n=93  prog=0.00
- A40-d24b-joint9_e30-rearr-s7: **DONE** (2026-12-12 14:18:11) rearrange_blocks/on n=91  prog=0.00
- A40-d24b-joint9_e30-rearr-s8: **DONE** (2026-12-12 14:29:16) rearrange_blocks/on n=99  prog=0.00
- A40-d24b-joint9_e30-rearr-s9: **DONE** (2026-12-12 14:30:40) rearrange_blocks/on n=100  prog=0.00
- A40-d24b-joint9_e30-put-s0: **DONE** (2026-12-12 14:27:01) put_back_block/on n=40 lifted=40 centre=40 pressed=40 stage1=40 regrasp=40 returned=40 success=40 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s0.md
- A40-d24b-joint9_e30-put-s1: **DONE** (2026-12-12 14:27:24) put_back_block/on n=41 lifted=41 centre=41 pressed=41 stage1=41 regrasp=41 returned=41 success=41 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s1.md
- A40-d24b-joint9_e30-put-s2: **DONE** (2026-12-12 14:26:42) put_back_block/on n=39 lifted=39 centre=39 pressed=39 stage1=39 regrasp=39 returned=39 success=39 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s2.md
- A40-d24b-joint9_e30-put-s3: **DONE** (2026-12-12 14:27:41) put_back_block/on n=43 lifted=43 centre=43 pressed=43 stage1=43 regrasp=43 returned=43 success=43 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s3.md
- A40-d24b-joint9_e30-put-s4: **DONE** (2026-12-12 14:53:15) put_back_block/on n=86 lifted=86 centre=86 pressed=86 stage1=86 regrasp=86 returned=86 success=86 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s4.md
- A40-d24b-joint9_e30-put-s5: **DONE** (2026-12-12 14:54:42) put_back_block/on n=88 lifted=88 centre=88 pressed=88 stage1=88 regrasp=88 returned=88 success=88 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s5.md
- A40-d24b-joint9_e30-put-s6: **DONE** (2026-12-12 15:02:21) put_back_block/on n=98 lifted=98 centre=98 pressed=98 stage1=98 regrasp=98 returned=98 success=98 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s6.md
- A40-d24b-joint9_e30-put-s7: **DONE** (2026-12-12 15:01:59) put_back_block/on n=97 lifted=97 centre=97 pressed=97 stage1=97 regrasp=97 returned=97 success=97 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s7.md
- A40-d24b-joint9_e30-put-s8: **DONE** (2026-12-12 15:02:28) put_back_block/on n=99 lifted=99 centre=99 pressed=99 stage1=99 regrasp=99 returned=99 success=99 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s8.md
- A40-d24b-joint9_e30-put-s9: **DONE** (2026-12-12 15:03:10) put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-put-s9.md
- A40-d24b-joint9_e30-swap-s0: **DONE** (2026-12-12 15:20:48) swap_blocks/on n=25 lifted=25 s1=25 s2=25 s3=25 pressed=25 success=25 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s0.md
- A40-d24b-joint9_e30-swap-s1: **DONE** (2026-12-12 15:20:44) swap_blocks/on n=24 lifted=24 s1=24 s2=24 s3=24 pressed=24 success=24 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s1.md
- A40-d24b-joint9_e30-swap-s2: **DONE** (2026-12-12 15:39:15) swap_blocks/on n=30 lifted=30 s1=30 s2=30 s3=30 pressed=30 success=30 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s2.md
- A40-d24b-joint9_e30-swap-s3: **DONE** (2026-12-12 19:00:48) swap_blocks/on n=48 lifted=48 s1=48 s2=48 s3=48 pressed=48 success=48 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s3.md
- A40-d24b-joint9_e30-swap-s4: **DONE** (2026-12-12 19:07:20) swap_blocks/on n=50 lifted=50 s1=50 s2=50 s3=50 pressed=50 success=50 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s4.md
- A40-d24b-joint9_e30-swap-s5: **DONE** (2026-12-12 19:45:38) swap_blocks/on n=68 lifted=68 s1=68 s2=68 s3=68 pressed=68 success=68 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s5.md
- A40-d24b-joint9_e30-swap-s6: **DONE** (2026-12-12 19:53:00) swap_blocks/on n=70 lifted=70 s1=70 s2=70 s3=70 pressed=70 success=70 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s6.md
- A40-d24b-joint9_e30-swap-s7: **DONE** (2026-12-12 20:32:44) swap_blocks/on n=98 lifted=98 s1=98 s2=98 s3=98 pressed=98 success=98 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s7.md
- A40-d24b-joint9_e30-swap-s8: **DONE** (2026-12-12 20:34:44) swap_blocks/on n=99 lifted=99 s1=99 s2=99 s3=99 pressed=99 success=99 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s8.md
- A40-d24b-joint9_e30-swap-s9: **DONE** (2026-12-12 20:36:14) swap_blocks/on n=100 lifted=100 s1=100 s2=100 s3=100 pressed=100 success=100 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d24b-joint9_e30-swap-s9.md
- A40-d24b-joint9_e30-batt-s0: **DONE** (2026-12-12 20:37:19) battery_try/on n=10  prog=0.00
- A40-d24b-joint9_e30-batt-s1: **DONE** (2026-12-12 21:25:39) battery_try/on n=30  prog=0.00
- A40-d24b-joint9_e30-batt-s2: **DONE** (2026-12-12 21:21:56) battery_try/on n=29  prog=0.00
- A40-d24b-joint9_e30-batt-s3: **DONE** (2026-12-13 00:39:37) battery_try/on n=56  prog=0.00
- A40-d24b-joint9_e30-batt-s4: **DONE** (2026-12-13 00:30:49) battery_try/on n=51  prog=0.00
- A40-d24b-joint9_e30-batt-s5: **DONE** (2026-12-13 01:02:21) battery_try/on n=70  prog=0.00

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-12 16:42:28 A40-v25off-press_fast_e30-press-s2: started on GPU 7 (attempt 1, exec pid 3102366)
[pool] 2026-12-12 18:15:18 A40-v25off-press_fast_e30-press-s3: started on GPU 3 (attempt 1, exec pid 3138880)
[pool] 2026-12-12 18:15:58 A40-v25off-press_fast_e30-press-s4: started on GPU 2 (attempt 1, exec pid 3139200)
[pool] 2026-12-12 18:16:38 A40-d24b-joint9_e30-swap-s3: started on GPU 5 (attempt 1, exec pid 3139345)
[pool] 2026-12-12 18:23:19 A40-d24b-joint9_e30-swap-s4: started on GPU 7 (attempt 1, exec pid 3142123)
[pool] 2026-12-12 19:02:29 A40-d24b-joint9_e30-swap-s5: started on GPU 5 (attempt 1, exec pid 3159939)
[pool] 2026-12-12 19:09:07 A40-d24b-joint9_e30-swap-s6: started on GPU 7 (attempt 1, exec pid 3163021)
[pool] 2026-12-12 19:46:59 A40-d24b-joint9_e30-swap-s7: started on GPU 5 (attempt 1, exec pid 3181593)
[pool] 2026-12-12 19:49:38 A40-d24b-joint9_e30-swap-s8: started on GPU 3 (attempt 1, exec pid 3183035)
[pool] 2026-12-12 19:52:16 A40-d24b-joint9_e30-swap-s9: started on GPU 2 (attempt 1, exec pid 3184200)
[pool] 2026-12-12 19:54:58 A40-d24b-joint9_e30-batt-s0: started on GPU 7 (attempt 1, exec pid 3185469)
[pool] 2026-12-12 20:34:13 A40-v24fb-swapT_g400_s18-e10-smoke: started on GPU 5 (attempt 1, exec pid 3205935)
[pool] 2026-12-12 20:36:13 A40-d24b-joint9_e30-batt-s1: started on GPU 3 (attempt 1, exec pid 3206952)
[pool] 2026-12-12 20:38:12 A40-d24b-joint9_e30-batt-s2: started on GPU 2 (attempt 1, exec pid 3207999)
[pool] 2026-12-12 20:38:52 A40-v24fb-swapT_g400_s18-e10-swapT-s0: started on GPU 7 (attempt 1, exec pid 3208285)
[pool] 2026-12-12 20:40:11 A40-v24fb-swapT_g400_s18-e10-swapT-s1: started on GPU 5 (attempt 1, exec pid 3208997)
[pool] 2026-12-12 21:08:46 A40-v24fb-swapT_g400_s18-e10-swapT-s2: started on GPU 7 (attempt 1, exec pid 3226289)
[pool] 2026-12-12 21:10:45 A40-v24fb-swapT_g400_s18-e10-swapT-s3: started on GPU 5 (attempt 1, exec pid 3227459)
[pool] 2026-12-12 21:23:22 A40-v24fb-swapT_g400_s18-e10-swapT-s4: started on GPU 2 (attempt 1, exec pid 3235355)
[pool] 2026-12-12 21:27:22 A40-v24fb-swapT_g400_s18-e10-swapT-s5: started on GPU 3 (attempt 1, exec pid 3237703)
[pool] 2026-12-12 21:39:23 A40-v24fb-swapT_g400_s18-e10-swapT-s6: started on GPU 7 (attempt 1, exec pid 3245114)
[pool] 2026-12-12 21:40:43 A40-v24fb-swapT_g400_s18-e10-swapT-s7: started on GPU 5 (attempt 1, exec pid 3245759)
[pool] 2026-12-12 21:54:09 A40-v24fb-swapT_g400_s18-e10-swapT-s8: started on GPU 2 (attempt 1, exec pid 3255523)
[pool] 2026-12-12 21:58:09 A40-v24fb-swapT_g400_s18-e10-swapT-s9: started on GPU 3 (attempt 1, exec pid 3257645)
[pool] 2026-12-12 22:10:51 A40-v24fb-swapT_g400_s18-e10-swapT50-s0: started on GPU 7 (attempt 1, exec pid 3265613)
[pool] 2026-12-12 22:11:31 A40-v24fb-swapT_g400_s18-e10-swapT50-s1: started on GPU 5 (attempt 1, exec pid 3266055)
[pool] 2026-12-12 22:24:07 A40-v24fb-swapT_g400_s18-e10-swapT50-s2: started on GPU 2 (attempt 1, exec pid 3274617)
[pool] 2026-12-12 22:28:07 A40-v24fb-swapT_g400_s18-e10-swapT50-s3: started on GPU 3 (attempt 1, exec pid 3276786)
[pool] 2026-12-12 22:52:41 A40-v24fb-swapT_g400_s18-e10-swapT50-s4: started on GPU 7 (attempt 1, exec pid 3291008)
[pool] 2026-12-12 22:53:21 A40-v24fb-swapT_g400_s18-e10-swapT50-s5: started on GPU 5 (attempt 1, exec pid 3291529)
[pool] 2026-12-12 23:05:15 A40-v24fb-swapT_g400_s18-e10-swapT50-s6: started on GPU 2 (attempt 1, exec pid 3297557)
[pool] 2026-12-12 23:09:14 A40-v24fb-swapT_g400_s18-e10-swapT50-s7: started on GPU 3 (attempt 1, exec pid 3299360)
[pool] 2026-12-12 23:34:35 A40-v24fb-swapT_g400_s18-e10-swapT50-s8: started on GPU 7 (attempt 1, exec pid 3314353)
[pool] 2026-12-12 23:35:55 A40-v24fb-swapT_g400_s18-e10-swapT50-s9: started on GPU 5 (attempt 1, exec pid 3314906)
[pool] 2026-12-12 23:46:38 A40-d24b-joint9_e30-batt-s3: started on GPU 2 (attempt 1, exec pid 3320429)
[pool] 2026-12-12 23:49:57 A40-d24b-joint9_e30-batt-s4: started on GPU 3 (attempt 1, exec pid 3323680)
[pool] 2026-12-13 00:16:33 A40-d24b-joint9_e30-batt-s5: started on GPU 5 (attempt 1, exec pid 3336722)
[pool] 2026-12-13 00:32:31 A40-d24b-joint9_e30-batt-s6: started on GPU 3 (attempt 1, exec pid 3344709)
[pool] 2026-12-13 00:41:09 A40-d24b-joint9_e30-batt-s7: started on GPU 2 (attempt 1, exec pid 3348349)
[pool] 2026-12-13 01:04:18 A40-d24b-joint9_e30-batt-s8: started on GPU 5 (attempt 1, exec pid 3359365)
```
## lane cpu log (last 10 lines)
```
```

disk free: 4819G
