# pool5 report 2026-12-07 01:34:38 (GPU18)

```
== pool5 2026-12-07 01:34:38 on GPU18: dispatcher pid 1429 ALIVE (last beat 2026-12-07 01:34:33); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:  11947/46068 MiB,   0% busy  -> A40-v23-joint9-e10-smoke-put
   GPU 1:  11947/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s0
   GPU 2:  11947/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s1
   GPU 3:  11960/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s2
   GPU 4:   5754/46068 MiB,  89% busy  -> A40-c47-gen-ranking-2
   GPU 5:  11947/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s3
   GPU 6:  11947/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s4
   GPU 7:  11947/46068 MiB,   0% busy  -> A40-v24-press_g400-e5-fill-s5
   queue5 lane processes: 
   tasks: 3996 done, 31 running, 1783 pending, 237 on hold

RUNNING
  A40-fetch-rearr_pw_long-e60 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_long_s18-e60 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_long-e60 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-swapT_joint3_ow-e30 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_long-e45 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_long_s18-e45 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_long-e45 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-joint9-e30 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-joint9-e20 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rank_joint4-e30 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rank_joint4-e20 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-ar_joint4-e30 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-joint4_s18-e30 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 1 min ago
  A40-c47-gen-ranking-2 shell       GPU 4  attempt 1  since 12-06 20:19  [pool]    last write 8 min ago
  A40-fetch-press_fast_long-e90 shell       GPU None  attempt 1  since 12-06 21:41  [pool]    last write 3 min ago
  A40-v23-joint9-e10-smoke-put closed_loop GPU 0  attempt 1  since 12-07 01:31  [pool]  0/1 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s0 closed_loop GPU 1  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s1 closed_loop GPU 2  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s2 closed_loop GPU 3  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s3 closed_loop GPU 5  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s4 closed_loop GPU 6  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-v24-press_g400-e5-fill-s5 closed_loop GPU 7  attempt 1  since 12-07 01:31  [pool]  10/10 episodes  ETA ?    last write 3 min ago
  A40-fetch-swapT_joint3_ow-e10 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-swapT_joint3_ow-e20 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_s19-e30 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_s19-e30 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-rearr_pw_h100_s20-e30 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-cover_none-e30 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-fetch-obs_s800_s18-e10 shell       GPU None  attempt 3  since 12-06 12:41  [pool]    last write 1 min ago
  A40-HF-autoprune-loop3 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 51 min ago
  A40-HF-autoprune-loop4 shell       GPU None  attempt 1  since 12-06 12:41  [pool]    last write 51 min ago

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
  A40-v23-joint9-e30-smoke-put closed_loop after A40-fetch-joint9-e30
  A40-v23-joint9-e30-smoke-rank closed_loop after A40-fetch-joint9-e30
  A40-v23-joint9-e30-put-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-put-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swap-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-cover-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-batt-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rearr-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-swapT-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-rank-s0 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s1 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s2 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s3 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s4 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s5 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s6 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s7 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s8 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-rank-s9 closed_loop after A40-v23-joint9-e30-smoke-rank
  A40-v23-joint9-e30-press-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-press-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s0 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s1 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s2 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s3 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s4 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s5 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s6 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s7 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s8 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-v23-joint9-e30-obs-s9 closed_loop after A40-v23-joint9-e30-smoke-put
  A40-V23-C42-verdict shell       after A40-v23-joint9-e30-put-s0, A40-v23-joint9-e30-put-s1, A40-v23-joint9-e30-put-s2, A40-v23-joint9-e30-put-s3, A40-v23-joint9-e30-put-s4, A40-v23-joint9-e30-put-s5, A40-v23-joint9-e30-put-s6, A40-v23-joint9-e30-put-s7, A40-v23-joint9-e30-put-s8, A40-v23-joint9-e30-put-s9, A40-v23-joint9-e30-swap-s0, A40-v23-joint9-e30-swap-s1, A40-v23-joint9-e30-swap-s2, A40-v23-joint9-e30-swap-s3, A40-v23-joint9-e30-swap-s4, A40-v23-joint9-e30-swap-s5, A40-v23-joint9-e30-swap-s6, A40-v23-joint9-e30-swap-s7, A40-v23-joint9-e30-swap-s8, A40-v23-joint9-e30-swap-s9, A40-v23-joint9-e30-cover-s0, A40-v23-joint9-e30-cover-s1, A40-v23-joint9-e30-cover-s2, A40-v23-joint9-e30-cover-s3, A40-v23-joint9-e30-cover-s4, A40-v23-joint9-e30-cover-s5, A40-v23-joint9-e30-cover-s6, A40-v23-joint9-e30-cover-s7, A40-v23-joint9-e30-cover-s8, A40-v23-joint9-e30-cover-s9, A40-v23-joint9-e30-batt-s0, A40-v23-joint9-e30-batt-s1, A40-v23-joint9-e30-batt-s2, A40-v23-joint9-e30-batt-s3, A40-v23-joint9-e30-batt-s4, A40-v23-joint9-e30-batt-s5, A40-v23-joint9-e30-batt-s6, A40-v23-joint9-e30-batt-s7, A40-v23-joint9-e30-batt-s8, A40-v23-joint9-e30-batt-s9, A40-v23-joint9-e30-rearr-s0, A40-v23-joint9-e30-rearr-s1, A40-v23-joint9-e30-rearr-s2, A40-v23-joint9-e30-rearr-s3, A40-v23-joint9-e30-rearr-s4, A40-v23-joint9-e30-rearr-s5, A40-v23-joint9-e30-rearr-s6, A40-v23-joint9-e30-rearr-s7, A40-v23-joint9-e30-rearr-s8, A40-v23-joint9-e30-rearr-s9, A40-v23-joint9-e30-swapT-s0, A40-v23-joint9-e30-swapT-s1, A40-v23-joint9-e30-swapT-s2, A40-v23-joint9-e30-swapT-s3, A40-v23-joint9-e30-swapT-s4, A40-v23-joint9-e30-swapT-s5, A40-v23-joint9-e30-swapT-s6, A40-v23-joint9-e30-swapT-s7, A40-v23-joint9-e30-swapT-s8, A40-v23-joint9-e30-swapT-s9, A40-v23-joint9-e30-rank-s0, A40-v23-joint9-e30-rank-s1, A40-v23-joint9-e30-rank-s2, A40-v23-joint9-e30-rank-s3, A40-v23-joint9-e30-rank-s4, A40-v23-joint9-e30-rank-s5, A40-v23-joint9-e30-rank-s6, A40-v23-joint9-e30-rank-s7, A40-v23-joint9-e30-rank-s8, A40-v23-joint9-e30-rank-s9, A40-v23-joint9-e30-press-s0, A40-v23-joint9-e30-press-s1, A40-v23-joint9-e30-press-s2, A40-v23-joint9-e30-press-s3, A40-v23-joint9-e30-press-s4, A40-v23-joint9-e30-press-s5, A40-v23-joint9-e30-press-s6, A40-v23-joint9-e30-press-s7, A40-v23-joint9-e30-press-s8, A40-v23-joint9-e30-press-s9, A40-v23-joint9-e30-obs-s0, A40-v23-joint9-e30-obs-s1, A40-v23-joint9-e30-obs-s2, A40-v23-joint9-e30-obs-s3, A40-v23-joint9-e30-obs-s4, A40-v23-joint9-e30-obs-s5, A40-v23-joint9-e30-obs-s6, A40-v23-joint9-e30-obs-s7, A40-v23-joint9-e30-obs-s8, A40-v23-joint9-e30-obs-s9
  A40-V23-C42-gate-r2-put shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-put-s0 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s1 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s2 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s3 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s4 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s5 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s6 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s7 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s8 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-joint9-e30-put-s9 closed_loop after A40-V23-C42-gate-r2-put
  A40-v23r2-c42ref-ar2_prop_e30-put-s0 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s1 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s2 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s3 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s4 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s5 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s6 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s7 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s8 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-put-s9 closed_loop after A40-V23-C42-gate-r2-put  [10/10 episodes already done]
  A40-V23-C42-ext-verdict-put shell       after A40-v23r2-joint9-e30-put-s0, A40-v23r2-joint9-e30-put-s1, A40-v23r2-joint9-e30-put-s2, A40-v23r2-joint9-e30-put-s3, A40-v23r2-joint9-e30-put-s4, A40-v23r2-joint9-e30-put-s5, A40-v23r2-joint9-e30-put-s6, A40-v23r2-joint9-e30-put-s7, A40-v23r2-joint9-e30-put-s8, A40-v23r2-joint9-e30-put-s9, A40-v23r2-c42ref-ar2_prop_e30-put-s0, A40-v23r2-c42ref-ar2_prop_e30-put-s1, A40-v23r2-c42ref-ar2_prop_e30-put-s2, A40-v23r2-c42ref-ar2_prop_e30-put-s3, A40-v23r2-c42ref-ar2_prop_e30-put-s4, A40-v23r2-c42ref-ar2_prop_e30-put-s5, A40-v23r2-c42ref-ar2_prop_e30-put-s6, A40-v23r2-c42ref-ar2_prop_e30-put-s7, A40-v23r2-c42ref-ar2_prop_e30-put-s8, A40-v23r2-c42ref-ar2_prop_e30-put-s9
  A40-V23-C42-gate-r2-swap shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-swap-s0 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s1 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s2 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s3 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s4 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s5 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s6 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s7 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s8 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-joint9-e30-swap-s9 closed_loop after A40-V23-C42-gate-r2-swap
  A40-v23r2-c42ref-ar2_prop_e30-swap-s0 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s1 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s2 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s3 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s4 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s5 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s6 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s7 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s8 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-v23r2-c42ref-ar2_prop_e30-swap-s9 closed_loop after A40-V23-C42-gate-r2-swap  [10/10 episodes already done]
  A40-V23-C42-ext-verdict-swap shell       after A40-v23r2-joint9-e30-swap-s0, A40-v23r2-joint9-e30-swap-s1, A40-v23r2-joint9-e30-swap-s2, A40-v23r2-joint9-e30-swap-s3, A40-v23r2-joint9-e30-swap-s4, A40-v23r2-joint9-e30-swap-s5, A40-v23r2-joint9-e30-swap-s6, A40-v23r2-joint9-e30-swap-s7, A40-v23r2-joint9-e30-swap-s8, A40-v23r2-joint9-e30-swap-s9, A40-v23r2-c42ref-ar2_prop_e30-swap-s0, A40-v23r2-c42ref-ar2_prop_e30-swap-s1, A40-v23r2-c42ref-ar2_prop_e30-swap-s2, A40-v23r2-c42ref-ar2_prop_e30-swap-s3, A40-v23r2-c42ref-ar2_prop_e30-swap-s4, A40-v23r2-c42ref-ar2_prop_e30-swap-s5, A40-v23r2-c42ref-ar2_prop_e30-swap-s6, A40-v23r2-c42ref-ar2_prop_e30-swap-s7, A40-v23r2-c42ref-ar2_prop_e30-swap-s8, A40-v23r2-c42ref-ar2_prop_e30-swap-s9
  A40-V23-C42-gate-r2-cover shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-cover-s0 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s1 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s2 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s3 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s4 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s5 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s6 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s7 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s8 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-joint9-e30-cover-s9 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s0 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s1 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s2 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s3 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s4 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s5 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s6 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s7 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s8 closed_loop after A40-V23-C42-gate-r2-cover
  A40-v23r2-c42ref-cover_arprop_e30-cover-s9 closed_loop after A40-V23-C42-gate-r2-cover
  A40-V23-C42-ext-verdict-cover shell       after A40-v23r2-joint9-e30-cover-s0, A40-v23r2-joint9-e30-cover-s1, A40-v23r2-joint9-e30-cover-s2, A40-v23r2-joint9-e30-cover-s3, A40-v23r2-joint9-e30-cover-s4, A40-v23r2-joint9-e30-cover-s5, A40-v23r2-joint9-e30-cover-s6, A40-v23r2-joint9-e30-cover-s7, A40-v23r2-joint9-e30-cover-s8, A40-v23r2-joint9-e30-cover-s9, A40-v23r2-c42ref-cover_arprop_e30-cover-s0, A40-v23r2-c42ref-cover_arprop_e30-cover-s1, A40-v23r2-c42ref-cover_arprop_e30-cover-s2, A40-v23r2-c42ref-cover_arprop_e30-cover-s3, A40-v23r2-c42ref-cover_arprop_e30-cover-s4, A40-v23r2-c42ref-cover_arprop_e30-cover-s5, A40-v23r2-c42ref-cover_arprop_e30-cover-s6, A40-v23r2-c42ref-cover_arprop_e30-cover-s7, A40-v23r2-c42ref-cover_arprop_e30-cover-s8, A40-v23r2-c42ref-cover_arprop_e30-cover-s9
  A40-V23-C42-gate-r2-batt shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-batt-s0 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s1 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s2 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s3 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s4 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s5 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s6 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s7 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s8 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-joint9-e30-batt-s9 closed_loop after A40-V23-C42-gate-r2-batt
  A40-v23r2-c42ref-battery_arprop_e30-batt-s0 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s1 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s2 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s3 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s4 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s5 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s6 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s7 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s8 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-v23r2-c42ref-battery_arprop_e30-batt-s9 closed_loop after A40-V23-C42-gate-r2-batt  [10/10 episodes already done]
  A40-V23-C42-ext-verdict-batt shell       after A40-v23r2-joint9-e30-batt-s0, A40-v23r2-joint9-e30-batt-s1, A40-v23r2-joint9-e30-batt-s2, A40-v23r2-joint9-e30-batt-s3, A40-v23r2-joint9-e30-batt-s4, A40-v23r2-joint9-e30-batt-s5, A40-v23r2-joint9-e30-batt-s6, A40-v23r2-joint9-e30-batt-s7, A40-v23r2-joint9-e30-batt-s8, A40-v23r2-joint9-e30-batt-s9, A40-v23r2-c42ref-battery_arprop_e30-batt-s0, A40-v23r2-c42ref-battery_arprop_e30-batt-s1, A40-v23r2-c42ref-battery_arprop_e30-batt-s2, A40-v23r2-c42ref-battery_arprop_e30-batt-s3, A40-v23r2-c42ref-battery_arprop_e30-batt-s4, A40-v23r2-c42ref-battery_arprop_e30-batt-s5, A40-v23r2-c42ref-battery_arprop_e30-batt-s6, A40-v23r2-c42ref-battery_arprop_e30-batt-s7, A40-v23r2-c42ref-battery_arprop_e30-batt-s8, A40-v23r2-c42ref-battery_arprop_e30-batt-s9
  A40-V23-C42-gate-r2-rearr shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-rearr-s0 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s1 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s2 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s3 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s4 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s5 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s6 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s7 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s8 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-joint9-e30-rearr-s9 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s0 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s1 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s2 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s3 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s4 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s5 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s6 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s7 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s8 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-v23r2-c42ref-rearr_joint3_e30-rearr-s9 closed_loop after A40-V23-C42-gate-r2-rearr
  A40-V23-C42-ext-verdict-rearr shell       after A40-v23r2-joint9-e30-rearr-s0, A40-v23r2-joint9-e30-rearr-s1, A40-v23r2-joint9-e30-rearr-s2, A40-v23r2-joint9-e30-rearr-s3, A40-v23r2-joint9-e30-rearr-s4, A40-v23r2-joint9-e30-rearr-s5, A40-v23r2-joint9-e30-rearr-s6, A40-v23r2-joint9-e30-rearr-s7, A40-v23r2-joint9-e30-rearr-s8, A40-v23r2-joint9-e30-rearr-s9, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s0, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s1, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s2, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s3, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s4, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s5, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s6, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s7, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s8, A40-v23r2-c42ref-rearr_joint3_e30-rearr-s9
  A40-V23-C42-gate-r2-swapT shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-swapT-s0 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s1 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s2 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s3 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s4 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s5 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s6 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s7 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s8 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-joint9-e30-swapT-s9 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s0 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s1 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s2 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s3 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s4 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s5 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s6 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s7 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s8 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-v23r2-c42ref-swapT_joint3_e30-swapT-s9 closed_loop after A40-V23-C42-gate-r2-swapT
  A40-V23-C42-ext-verdict-swapT shell       after A40-v23r2-joint9-e30-swapT-s0, A40-v23r2-joint9-e30-swapT-s1, A40-v23r2-joint9-e30-swapT-s2, A40-v23r2-joint9-e30-swapT-s3, A40-v23r2-joint9-e30-swapT-s4, A40-v23r2-joint9-e30-swapT-s5, A40-v23r2-joint9-e30-swapT-s6, A40-v23r2-joint9-e30-swapT-s7, A40-v23r2-joint9-e30-swapT-s8, A40-v23r2-joint9-e30-swapT-s9, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s0, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s1, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s2, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s3, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s4, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s5, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s6, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s7, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s8, A40-v23r2-c42ref-swapT_joint3_e30-swapT-s9
  A40-V23-C42-gate-r2-rank shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-rank-s0 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s1 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s2 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s3 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s4 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s5 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s6 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s7 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s8 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-joint9-e30-rank-s9 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s0 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s1 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s2 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s3 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s4 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s5 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s6 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s7 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s8 closed_loop after A40-V23-C42-gate-r2-rank
  A40-v23r2-c42ref-ranking_v3a_e30-rank-s9 closed_loop after A40-V23-C42-gate-r2-rank
  A40-V23-C42-ext-verdict-rank shell       after A40-v23r2-joint9-e30-rank-s0, A40-v23r2-joint9-e30-rank-s1, A40-v23r2-joint9-e30-rank-s2, A40-v23r2-joint9-e30-rank-s3, A40-v23r2-joint9-e30-rank-s4, A40-v23r2-joint9-e30-rank-s5, A40-v23r2-joint9-e30-rank-s6, A40-v23r2-joint9-e30-rank-s7, A40-v23r2-joint9-e30-rank-s8, A40-v23r2-joint9-e30-rank-s9, A40-v23r2-c42ref-ranking_v3a_e30-rank-s0, A40-v23r2-c42ref-ranking_v3a_e30-rank-s1, A40-v23r2-c42ref-ranking_v3a_e30-rank-s2, A40-v23r2-c42ref-ranking_v3a_e30-rank-s3, A40-v23r2-c42ref-ranking_v3a_e30-rank-s4, A40-v23r2-c42ref-ranking_v3a_e30-rank-s5, A40-v23r2-c42ref-ranking_v3a_e30-rank-s6, A40-v23r2-c42ref-ranking_v3a_e30-rank-s7, A40-v23r2-c42ref-ranking_v3a_e30-rank-s8, A40-v23r2-c42ref-ranking_v3a_e30-rank-s9
  A40-V23-C42-gate-r2-press shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-press-s0 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s1 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s2 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s3 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s4 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s5 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s6 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s7 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s8 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-joint9-e30-press-s9 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s0 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s1 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s2 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s3 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s4 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s5 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s6 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s7 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s8 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-v23r2-c42ref-press_fast_e30-press-s9 closed_loop after A40-V23-C42-gate-r2-press  [10/10 episodes already done]
  A40-V23-C42-ext-verdict-press shell       after A40-v23r2-joint9-e30-press-s0, A40-v23r2-joint9-e30-press-s1, A40-v23r2-joint9-e30-press-s2, A40-v23r2-joint9-e30-press-s3, A40-v23r2-joint9-e30-press-s4, A40-v23r2-joint9-e30-press-s5, A40-v23r2-joint9-e30-press-s6, A40-v23r2-joint9-e30-press-s7, A40-v23r2-joint9-e30-press-s8, A40-v23r2-joint9-e30-press-s9, A40-v23r2-c42ref-press_fast_e30-press-s0, A40-v23r2-c42ref-press_fast_e30-press-s1, A40-v23r2-c42ref-press_fast_e30-press-s2, A40-v23r2-c42ref-press_fast_e30-press-s3, A40-v23r2-c42ref-press_fast_e30-press-s4, A40-v23r2-c42ref-press_fast_e30-press-s5, A40-v23r2-c42ref-press_fast_e30-press-s6, A40-v23r2-c42ref-press_fast_e30-press-s7, A40-v23r2-c42ref-press_fast_e30-press-s8, A40-v23r2-c42ref-press_fast_e30-press-s9
  A40-V23-C42-gate-r2-obs shell       after A40-V23-C42-verdict
  A40-v23r2-joint9-e30-obs-s0 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s1 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s2 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s3 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s4 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s5 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s6 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s7 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s8 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-joint9-e30-obs-s9 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s0 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s1 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s2 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s3 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s4 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s5 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s6 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s7 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s8 closed_loop after A40-V23-C42-gate-r2-obs
  A40-v23r2-c42ref-obs_arprop_e30-obs-s9 closed_loop after A40-V23-C42-gate-r2-obs
  A40-V23-C42-ext-verdict-obs shell       after A40-v23r2-joint9-e30-obs-s0, A40-v23r2-joint9-e30-obs-s1, A40-v23r2-joint9-e30-obs-s2, A40-v23r2-joint9-e30-obs-s3, A40-v23r2-joint9-e30-obs-s4, A40-v23r2-joint9-e30-obs-s5, A40-v23r2-joint9-e30-obs-s6, A40-v23r2-joint9-e30-obs-s7, A40-v23r2-joint9-e30-obs-s8, A40-v23r2-joint9-e30-obs-s9, A40-v23r2-c42ref-obs_arprop_e30-obs-s0, A40-v23r2-c42ref-obs_arprop_e30-obs-s1, A40-v23r2-c42ref-obs_arprop_e30-obs-s2, A40-v23r2-c42ref-obs_arprop_e30-obs-s3, A40-v23r2-c42ref-obs_arprop_e30-obs-s4, A40-v23r2-c42ref-obs_arprop_e30-obs-s5, A40-v23r2-c42ref-obs_arprop_e30-obs-s6, A40-v23r2-c42ref-obs_arprop_e30-obs-s7, A40-v23r2-c42ref-obs_arprop_e30-obs-s8, A40-v23r2-c42ref-obs_arprop_e30-obs-s9
  A40-v23-joint9-e20-smoke-put closed_loop after A40-fetch-joint9-e20
  A40-v23-joint9-e20-put-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-put-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swap-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-cover-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-batt-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-V23-C42-alarm-e20 shell       after A40-v23-joint9-e20-put-s0, A40-v23-joint9-e20-put-s1, A40-v23-joint9-e20-put-s2, A40-v23-joint9-e20-put-s3, A40-v23-joint9-e20-put-s4, A40-v23-joint9-e20-put-s5, A40-v23-joint9-e20-put-s6, A40-v23-joint9-e20-put-s7, A40-v23-joint9-e20-put-s8, A40-v23-joint9-e20-put-s9, A40-v23-joint9-e20-swap-s0, A40-v23-joint9-e20-swap-s1, A40-v23-joint9-e20-swap-s2, A40-v23-joint9-e20-swap-s3, A40-v23-joint9-e20-swap-s4, A40-v23-joint9-e20-swap-s5, A40-v23-joint9-e20-swap-s6, A40-v23-joint9-e20-swap-s7, A40-v23-joint9-e20-swap-s8, A40-v23-joint9-e20-swap-s9, A40-v23-joint9-e20-cover-s0, A40-v23-joint9-e20-cover-s1, A40-v23-joint9-e20-cover-s2, A40-v23-joint9-e20-cover-s3, A40-v23-joint9-e20-cover-s4, A40-v23-joint9-e20-cover-s5, A40-v23-joint9-e20-cover-s6, A40-v23-joint9-e20-cover-s7, A40-v23-joint9-e20-cover-s8, A40-v23-joint9-e20-cover-s9, A40-v23-joint9-e20-batt-s0, A40-v23-joint9-e20-batt-s1, A40-v23-joint9-e20-batt-s2, A40-v23-joint9-e20-batt-s3, A40-v23-joint9-e20-batt-s4, A40-v23-joint9-e20-batt-s5, A40-v23-joint9-e20-batt-s6, A40-v23-joint9-e20-batt-s7, A40-v23-joint9-e20-batt-s8, A40-v23-joint9-e20-batt-s9
  A40-v23-rank_joint4-e30-smoke closed_loop after A40-fetch-rank_joint4-e30
  A40-v23-rank_joint4-e30-rank-s0 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s1 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s2 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s3 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s4 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s5 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s6 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s7 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s8 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rank-s9 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s0 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s1 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s2 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s3 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s4 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s5 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s6 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s7 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s8 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-rearr-s9 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s0 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s1 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s2 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s3 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s4 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s5 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s6 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s7 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s8 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-put-s9 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s0 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s1 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s2 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s3 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s4 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s5 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s6 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s7 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s8 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-v23-rank_joint4-e30-swap-s9 closed_loop after A40-v23-rank_joint4-e30-smoke
  A40-V23-C46-verdict shell       after A40-v23-rank_joint4-e30-rank-s0, A40-v23-rank_joint4-e30-rank-s1, A40-v23-rank_joint4-e30-rank-s2, A40-v23-rank_joint4-e30-rank-s3, A40-v23-rank_joint4-e30-rank-s4, A40-v23-rank_joint4-e30-rank-s5, A40-v23-rank_joint4-e30-rank-s6, A40-v23-rank_joint4-e30-rank-s7, A40-v23-rank_joint4-e30-rank-s8, A40-v23-rank_joint4-e30-rank-s9, A40-v23-rank_joint4-e30-rearr-s0, A40-v23-rank_joint4-e30-rearr-s1, A40-v23-rank_joint4-e30-rearr-s2, A40-v23-rank_joint4-e30-rearr-s3, A40-v23-rank_joint4-e30-rearr-s4, A40-v23-rank_joint4-e30-rearr-s5, A40-v23-rank_joint4-e30-rearr-s6, A40-v23-rank_joint4-e30-rearr-s7, A40-v23-rank_joint4-e30-rearr-s8, A40-v23-rank_joint4-e30-rearr-s9, A40-v23-rank_joint4-e30-put-s0, A40-v23-rank_joint4-e30-put-s1, A40-v23-rank_joint4-e30-put-s2, A40-v23-rank_joint4-e30-put-s3, A40-v23-rank_joint4-e30-put-s4, A40-v23-rank_joint4-e30-put-s5, A40-v23-rank_joint4-e30-put-s6, A40-v23-rank_joint4-e30-put-s7, A40-v23-rank_joint4-e30-put-s8, A40-v23-rank_joint4-e30-put-s9, A40-v23-rank_joint4-e30-swap-s0, A40-v23-rank_joint4-e30-swap-s1, A40-v23-rank_joint4-e30-swap-s2, A40-v23-rank_joint4-e30-swap-s3, A40-v23-rank_joint4-e30-swap-s4, A40-v23-rank_joint4-e30-swap-s5, A40-v23-rank_joint4-e30-swap-s6, A40-v23-rank_joint4-e30-swap-s7, A40-v23-rank_joint4-e30-swap-s8, A40-v23-rank_joint4-e30-swap-s9
  A40-V23-C46-gate-r2-rank shell       after A40-V23-C46-verdict
  A40-v23r2-rank_joint4-e30-rank-s0 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s1 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s2 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s3 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s4 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s5 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s6 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s7 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s8 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-rank_joint4-e30-rank-s9 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s0 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s1 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s2 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s3 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s4 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s5 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s6 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s7 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s8 closed_loop after A40-V23-C46-gate-r2-rank
  A40-v23r2-c46ref-ranking_v3a_e30-rank-s9 closed_loop after A40-V23-C46-gate-r2-rank
  A40-V23-C46-ext-verdict-rank shell       after A40-v23r2-rank_joint4-e30-rank-s0, A40-v23r2-rank_joint4-e30-rank-s1, A40-v23r2-rank_joint4-e30-rank-s2, A40-v23r2-rank_joint4-e30-rank-s3, A40-v23r2-rank_joint4-e30-rank-s4, A40-v23r2-rank_joint4-e30-rank-s5, A40-v23r2-rank_joint4-e30-rank-s6, A40-v23r2-rank_joint4-e30-rank-s7, A40-v23r2-rank_joint4-e30-rank-s8, A40-v23r2-rank_joint4-e30-rank-s9, A40-v23r2-c46ref-ranking_v3a_e30-rank-s0, A40-v23r2-c46ref-ranking_v3a_e30-rank-s1, A40-v23r2-c46ref-ranking_v3a_e30-rank-s2, A40-v23r2-c46ref-ranking_v3a_e30-rank-s3, A40-v23r2-c46ref-ranking_v3a_e30-rank-s4, A40-v23r2-c46ref-ranking_v3a_e30-rank-s5, A40-v23r2-c46ref-ranking_v3a_e30-rank-s6, A40-v23r2-c46ref-ranking_v3a_e30-rank-s7, A40-v23r2-c46ref-ranking_v3a_e30-rank-s8, A40-v23r2-c46ref-ranking_v3a_e30-rank-s9
  A40-V23-C46-gate-r2-rearr shell       after A40-V23-C46-verdict
  A40-v23r2-rank_joint4-e30-rearr-s0 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s1 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s2 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s3 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s4 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s5 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s6 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s7 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s8 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-rank_joint4-e30-rearr-s9 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s0 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s1 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s2 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s3 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s4 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s5 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s6 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s7 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s8 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-v23r2-c46ref-rearr_joint3_e30-rearr-s9 closed_loop after A40-V23-C46-gate-r2-rearr
  A40-V23-C46-ext-verdict-rearr shell       after A40-v23r2-rank_joint4-e30-rearr-s0, A40-v23r2-rank_joint4-e30-rearr-s1, A40-v23r2-rank_joint4-e30-rearr-s2, A40-v23r2-rank_joint4-e30-rearr-s3, A40-v23r2-rank_joint4-e30-rearr-s4, A40-v23r2-rank_joint4-e30-rearr-s5, A40-v23r2-rank_joint4-e30-rearr-s6, A40-v23r2-rank_joint4-e30-rearr-s7, A40-v23r2-rank_joint4-e30-rearr-s8, A40-v23r2-rank_joint4-e30-rearr-s9, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s0, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s1, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s2, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s3, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s4, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s5, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s6, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s7, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s8, A40-v23r2-c46ref-rearr_joint3_e30-rearr-s9
  A40-V23-C46-gate-r2-put shell       after A40-V23-C46-verdict
  A40-v23r2-rank_joint4-e30-put-s0 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s1 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s2 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s3 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s4 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s5 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s6 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s7 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s8 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-rank_joint4-e30-put-s9 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s0 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s1 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s2 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s3 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s4 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s5 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s6 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s7 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s8 closed_loop after A40-V23-C46-gate-r2-put
  A40-v23r2-c46ref-rearr_joint3_e30-put-s9 closed_loop after A40-V23-C46-gate-r2-put
  A40-V23-C46-ext-verdict-put shell       after A40-v23r2-rank_joint4-e30-put-s0, A40-v23r2-rank_joint4-e30-put-s1, A40-v23r2-rank_joint4-e30-put-s2, A40-v23r2-rank_joint4-e30-put-s3, A40-v23r2-rank_joint4-e30-put-s4, A40-v23r2-rank_joint4-e30-put-s5, A40-v23r2-rank_joint4-e30-put-s6, A40-v23r2-rank_joint4-e30-put-s7, A40-v23r2-rank_joint4-e30-put-s8, A40-v23r2-rank_joint4-e30-put-s9, A40-v23r2-c46ref-rearr_joint3_e30-put-s0, A40-v23r2-c46ref-rearr_joint3_e30-put-s1, A40-v23r2-c46ref-rearr_joint3_e30-put-s2, A40-v23r2-c46ref-rearr_joint3_e30-put-s3, A40-v23r2-c46ref-rearr_joint3_e30-put-s4, A40-v23r2-c46ref-rearr_joint3_e30-put-s5, A40-v23r2-c46ref-rearr_joint3_e30-put-s6, A40-v23r2-c46ref-rearr_joint3_e30-put-s7, A40-v23r2-c46ref-rearr_joint3_e30-put-s8, A40-v23r2-c46ref-rearr_joint3_e30-put-s9
  A40-V23-C46-gate-r2-swap shell       after A40-V23-C46-verdict
  A40-v23r2-rank_joint4-e30-swap-s0 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s1 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s2 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s3 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s4 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s5 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s6 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s7 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s8 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-rank_joint4-e30-swap-s9 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s0 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s1 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s2 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s3 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s4 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s5 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s6 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s7 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s8 closed_loop after A40-V23-C46-gate-r2-swap
  A40-v23r2-c46ref-rearr_joint3_e30-swap-s9 closed_loop after A40-V23-C46-gate-r2-swap
  A40-V23-C46-ext-verdict-swap shell       after A40-v23r2-rank_joint4-e30-swap-s0, A40-v23r2-rank_joint4-e30-swap-s1, A40-v23r2-rank_joint4-e30-swap-s2, A40-v23r2-rank_joint4-e30-swap-s3, A40-v23r2-rank_joint4-e30-swap-s4, A40-v23r2-rank_joint4-e30-swap-s5, A40-v23r2-rank_joint4-e30-swap-s6, A40-v23r2-rank_joint4-e30-swap-s7, A40-v23r2-rank_joint4-e30-swap-s8, A40-v23r2-rank_joint4-e30-swap-s9, A40-v23r2-c46ref-rearr_joint3_e30-swap-s0, A40-v23r2-c46ref-rearr_joint3_e30-swap-s1, A40-v23r2-c46ref-rearr_joint3_e30-swap-s2, A40-v23r2-c46ref-rearr_joint3_e30-swap-s3, A40-v23r2-c46ref-rearr_joint3_e30-swap-s4, A40-v23r2-c46ref-rearr_joint3_e30-swap-s5, A40-v23r2-c46ref-rearr_joint3_e30-swap-s6, A40-v23r2-c46ref-rearr_joint3_e30-swap-s7, A40-v23r2-c46ref-rearr_joint3_e30-swap-s8, A40-v23r2-c46ref-rearr_joint3_e30-swap-s9
  A40-v23-ar_joint4-e30-smoke closed_loop after A40-fetch-ar_joint4-e30
  A40-v23-ar_joint4-e30-rearr-s0 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s1 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s2 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s3 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s4 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s5 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s6 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s7 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s8 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-rearr-s9 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s0 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s1 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s2 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s3 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s4 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s5 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s6 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s7 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s8 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swapT-s9 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s0 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s1 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s2 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s3 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s4 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s5 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s6 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s7 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s8 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-swap-s9 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s0 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s1 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s2 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s3 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s4 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s5 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s6 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s7 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s8 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-v23-ar_joint4-e30-put-s9 closed_loop after A40-v23-ar_joint4-e30-smoke
  A40-V23-C44-verdict shell       after A40-v23-ar_joint4-e30-rearr-s0, A40-v23-ar_joint4-e30-rearr-s1, A40-v23-ar_joint4-e30-rearr-s2, A40-v23-ar_joint4-e30-rearr-s3, A40-v23-ar_joint4-e30-rearr-s4, A40-v23-ar_joint4-e30-rearr-s5, A40-v23-ar_joint4-e30-rearr-s6, A40-v23-ar_joint4-e30-rearr-s7, A40-v23-ar_joint4-e30-rearr-s8, A40-v23-ar_joint4-e30-rearr-s9, A40-v23-ar_joint4-e30-swapT-s0, A40-v23-ar_joint4-e30-swapT-s1, A40-v23-ar_joint4-e30-swapT-s2, A40-v23-ar_joint4-e30-swapT-s3, A40-v23-ar_joint4-e30-swapT-s4, A40-v23-ar_joint4-e30-swapT-s5, A40-v23-ar_joint4-e30-swapT-s6, A40-v23-ar_joint4-e30-swapT-s7, A40-v23-ar_joint4-e30-swapT-s8, A40-v23-ar_joint4-e30-swapT-s9, A40-v23-ar_joint4-e30-swap-s0, A40-v23-ar_joint4-e30-swap-s1, A40-v23-ar_joint4-e30-swap-s2, A40-v23-ar_joint4-e30-swap-s3, A40-v23-ar_joint4-e30-swap-s4, A40-v23-ar_joint4-e30-swap-s5, A40-v23-ar_joint4-e30-swap-s6, A40-v23-ar_joint4-e30-swap-s7, A40-v23-ar_joint4-e30-swap-s8, A40-v23-ar_joint4-e30-swap-s9, A40-v23-ar_joint4-e30-put-s0, A40-v23-ar_joint4-e30-put-s1, A40-v23-ar_joint4-e30-put-s2, A40-v23-ar_joint4-e30-put-s3, A40-v23-ar_joint4-e30-put-s4, A40-v23-ar_joint4-e30-put-s5, A40-v23-ar_joint4-e30-put-s6, A40-v23-ar_joint4-e30-put-s7, A40-v23-ar_joint4-e30-put-s8, A40-v23-ar_joint4-e30-put-s9
  A40-V23-C44-gate-r2-rearr shell       after A40-V23-C44-verdict
  A40-v23r2-ar_joint4-e30-rearr-s0 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s1 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s2 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s3 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s4 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s5 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s6 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s7 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s8 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-ar_joint4-e30-rearr-s9 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s0 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s1 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s2 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s3 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s4 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s5 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s6 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s7 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s8 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-v23r2-c44ref-joint4_e30-rearr-s9 closed_loop after A40-V23-C44-gate-r2-rearr
  A40-V23-C44-ext-verdict-rearr shell       after A40-v23r2-ar_joint4-e30-rearr-s0, A40-v23r2-ar_joint4-e30-rearr-s1, A40-v23r2-ar_joint4-e30-rearr-s2, A40-v23r2-ar_joint4-e30-rearr-s3, A40-v23r2-ar_joint4-e30-rearr-s4, A40-v23r2-ar_joint4-e30-rearr-s5, A40-v23r2-ar_joint4-e30-rearr-s6, A40-v23r2-ar_joint4-e30-rearr-s7, A40-v23r2-ar_joint4-e30-rearr-s8, A40-v23r2-ar_joint4-e30-rearr-s9, A40-v23r2-c44ref-joint4_e30-rearr-s0, A40-v23r2-c44ref-joint4_e30-rearr-s1, A40-v23r2-c44ref-joint4_e30-rearr-s2, A40-v23r2-c44ref-joint4_e30-rearr-s3, A40-v23r2-c44ref-joint4_e30-rearr-s4, A40-v23r2-c44ref-joint4_e30-rearr-s5, A40-v23r2-c44ref-joint4_e30-rearr-s6, A40-v23r2-c44ref-joint4_e30-rearr-s7, A40-v23r2-c44ref-joint4_e30-rearr-s8, A40-v23r2-c44ref-joint4_e30-rearr-s9
  A40-V23-C44-gate-r2-swapT shell       after A40-V23-C44-verdict
  A40-v23r2-ar_joint4-e30-swapT-s0 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s1 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s2 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s3 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s4 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s5 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s6 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s7 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s8 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-ar_joint4-e30-swapT-s9 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s0 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s1 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s2 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s3 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s4 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s5 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s6 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s7 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s8 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-v23r2-c44ref-joint4_e30-swapT-s9 closed_loop after A40-V23-C44-gate-r2-swapT
  A40-V23-C44-ext-verdict-swapT shell       after A40-v23r2-ar_joint4-e30-swapT-s0, A40-v23r2-ar_joint4-e30-swapT-s1, A40-v23r2-ar_joint4-e30-swapT-s2, A40-v23r2-ar_joint4-e30-swapT-s3, A40-v23r2-ar_joint4-e30-swapT-s4, A40-v23r2-ar_joint4-e30-swapT-s5, A40-v23r2-ar_joint4-e30-swapT-s6, A40-v23r2-ar_joint4-e30-swapT-s7, A40-v23r2-ar_joint4-e30-swapT-s8, A40-v23r2-ar_joint4-e30-swapT-s9, A40-v23r2-c44ref-joint4_e30-swapT-s0, A40-v23r2-c44ref-joint4_e30-swapT-s1, A40-v23r2-c44ref-joint4_e30-swapT-s2, A40-v23r2-c44ref-joint4_e30-swapT-s3, A40-v23r2-c44ref-joint4_e30-swapT-s4, A40-v23r2-c44ref-joint4_e30-swapT-s5, A40-v23r2-c44ref-joint4_e30-swapT-s6, A40-v23r2-c44ref-joint4_e30-swapT-s7, A40-v23r2-c44ref-joint4_e30-swapT-s8, A40-v23r2-c44ref-joint4_e30-swapT-s9
  A40-V23-C44-gate-r2-swap shell       after A40-V23-C44-verdict
  A40-v23r2-ar_joint4-e30-swap-s0 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s1 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s2 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s3 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s4 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s5 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s6 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s7 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s8 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-ar_joint4-e30-swap-s9 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s0 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s1 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s2 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s3 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s4 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s5 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s6 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s7 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s8 closed_loop after A40-V23-C44-gate-r2-swap
  A40-v23r2-c44ref-joint4_e30-swap-s9 closed_loop after A40-V23-C44-gate-r2-swap
  A40-V23-C44-ext-verdict-swap shell       after A40-v23r2-ar_joint4-e30-swap-s0, A40-v23r2-ar_joint4-e30-swap-s1, A40-v23r2-ar_joint4-e30-swap-s2, A40-v23r2-ar_joint4-e30-swap-s3, A40-v23r2-ar_joint4-e30-swap-s4, A40-v23r2-ar_joint4-e30-swap-s5, A40-v23r2-ar_joint4-e30-swap-s6, A40-v23r2-ar_joint4-e30-swap-s7, A40-v23r2-ar_joint4-e30-swap-s8, A40-v23r2-ar_joint4-e30-swap-s9, A40-v23r2-c44ref-joint4_e30-swap-s0, A40-v23r2-c44ref-joint4_e30-swap-s1, A40-v23r2-c44ref-joint4_e30-swap-s2, A40-v23r2-c44ref-joint4_e30-swap-s3, A40-v23r2-c44ref-joint4_e30-swap-s4, A40-v23r2-c44ref-joint4_e30-swap-s5, A40-v23r2-c44ref-joint4_e30-swap-s6, A40-v23r2-c44ref-joint4_e30-swap-s7, A40-v23r2-c44ref-joint4_e30-swap-s8, A40-v23r2-c44ref-joint4_e30-swap-s9
  A40-v23-joint4_s18-e30-smoke closed_loop after A40-fetch-joint4_s18-e30
  A40-v23-joint4_s18-e30-swapT-s0 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s1 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s2 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s3 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s4 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s5 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s6 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s7 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s8 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swapT-s9 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s0 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s1 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s2 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s3 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s4 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s5 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s6 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s7 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s8 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-rearr-s9 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s0 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s1 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s2 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s3 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s4 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s5 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s6 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s7 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s8 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-put-s9 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s0 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s1 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s2 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s3 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s4 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s5 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s6 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s7 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s8 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-v23-joint4_s18-e30-swap-s9 closed_loop after A40-v23-joint4_s18-e30-smoke
  A40-V23-C41-report-s18 shell       after A40-v23-joint4_s18-e30-swapT-s0, A40-v23-joint4_s18-e30-swapT-s1, A40-v23-joint4_s18-e30-swapT-s2, A40-v23-joint4_s18-e30-swapT-s3, A40-v23-joint4_s18-e30-swapT-s4, A40-v23-joint4_s18-e30-swapT-s5, A40-v23-joint4_s18-e30-swapT-s6, A40-v23-joint4_s18-e30-swapT-s7, A40-v23-joint4_s18-e30-swapT-s8, A40-v23-joint4_s18-e30-swapT-s9, A40-v23-joint4_s18-e30-rearr-s0, A40-v23-joint4_s18-e30-rearr-s1, A40-v23-joint4_s18-e30-rearr-s2, A40-v23-joint4_s18-e30-rearr-s3, A40-v23-joint4_s18-e30-rearr-s4, A40-v23-joint4_s18-e30-rearr-s5, A40-v23-joint4_s18-e30-rearr-s6, A40-v23-joint4_s18-e30-rearr-s7, A40-v23-joint4_s18-e30-rearr-s8, A40-v23-joint4_s18-e30-rearr-s9, A40-v23-joint4_s18-e30-put-s0, A40-v23-joint4_s18-e30-put-s1, A40-v23-joint4_s18-e30-put-s2, A40-v23-joint4_s18-e30-put-s3, A40-v23-joint4_s18-e30-put-s4, A40-v23-joint4_s18-e30-put-s5, A40-v23-joint4_s18-e30-put-s6, A40-v23-joint4_s18-e30-put-s7, A40-v23-joint4_s18-e30-put-s8, A40-v23-joint4_s18-e30-put-s9, A40-v23-joint4_s18-e30-swap-s0, A40-v23-joint4_s18-e30-swap-s1, A40-v23-joint4_s18-e30-swap-s2, A40-v23-joint4_s18-e30-swap-s3, A40-v23-joint4_s18-e30-swap-s4, A40-v23-joint4_s18-e30-swap-s5, A40-v23-joint4_s18-e30-swap-s6, A40-v23-joint4_s18-e30-swap-s7, A40-v23-joint4_s18-e30-swap-s8, A40-v23-joint4_s18-e30-swap-s9
  A40-v23-rank_joint4-e20-smoke closed_loop after A40-fetch-rank_joint4-e20
  A40-v23-rank_joint4-e20-rank-s0 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s1 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s2 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s3 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s4 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s5 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s6 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s7 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s8 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rank-s9 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s0 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s1 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s2 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s3 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s4 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s5 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s6 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s7 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s8 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-v23-rank_joint4-e20-rearr-s9 closed_loop after A40-v23-rank_joint4-e20-smoke
  A40-V23-C46-report-e10e20 shell       after A40-v23-rank_joint4-e20-rank-s0, A40-v23-rank_joint4-e20-rank-s1, A40-v23-rank_joint4-e20-rank-s2, A40-v23-rank_joint4-e20-rank-s3, A40-v23-rank_joint4-e20-rank-s4, A40-v23-rank_joint4-e20-rank-s5, A40-v23-rank_joint4-e20-rank-s6, A40-v23-rank_joint4-e20-rank-s7, A40-v23-rank_joint4-e20-rank-s8, A40-v23-rank_joint4-e20-rank-s9, A40-v23-rank_joint4-e20-rearr-s0, A40-v23-rank_joint4-e20-rearr-s1, A40-v23-rank_joint4-e20-rearr-s2, A40-v23-rank_joint4-e20-rearr-s3, A40-v23-rank_joint4-e20-rearr-s4, A40-v23-rank_joint4-e20-rearr-s5, A40-v23-rank_joint4-e20-rearr-s6, A40-v23-rank_joint4-e20-rearr-s7, A40-v23-rank_joint4-e20-rearr-s8, A40-v23-rank_joint4-e20-rearr-s9
  A40-v23-press_fast_long-e90-smoke closed_loop after A40-fetch-press_fast_long-e90
  A40-v23-press_fast_long-e90-press-s0 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s1 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s2 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s3 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s4 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s5 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s6 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s7 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s8 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-v23-press_fast_long-e90-press-s9 closed_loop after A40-v23-press_fast_long-e90-smoke
  A40-V23-C45-verdict shell       after A40-v23-press_fast_long-e90-press-s0, A40-v23-press_fast_long-e90-press-s1, A40-v23-press_fast_long-e90-press-s2, A40-v23-press_fast_long-e90-press-s3, A40-v23-press_fast_long-e90-press-s4, A40-v23-press_fast_long-e90-press-s5, A40-v23-press_fast_long-e90-press-s6, A40-v23-press_fast_long-e90-press-s7, A40-v23-press_fast_long-e90-press-s8, A40-v23-press_fast_long-e90-press-s9
  A40-V23-C45-gate-r2 shell       after A40-V23-C45-verdict
  A40-v23r2-press_fast_long-e90-press-s0 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s1 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s2 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s3 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s4 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s5 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s6 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s7 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s8 closed_loop after A40-V23-C45-gate-r2
  A40-v23r2-press_fast_long-e90-press-s9 closed_loop after A40-V23-C45-gate-r2
  A40-V23-C45-ext-verdict shell       after A40-v23r2-press_fast_long-e90-press-s0, A40-v23r2-press_fast_long-e90-press-s1, A40-v23r2-press_fast_long-e90-press-s2, A40-v23r2-press_fast_long-e90-press-s3, A40-v23r2-press_fast_long-e90-press-s4, A40-v23r2-press_fast_long-e90-press-s5, A40-v23r2-press_fast_long-e90-press-s6, A40-v23r2-press_fast_long-e90-press-s7, A40-v23r2-press_fast_long-e90-press-s8, A40-v23r2-press_fast_long-e90-press-s9
  A40-v23-joint9-e20-rearr-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rearr-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-swapT-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-rank-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-press-s9 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s0 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s1 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s2 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s3 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s4 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s5 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s6 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s7 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s8 closed_loop after A40-v23-joint9-e20-smoke-put
  A40-v23-joint9-e20-obs-s9 closed_loop after A40-v23-joint9-e20-smoke-put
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
  A40-v23-joint9-e10-cover-s0 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s1 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s2 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s3 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s4 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s5 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s6 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s7 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s8 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-cover-s9 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s0 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s1 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s2 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s3 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s4 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s5 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s6 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s7 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s8 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-batt-s9 closed_loop after A40-v23-joint9-e10-smoke-put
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
  A40-v23-joint9-e10-rank-s0 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s1 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s2 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s3 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s4 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s5 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s6 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s7 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s8 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-rank-s9 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s0 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s1 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s2 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s3 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s4 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s5 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s6 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s7 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s8 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-press-s9 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s0 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s1 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s2 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s3 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s4 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s5 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s6 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s7 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s8 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-v23-joint9-e10-obs-s9 closed_loop after A40-v23-joint9-e10-smoke-put
  A40-V24-j9e10-desc-five shell       after A40-v23-joint9-e10-cover-s0, A40-v23-joint9-e10-cover-s1, A40-v23-joint9-e10-cover-s2, A40-v23-joint9-e10-cover-s3, A40-v23-joint9-e10-cover-s4, A40-v23-joint9-e10-cover-s5, A40-v23-joint9-e10-cover-s6, A40-v23-joint9-e10-cover-s7, A40-v23-joint9-e10-cover-s8, A40-v23-joint9-e10-cover-s9, A40-v23-joint9-e10-batt-s0, A40-v23-joint9-e10-batt-s1, A40-v23-joint9-e10-batt-s2, A40-v23-joint9-e10-batt-s3, A40-v23-joint9-e10-batt-s4, A40-v23-joint9-e10-batt-s5, A40-v23-joint9-e10-batt-s6, A40-v23-joint9-e10-batt-s7, A40-v23-joint9-e10-batt-s8, A40-v23-joint9-e10-batt-s9, A40-v23-joint9-e10-obs-s0, A40-v23-joint9-e10-obs-s1, A40-v23-joint9-e10-obs-s2, A40-v23-joint9-e10-obs-s3, A40-v23-joint9-e10-obs-s4, A40-v23-joint9-e10-obs-s5, A40-v23-joint9-e10-obs-s6, A40-v23-joint9-e10-obs-s7, A40-v23-joint9-e10-obs-s8, A40-v23-joint9-e10-obs-s9, A40-v23-joint9-e10-press-s0, A40-v23-joint9-e10-press-s1, A40-v23-joint9-e10-press-s2, A40-v23-joint9-e10-press-s3, A40-v23-joint9-e10-press-s4, A40-v23-joint9-e10-press-s5, A40-v23-joint9-e10-press-s6, A40-v23-joint9-e10-press-s7, A40-v23-joint9-e10-press-s8, A40-v23-joint9-e10-press-s9, A40-v23-joint9-e10-rank-s0, A40-v23-joint9-e10-rank-s1, A40-v23-joint9-e10-rank-s2, A40-v23-joint9-e10-rank-s3, A40-v23-joint9-e10-rank-s4, A40-v23-joint9-e10-rank-s5, A40-v23-joint9-e10-rank-s6, A40-v23-joint9-e10-rank-s7, A40-v23-joint9-e10-rank-s8, A40-v23-joint9-e10-rank-s9
  A40-v24-press_g400-e5-fill-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])  [10/10 episodes already done]
  A40-v24-press_g400-e5-fill-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])  [10/10 episodes already done]
  A40-v24-press_g400-e5-fill-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])  [10/10 episodes already done]
  A40-v24-press_g400-e5-fill-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])  [10/10 episodes already done]
  A40-V24-DESC-c40-e10vse5 shell       after A40-v24-press_g400-e5-fill-s0, A40-v24-press_g400-e5-fill-s1, A40-v24-press_g400-e5-fill-s2, A40-v24-press_g400-e5-fill-s3, A40-v24-press_g400-e5-fill-s4, A40-v24-press_g400-e5-fill-s5, A40-v24-press_g400-e5-fill-s6, A40-v24-press_g400-e5-fill-s7, A40-v24-press_g400-e5-fill-s8, A40-v24-press_g400-e5-fill-s9
  A40-d23-s50-s0     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s1     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s2     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s3     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s4     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s5     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s6     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s7     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s8     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-s50-s9     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x4-s0      closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x4-s1      closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x4-s2      closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x4-s3      closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x4-s4      closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x16-s0     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x16-s1     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x16-s2     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x16-s3     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-x16-s4     closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d23-report     shell       after A40-d23-s50-s0, A40-d23-s50-s1, A40-d23-s50-s2, A40-d23-s50-s3, A40-d23-s50-s4, A40-d23-s50-s5, A40-d23-s50-s6, A40-d23-s50-s7, A40-d23-s50-s8, A40-d23-s50-s9, A40-d23-x4-s0, A40-d23-x4-s1, A40-d23-x4-s2, A40-d23-x4-s3, A40-d23-x4-s4, A40-d23-x16-s0, A40-d23-x16-s1, A40-d23-x16-s2, A40-d23-x16-s3, A40-d23-x16-s4
  A40-d23-gate       shell       after A40-d23-s50-s0, A40-d23-s50-s1, A40-d23-s50-s2, A40-d23-s50-s3, A40-d23-s50-s4, A40-d23-s50-s5, A40-d23-s50-s6, A40-d23-s50-s7, A40-d23-s50-s8, A40-d23-s50-s9
  A40-d23-s50-seed0-s0 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s1 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s2 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s3 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s4 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s5 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s6 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s7 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s8 closed_loop after A40-d23-gate
  A40-d23-s50-seed0-s9 closed_loop after A40-d23-gate
  A40-BANK-seed0-put_back_block shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-BANK-seed0-swap_blocks shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-BANK-seed0-press_button shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-BANK-seed0-blocks_ranking_try shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-BANK-seed0-cover_blocks shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-BANK-seed0-battery_try shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-check43        shell       after A40-BANK-seed0-put_back_block, A40-BANK-seed0-swap_blocks, A40-BANK-seed0-press_button, A40-BANK-seed0-blocks_ranking_try, A40-BANK-seed0-cover_blocks, A40-BANK-seed0-battery_try
  A40-d24-joint4_e30-swapT-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-swapT-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-rearr-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-joint4_e30-put-s0 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s1 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s2 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s3 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s4 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s5 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s6 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s7 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s8 closed_loop after A40-check43
  A40-d24-joint4_e30-put-s9 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s0 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s1 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s2 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s3 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s4 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s5 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s6 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s7 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s8 closed_loop after A40-check43
  A40-d24-joint4_e30-swap-s9 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s0 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s1 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s2 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s3 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s4 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s5 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s6 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s7 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s8 closed_loop after A40-check43
  A40-d24-ranking_v3a_e30-rank-s9 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s0 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s1 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s2 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s3 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s4 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s5 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s6 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s7 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s8 closed_loop after A40-check43
  A40-d24-cover_arprop_e30-cover-s9 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s0 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s1 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s2 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s3 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s4 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s5 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s6 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s7 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s8 closed_loop after A40-check43
  A40-d24-battery_arprop_e30-batt-s9 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s0 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s1 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s2 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s3 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s4 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s5 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s6 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s7 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s8 closed_loop after A40-check43
  A40-d24-battery_clock_e30-batt-s9 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s0 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s1 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s2 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s3 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s4 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s5 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s6 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s7 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s8 closed_loop after A40-check43
  A40-d24-press_g400_e10-press-s9 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s0 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s1 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s2 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s3 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s4 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s5 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s6 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s7 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s8 closed_loop after A40-check43
  A40-d24-press_fast_e30-press-s9 closed_loop after A40-check43
  A40-d24-obs_arprop_e30-obs-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_arprop_e30-obs-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-obs_cf800_e10-obs-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d24-report     shell       after A40-d24-joint4_e30-swapT-s0, A40-d24-joint4_e30-swapT-s1, A40-d24-joint4_e30-swapT-s2, A40-d24-joint4_e30-swapT-s3, A40-d24-joint4_e30-swapT-s4, A40-d24-joint4_e30-swapT-s5, A40-d24-joint4_e30-swapT-s6, A40-d24-joint4_e30-swapT-s7, A40-d24-joint4_e30-swapT-s8, A40-d24-joint4_e30-swapT-s9, A40-d24-joint4_e30-rearr-s0, A40-d24-joint4_e30-rearr-s1, A40-d24-joint4_e30-rearr-s2, A40-d24-joint4_e30-rearr-s3, A40-d24-joint4_e30-rearr-s4, A40-d24-joint4_e30-rearr-s5, A40-d24-joint4_e30-rearr-s6, A40-d24-joint4_e30-rearr-s7, A40-d24-joint4_e30-rearr-s8, A40-d24-joint4_e30-rearr-s9, A40-d24-joint4_e30-put-s0, A40-d24-joint4_e30-put-s1, A40-d24-joint4_e30-put-s2, A40-d24-joint4_e30-put-s3, A40-d24-joint4_e30-put-s4, A40-d24-joint4_e30-put-s5, A40-d24-joint4_e30-put-s6, A40-d24-joint4_e30-put-s7, A40-d24-joint4_e30-put-s8, A40-d24-joint4_e30-put-s9, A40-d24-joint4_e30-swap-s0, A40-d24-joint4_e30-swap-s1, A40-d24-joint4_e30-swap-s2, A40-d24-joint4_e30-swap-s3, A40-d24-joint4_e30-swap-s4, A40-d24-joint4_e30-swap-s5, A40-d24-joint4_e30-swap-s6, A40-d24-joint4_e30-swap-s7, A40-d24-joint4_e30-swap-s8, A40-d24-joint4_e30-swap-s9, A40-d24-ranking_v3a_e30-rank-s0, A40-d24-ranking_v3a_e30-rank-s1, A40-d24-ranking_v3a_e30-rank-s2, A40-d24-ranking_v3a_e30-rank-s3, A40-d24-ranking_v3a_e30-rank-s4, A40-d24-ranking_v3a_e30-rank-s5, A40-d24-ranking_v3a_e30-rank-s6, A40-d24-ranking_v3a_e30-rank-s7, A40-d24-ranking_v3a_e30-rank-s8, A40-d24-ranking_v3a_e30-rank-s9, A40-d24-cover_arprop_e30-cover-s0, A40-d24-cover_arprop_e30-cover-s1, A40-d24-cover_arprop_e30-cover-s2, A40-d24-cover_arprop_e30-cover-s3, A40-d24-cover_arprop_e30-cover-s4, A40-d24-cover_arprop_e30-cover-s5, A40-d24-cover_arprop_e30-cover-s6, A40-d24-cover_arprop_e30-cover-s7, A40-d24-cover_arprop_e30-cover-s8, A40-d24-cover_arprop_e30-cover-s9, A40-d24-battery_arprop_e30-batt-s0, A40-d24-battery_arprop_e30-batt-s1, A40-d24-battery_arprop_e30-batt-s2, A40-d24-battery_arprop_e30-batt-s3, A40-d24-battery_arprop_e30-batt-s4, A40-d24-battery_arprop_e30-batt-s5, A40-d24-battery_arprop_e30-batt-s6, A40-d24-battery_arprop_e30-batt-s7, A40-d24-battery_arprop_e30-batt-s8, A40-d24-battery_arprop_e30-batt-s9, A40-d24-battery_clock_e30-batt-s0, A40-d24-battery_clock_e30-batt-s1, A40-d24-battery_clock_e30-batt-s2, A40-d24-battery_clock_e30-batt-s3, A40-d24-battery_clock_e30-batt-s4, A40-d24-battery_clock_e30-batt-s5, A40-d24-battery_clock_e30-batt-s6, A40-d24-battery_clock_e30-batt-s7, A40-d24-battery_clock_e30-batt-s8, A40-d24-battery_clock_e30-batt-s9, A40-d24-press_g400_e10-press-s0, A40-d24-press_g400_e10-press-s1, A40-d24-press_g400_e10-press-s2, A40-d24-press_g400_e10-press-s3, A40-d24-press_g400_e10-press-s4, A40-d24-press_g400_e10-press-s5, A40-d24-press_g400_e10-press-s6, A40-d24-press_g400_e10-press-s7, A40-d24-press_g400_e10-press-s8, A40-d24-press_g400_e10-press-s9, A40-d24-press_fast_e30-press-s0, A40-d24-press_fast_e30-press-s1, A40-d24-press_fast_e30-press-s2, A40-d24-press_fast_e30-press-s3, A40-d24-press_fast_e30-press-s4, A40-d24-press_fast_e30-press-s5, A40-d24-press_fast_e30-press-s6, A40-d24-press_fast_e30-press-s7, A40-d24-press_fast_e30-press-s8, A40-d24-press_fast_e30-press-s9, A40-d24-obs_arprop_e30-obs-s0, A40-d24-obs_arprop_e30-obs-s1, A40-d24-obs_arprop_e30-obs-s2, A40-d24-obs_arprop_e30-obs-s3, A40-d24-obs_arprop_e30-obs-s4, A40-d24-obs_arprop_e30-obs-s5, A40-d24-obs_arprop_e30-obs-s6, A40-d24-obs_arprop_e30-obs-s7, A40-d24-obs_arprop_e30-obs-s8, A40-d24-obs_arprop_e30-obs-s9, A40-d24-obs_cf800_e10-obs-s0, A40-d24-obs_cf800_e10-obs-s1, A40-d24-obs_cf800_e10-obs-s2, A40-d24-obs_cf800_e10-obs-s3, A40-d24-obs_cf800_e10-obs-s4, A40-d24-obs_cf800_e10-obs-s5, A40-d24-obs_cf800_e10-obs-s6, A40-d24-obs_cf800_e10-obs-s7, A40-d24-obs_cf800_e10-obs-s8, A40-d24-obs_cf800_e10-obs-s9
  A40-d23-seed0-report shell       after A40-d23-s50-seed0-s0, A40-d23-s50-seed0-s1, A40-d23-s50-seed0-s2, A40-d23-s50-seed0-s3, A40-d23-s50-seed0-s4, A40-d23-s50-seed0-s5, A40-d23-s50-seed0-s6, A40-d23-s50-seed0-s7, A40-d23-s50-seed0-s8, A40-d23-s50-seed0-s9, A40-d24-joint4_e30-swapT-s0, A40-d24-joint4_e30-swapT-s1, A40-d24-joint4_e30-swapT-s2, A40-d24-joint4_e30-swapT-s3, A40-d24-joint4_e30-swapT-s4, A40-d24-joint4_e30-swapT-s5, A40-d24-joint4_e30-swapT-s6, A40-d24-joint4_e30-swapT-s7, A40-d24-joint4_e30-swapT-s8, A40-d24-joint4_e30-swapT-s9
  A40-V23-C42-report-e10e20 shell       after A40-v23-joint9-e20-rearr-s0, A40-v23-joint9-e20-rearr-s1, A40-v23-joint9-e20-rearr-s2, A40-v23-joint9-e20-rearr-s3, A40-v23-joint9-e20-rearr-s4, A40-v23-joint9-e20-rearr-s5, A40-v23-joint9-e20-rearr-s6, A40-v23-joint9-e20-rearr-s7, A40-v23-joint9-e20-rearr-s8, A40-v23-joint9-e20-rearr-s9, A40-v23-joint9-e20-swapT-s0, A40-v23-joint9-e20-swapT-s1, A40-v23-joint9-e20-swapT-s2, A40-v23-joint9-e20-swapT-s3, A40-v23-joint9-e20-swapT-s4, A40-v23-joint9-e20-swapT-s5, A40-v23-joint9-e20-swapT-s6, A40-v23-joint9-e20-swapT-s7, A40-v23-joint9-e20-swapT-s8, A40-v23-joint9-e20-swapT-s9, A40-v23-joint9-e20-rank-s0, A40-v23-joint9-e20-rank-s1, A40-v23-joint9-e20-rank-s2, A40-v23-joint9-e20-rank-s3, A40-v23-joint9-e20-rank-s4, A40-v23-joint9-e20-rank-s5, A40-v23-joint9-e20-rank-s6, A40-v23-joint9-e20-rank-s7, A40-v23-joint9-e20-rank-s8, A40-v23-joint9-e20-rank-s9, A40-v23-joint9-e20-press-s0, A40-v23-joint9-e20-press-s1, A40-v23-joint9-e20-press-s2, A40-v23-joint9-e20-press-s3, A40-v23-joint9-e20-press-s4, A40-v23-joint9-e20-press-s5, A40-v23-joint9-e20-press-s6, A40-v23-joint9-e20-press-s7, A40-v23-joint9-e20-press-s8, A40-v23-joint9-e20-press-s9, A40-v23-joint9-e20-obs-s0, A40-v23-joint9-e20-obs-s1, A40-v23-joint9-e20-obs-s2, A40-v23-joint9-e20-obs-s3, A40-v23-joint9-e20-obs-s4, A40-v23-joint9-e20-obs-s5, A40-v23-joint9-e20-obs-s6, A40-v23-joint9-e20-obs-s7, A40-v23-joint9-e20-obs-s8, A40-v23-joint9-e20-obs-s9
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
  A40-v22-rearr_pw_s19-e30-smoke closed_loop after A40-fetch-rearr_pw_s19-e30
  A40-v22-rearr_pw_s19-e30-rearr-s0 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s1 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s2 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s3 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s4 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s5 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s6 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s7 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s8 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
  A40-v22-rearr_pw_s19-e30-rearr-s9 closed_loop after A40-v22-rearr_pw_s19-e30-smoke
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
  A40-V22-DESC-fill_rearr shell       after A40-v22-rearr_pw_s19-e30-rearr-s0, A40-v22-rearr_pw_s19-e30-rearr-s1, A40-v22-rearr_pw_s19-e30-rearr-s2, A40-v22-rearr_pw_s19-e30-rearr-s3, A40-v22-rearr_pw_s19-e30-rearr-s4, A40-v22-rearr_pw_s19-e30-rearr-s5, A40-v22-rearr_pw_s19-e30-rearr-s6, A40-v22-rearr_pw_s19-e30-rearr-s7, A40-v22-rearr_pw_s19-e30-rearr-s8, A40-v22-rearr_pw_s19-e30-rearr-s9, A40-v22-rearr_pw_h100_s19-e30-rearr-s0, A40-v22-rearr_pw_h100_s19-e30-rearr-s1, A40-v22-rearr_pw_h100_s19-e30-rearr-s2, A40-v22-rearr_pw_h100_s19-e30-rearr-s3, A40-v22-rearr_pw_h100_s19-e30-rearr-s4, A40-v22-rearr_pw_h100_s19-e30-rearr-s5, A40-v22-rearr_pw_h100_s19-e30-rearr-s6, A40-v22-rearr_pw_h100_s19-e30-rearr-s7, A40-v22-rearr_pw_h100_s19-e30-rearr-s8, A40-v22-rearr_pw_h100_s19-e30-rearr-s9, A40-v22-rearr_pw_h100_s20-e30-rearr-s0, A40-v22-rearr_pw_h100_s20-e30-rearr-s1, A40-v22-rearr_pw_h100_s20-e30-rearr-s2, A40-v22-rearr_pw_h100_s20-e30-rearr-s3, A40-v22-rearr_pw_h100_s20-e30-rearr-s4, A40-v22-rearr_pw_h100_s20-e30-rearr-s5, A40-v22-rearr_pw_h100_s20-e30-rearr-s6, A40-v22-rearr_pw_h100_s20-e30-rearr-s7, A40-v22-rearr_pw_h100_s20-e30-rearr-s8, A40-v22-rearr_pw_h100_s20-e30-rearr-s9
  A40-covnone30-smoke closed_loop after A40-fetch-cover_none-e30
  A40-covnone30-s0   closed_loop after A40-covnone30-smoke
  A40-covnone30-s1   closed_loop after A40-covnone30-smoke
  A40-covnone30-s2   closed_loop after A40-covnone30-smoke
  A40-covnone30-s3   closed_loop after A40-covnone30-smoke
  A40-covnone30-s4   closed_loop after A40-covnone30-smoke
  A40-covnone30-s5   closed_loop after A40-covnone30-smoke
  A40-covnone30-s6   closed_loop after A40-covnone30-smoke
  A40-covnone30-s7   closed_loop after A40-covnone30-smoke
  A40-covnone30-s8   closed_loop after A40-covnone30-smoke
  A40-covnone30-s9   closed_loop after A40-covnone30-smoke
  A40-COVNONE-report shell       after A40-covnone30-s0, A40-covnone30-s1, A40-covnone30-s2, A40-covnone30-s3, A40-covnone30-s4, A40-covnone30-s5, A40-covnone30-s6, A40-covnone30-s7, A40-covnone30-s8, A40-covnone30-s9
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
  A40-fs-obs_s800_s18-e10-s0 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s1 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s2 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s3 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s4 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s5 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s6 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s7 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s8 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-fs-obs_s800_s18-e10-s9 closed_loop after A40-fetch-obs_s800_s18-e10
  A40-FS-report-obs_s800_s18-e10 shell       after A40-fs-obs_s800_s18-e10-s0, A40-fs-obs_s800_s18-e10-s1, A40-fs-obs_s800_s18-e10-s2, A40-fs-obs_s800_s18-e10-s3, A40-fs-obs_s800_s18-e10-s4, A40-fs-obs_s800_s18-e10-s5, A40-fs-obs_s800_s18-e10-s6, A40-fs-obs_s800_s18-e10-s7, A40-fs-obs_s800_s18-e10-s8, A40-fs-obs_s800_s18-e10-s9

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
  A40-v23-press_g400-e10-press-s0 attempt 2: 3 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s1 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s2 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-press_g400-e10-press-s3 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-d18-gate       attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-c47-gen-ranking attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-v23-rank_joint4-e10-rank-s4 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s5 attempt 2: 7 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s6 attempt 2: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-v23-rank_joint4-e10-rank-s7 attempt 2: 6 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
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
  A40-fetch-rearr_pw_s19-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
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
  A40-fetch-cover_none-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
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
  A40-fetch-obs_s800_s18-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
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
  12-06 22:00  A40-v22-swapT_ar_s18-e30-swapT-s2 DONE          swap_T/on n=73  prog=0.00
  12-06 22:06  A40-v22-swapT_ar_s18-e30-swapT-s4 DONE          swap_T/on n=80  prog=0.00
  12-06 22:08  A40-v22-swapT_ar_s18-e30-swapT-s6 DONE          swap_T/on n=83  prog=0.00
  12-06 22:11  A40-v22-swapT_ar_s18-e30-swapT-s7 DONE          swap_T/on n=86  prog=0.00
  12-06 22:29  A40-v22-swapT_ar_s18-e30-swapT-s8 DONE          swap_T/on n=97  prog=0.00
  12-06 22:40  A40-v22-swapT_ar_s18-e30-swapT-s9 DONE          swap_T/on n=100  prog=0.00
  12-06 22:40  A40-V22-DESC-fill_swapT PASS          rc=0
  12-06 23:20  A40-STEPA-table-v2 PASS          rc=0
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:28:31 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/rearr_pw_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e60.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:28:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log):
```
[fetch] 2026-12-06 15:33:15 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 15:38:16 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 15:43:16 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 15:48:17 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 15:53:17 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 15:58:18 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:03:18 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:08:19 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:13:20 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:18:20 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:23:21 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:28:21 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:33:22 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:38:22 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:43:23 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:48:23 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:53:24 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 16:58:25 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:03:25 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:08:26 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:13:26 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:18:27 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:23:27 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:28:28 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/rearr_pw_h100_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e60.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:28:30 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/swapT_joint3_ow_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-03 08:56:43 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:28:31 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/rearr_pw_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e45.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[fetch] 2026-12-06 15:33:17 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 15:38:17 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 15:43:18 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 15:48:18 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 15:53:19 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 15:58:19 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:03:20 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:08:21 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:13:21 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:18:22 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:23:22 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:28:23 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:33:23 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:38:24 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:43:24 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:48:25 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:53:25 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 16:58:26 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:03:26 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:08:27 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:13:27 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:18:28 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:23:28 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:28:29 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log):
```
[fetch] 2026-12-06 15:33:17 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 15:38:17 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 15:43:18 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 15:48:18 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 15:53:19 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 15:58:19 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:03:20 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:08:20 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:13:21 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:18:22 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:23:22 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:28:23 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:33:23 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:38:24 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:43:24 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:48:25 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:53:26 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 16:58:26 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:03:27 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:08:27 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:13:28 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:23:29 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:28:30 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-06 17:33:30 waiting for exports/rearr_pw_h100_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e45.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log
```

## A40-V23-C38-verdict (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-verdict.log):
```

[queue5] 2026-12-06 01:35:14 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c38
{"run": "card 38 weight averaging (rearr_pw on the H100 class, four runs): avg10 against raw e30", "sesoi": 0.05, "runs": {"19": {"raw_e30": {"finished": 100, "success": 83, "classes": {"success": 83, "never pressed: block1 placed on the empty mat": 15, "stage 1, second step never started (block2 never lifted)": 2}}, "avg10": {"finished": 100, "success": 87, "classes": {"success": 87, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 9}}}, "20": {"raw_e30": {"finished": 100, "success": 78, "classes": {"success": 78, "stage 1, then moved block1 again (which-block error)": 18, "never pressed: block1 placed on the empty mat": 4}}, "avg10": {"finished": 100, "success": 91, "classes": {"success": 91, "never pressed: block1 placed on the empty mat": 6, "stage 1, then moved block1 again (which-block error)": 2, "pressed twice or more (after step 1 was complete)": 1}}}, "21": {"raw_e30": {"finished": 100, "success": 95, "classes": {"success": 95, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 1}}, "avg10": {"finished": 100, "success": 92, "classes": {"success": 92, "stage 1, then moved block1 again (which-block error)": 8}}}, "22": {"raw_e30": {"finished": 100, "success": 47, "classes": {"pressed twice or more (after step 1 was complete)": 52, "success": 47, "pressed too early (block1 not on the empty mat at the press)": 1}}, "avg10": {"finished": 100, "success": 33, "classes": {"pressed twice or more (after step 1 was complete)": 51, "success": 33, "stage 1, then moved block1 again (which-block error)": 6, "never pressed: block1 placed on the empty mat": 9, "never pressed: block1 lifted, never on the empty mat": 1}}}}, "main": {"D": -0.0, "ci95": [-0.045, 0.045], "pairs_per_run": [100, 100, 100, 100]}, "verdict": "NO GAIN", "spread": {"raw_e30": {"runs": 4, "mean": 75.75, "range": [47, 95], "sd": 20.45, "worst": 47}, "avg10": {"runs": 4, "mean": 75.75, "range": [33, 92], "sd": 28.58, "worst": 33}}, "six_raw_h100_trainings": {"wa19": 83, "wa20": 78, "wa21": 95, "wa22": 47, "rearr_pw_h100_e30": 76, "rearr_pw_h100_s18_e30": 81}, "expectation_written_before": {"late oscillation (worst avg10 within 10 of best avg10 and mean avg10 >= mean raw + 5)": false, "set early (|avg10 - raw| <= 5 in every run)": false, "avg10_minus_raw_per_run": {"19": 4, "20": 13, "21": -3, "22": -14}}}
V23 C38: NO GAIN
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C38-verdict.log):
```

[pool] 2026-12-06 01:35:05 exec A40-V23-C38-verdict GPU None 
[pool] 2026-12-06 01:35:14 A40-V23-C38-verdict: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-verdict.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-verdict.md
[queue5] 2026-12-06 01:42:29 A40-V23-C38-verdict: PASS  rc=0
```

## A40-V23-C38-gate-avg3 (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 01:43:02",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-06 01:53:16",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 02:03:31",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-avg3.log):
```

[queue5] 2026-12-06 01:43:02 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - NOT_NO_GAIN
V23 GATE c38 - NOT_NO_GAIN: verdict 'NO GAIN' -> hold

[queue5] 2026-12-06 01:53:16 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - NOT_NO_GAIN
V23 GATE c38 - NOT_NO_GAIN: verdict 'NO GAIN' -> hold

[queue5] 2026-12-06 02:03:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - NOT_NO_GAIN
V23 GATE c38 - NOT_NO_GAIN: verdict 'NO GAIN' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C38-gate-avg3.log):
```
[pool] 2026-12-06 01:53:16 A40-V23-C38-gate-avg3: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-avg3.log
[pool] 2026-12-06 01:53:16 A40-V23-C38-gate-avg3: attempt 2 failed (rc=3: non-zero exit); retry after 02:03 on any empty GPU

[pool] 2026-12-06 02:03:22 exec A40-V23-C38-gate-avg3 GPU None 
[pool] 2026-12-06 02:03:30 A40-V23-C38-gate-avg3: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-avg3.log
[pool] 2026-12-06 02:03:31 A40-V23-C38-gate-avg3: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-gate-avg3.md
[queue5] 2026-12-06 02:03:38 A40-V23-C38-gate-avg3: ERROR  rc=3
```

## A40-V23-C38-gate-r2 (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 01:43:02",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-06 01:53:16",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-06 02:03:30",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-r2.log):
```

[queue5] 2026-12-06 01:43:02 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - UNCERTAIN
V23 GATE c38 - UNCERTAIN: verdict 'NO GAIN' -> hold

[queue5] 2026-12-06 01:53:16 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - UNCERTAIN
V23 GATE c38 - UNCERTAIN: verdict 'NO GAIN' -> hold

[queue5] 2026-12-06 02:03:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c38 - UNCERTAIN
V23 GATE c38 - UNCERTAIN: verdict 'NO GAIN' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C38-gate-r2.log):
```
[pool] 2026-12-06 01:53:16 A40-V23-C38-gate-r2: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-r2.log
[pool] 2026-12-06 01:53:16 A40-V23-C38-gate-r2: attempt 2 failed (rc=3: non-zero exit); retry after 02:03 on any empty GPU

[pool] 2026-12-06 02:03:22 exec A40-V23-C38-gate-r2 GPU None 
[pool] 2026-12-06 02:03:30 A40-V23-C38-gate-r2: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-gate-r2.log
[pool] 2026-12-06 02:03:30 A40-V23-C38-gate-r2: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-gate-r2.md
[queue5] 2026-12-06 02:03:38 A40-V23-C38-gate-r2: ERROR  rc=3
```

## A40-V23-C38-report-avg3 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-report-avg3.log):
```

[queue5] 2026-12-06 02:04:21 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c38
{"run": "card 38 weight averaging (rearr_pw on the H100 class, four runs): avg10 against raw e30", "sesoi": 0.05, "runs": {"19": {"raw_e30": {"finished": 100, "success": 83, "classes": {"success": 83, "never pressed: block1 placed on the empty mat": 15, "stage 1, second step never started (block2 never lifted)": 2}}, "avg10": {"finished": 100, "success": 87, "classes": {"success": 87, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 9}}}, "20": {"raw_e30": {"finished": 100, "success": 78, "classes": {"success": 78, "stage 1, then moved block1 again (which-block error)": 18, "never pressed: block1 placed on the empty mat": 4}}, "avg10": {"finished": 100, "success": 91, "classes": {"success": 91, "never pressed: block1 placed on the empty mat": 6, "stage 1, then moved block1 again (which-block error)": 2, "pressed twice or more (after step 1 was complete)": 1}}}, "21": {"raw_e30": {"finished": 100, "success": 95, "classes": {"success": 95, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 1}}, "avg10": {"finished": 100, "success": 92, "classes": {"success": 92, "stage 1, then moved block1 again (which-block error)": 8}}}, "22": {"raw_e30": {"finished": 100, "success": 47, "classes": {"pressed twice or more (after step 1 was complete)": 52, "success": 47, "pressed too early (block1 not on the empty mat at the press)": 1}}, "avg10": {"finished": 100, "success": 33, "classes": {"pressed twice or more (after step 1 was complete)": 51, "success": 33, "stage 1, then moved block1 again (which-block error)": 6, "never pressed: block1 placed on the empty mat": 9, "never pressed: block1 lifted, never on the empty mat": 1}}}}, "main": {"D": -0.0, "ci95": [-0.045, 0.045], "pairs_per_run": [100, 100, 100, 100]}, "verdict": "NO GAIN", "spread": {"raw_e30": {"runs": 4, "mean": 75.75, "range": [47, 95], "sd": 20.45, "worst": 47}, "avg10": {"runs": 4, "mean": 75.75, "range": [33, 92], "sd": 28.58, "worst": 33}}, "six_raw_h100_trainings": {"wa19": 83, "wa20": 78, "wa21": 95, "wa22": 47, "rearr_pw_h100_e30": 76, "rearr_pw_h100_s18_e30": 81}, "expectation_written_before": {"late oscillation (worst avg10 within 10 of best avg10 and mean avg10 >= mean raw + 5)": false, "set early (|avg10 - raw| <= 5 in every run)": false, "avg10_minus_raw_per_run": {"19": 4, "20": 13, "21": -3, "22": -14}}}
V23 C38: NO GAIN
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C38-report-avg3.log):
```

[pool] 2026-12-06 02:04:13 exec A40-V23-C38-report-avg3 GPU None 
[pool] 2026-12-06 02:04:21 A40-V23-C38-report-avg3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-report-avg3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-report-avg3.md
[queue5] 2026-12-06 02:10:30 A40-V23-C38-report-avg3: PASS  rc=0
```

## A40-V23-C38-ext-verdict (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-ext-verdict.log):
```

[queue5] 2026-12-06 02:04:21 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c38
{"run": "card 38 weight averaging (rearr_pw on the H100 class, four runs): avg10 against raw e30", "sesoi": 0.05, "runs": {"19": {"raw_e30": {"finished": 100, "success": 83, "classes": {"success": 83, "never pressed: block1 placed on the empty mat": 15, "stage 1, second step never started (block2 never lifted)": 2}}, "avg10": {"finished": 100, "success": 87, "classes": {"success": 87, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 9}}}, "20": {"raw_e30": {"finished": 100, "success": 78, "classes": {"success": 78, "stage 1, then moved block1 again (which-block error)": 18, "never pressed: block1 placed on the empty mat": 4}}, "avg10": {"finished": 100, "success": 91, "classes": {"success": 91, "never pressed: block1 placed on the empty mat": 6, "stage 1, then moved block1 again (which-block error)": 2, "pressed twice or more (after step 1 was complete)": 1}}}, "21": {"raw_e30": {"finished": 100, "success": 95, "classes": {"success": 95, "stage 1, then moved block1 again (which-block error)": 4, "never pressed: block1 placed on the empty mat": 1}}, "avg10": {"finished": 100, "success": 92, "classes": {"success": 92, "stage 1, then moved block1 again (which-block error)": 8}}}, "22": {"raw_e30": {"finished": 100, "success": 47, "classes": {"pressed twice or more (after step 1 was complete)": 52, "success": 47, "pressed too early (block1 not on the empty mat at the press)": 1}}, "avg10": {"finished": 100, "success": 33, "classes": {"pressed twice or more (after step 1 was complete)": 51, "success": 33, "stage 1, then moved block1 again (which-block error)": 6, "never pressed: block1 placed on the empty mat": 9, "never pressed: block1 lifted, never on the empty mat": 1}}}}, "main": {"D": -0.0, "ci95": [-0.045, 0.045], "pairs_per_run": [100, 100, 100, 100]}, "verdict": "NO GAIN", "spread": {"raw_e30": {"runs": 4, "mean": 75.75, "range": [47, 95], "sd": 20.45, "worst": 47}, "avg10": {"runs": 4, "mean": 75.75, "range": [33, 92], "sd": 28.58, "worst": 33}}, "six_raw_h100_trainings": {"wa19": 83, "wa20": 78, "wa21": 95, "wa22": 47, "rearr_pw_h100_e30": 76, "rearr_pw_h100_s18_e30": 81}, "expectation_written_before": {"late oscillation (worst avg10 within 10 of best avg10 and mean avg10 >= mean raw + 5)": false, "set early (|avg10 - raw| <= 5 in every run)": false, "avg10_minus_raw_per_run": {"19": 4, "20": 13, "21": -3, "22": -14}}}
V23 C38: NO GAIN
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C38-ext-verdict.log):
```

[pool] 2026-12-06 02:04:13 exec A40-V23-C38-ext-verdict GPU None 
[pool] 2026-12-06 02:04:21 A40-V23-C38-ext-verdict: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C38-ext-verdict.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-ext-verdict.md
[queue5] 2026-12-06 02:10:27 A40-V23-C38-ext-verdict: PASS  rc=0
```

## A40-fetch-joint9-e30 (running, attempt 1, GPU None)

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
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:28:31 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/joint9_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-06 12:41:58 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log
```

## A40-fetch-joint9-e20 (running, attempt 1, GPU None)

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
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log):
```
[fetch] 2026-12-06 15:33:10 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 15:38:11 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 15:43:12 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 15:48:12 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 15:53:13 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 15:58:13 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:03:14 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:08:14 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:13:15 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:18:15 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:23:16 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:28:16 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:33:17 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:38:17 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:43:18 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:48:19 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:53:19 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 16:58:20 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:03:20 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:08:21 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:13:21 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:18:22 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:23:22 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:28:23 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/joint9_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9-e20.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log
```

## A40-fetch-press_g400-e10 (done, attempt 1, GPU None)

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
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log):
```
[fetch] 2026-12-05 16:38:36 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:43:37 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:48:37 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:53:38 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:58:38 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:03:39 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:08:39 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:13:40 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:18:40 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:23:41 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:28:42 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:33:42 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:38:43 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:43:43 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 17:48:44 waiting for exports/press_g400_e10 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.7T  68% /workspace/FastWAM-memory2
[fetch] 2026-12-05 17:53:44 fetching press_g400_e10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/press_g400_e10/export_e10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e10/export_e10.pt (12042506629 bytes)
[relay] get hhyfred/memwam-fullft/exports/press_g400_e10/export_e10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e10/export_e10.pt.sha256 (80 bytes)
export_e10.pt: OK
total 11760280
drwxr-xr-x   2 root root        4096 Dec  5 18:02 .
drwxr-xr-x 158 root root        4096 Dec  5 17:53 ..
-rw-r--r--   1 root root 12042506629 Dec  5 18:02 export_e10.pt
-rw-r--r--   1 root root          80 Dec  5 18:02 export_e10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_g400-e10.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-press_g400-e10 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-press_g400-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-press_g400-e10 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-press_g400-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-press_g400-e10.md
[queue5] 2026-12-06 02:02:46 A40-fetch-press_g400-e10: PASS  rc=0
```

## A40-v23-press_g400-e10-smoke (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-smoke.log):
```
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_e30_smoke/on vs rearr_pw_h100_wa22_avg10_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa22_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       0       0        1  1.000

[summary] 17 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-smoke.log):
```

[pool] 2026-12-06 02:10:04 exec A40-v23-press_g400-e10-smoke GPU 4 
[pool] 2026-12-06 02:10:12 A40-v23-press_g400-e10-smoke: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-smoke.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-smoke.md
[queue5] 2026-12-06 02:14:19 A40-v23-press_g400-e10-smoke: PASS  press_button/on n=1 pressed=1 n1_correct=1 n2_correct=1 confirmed=1 count_correct=1 success=1 prog=1.00
```

## A40-v23-press_g400-e10-press-s0 (done, attempt 2, GPU 0)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 4,
  "time": "2026-12-06 03:05:44",
  "why": "3 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s0.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2574 episodes, 26 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300072/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300082/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300083/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300092/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300093/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300035/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s0.log):
```
[pool] 2026-12-06 02:15:52 exec A40-v23-press_g400-e10-press-s0 GPU 4 
[pool] 2026-12-06 02:16:00 A40-v23-press_g400-e10-press-s0: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s0.log
[pool] 2026-12-06 03:05:44 A40-v23-press_g400-e10-press-s0: attempt 1 failed (3 episodes ended with ERROR.json (re-run retries only those)); retry after 03:15 on any empty GPU

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s0 GPU 0 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s0: start (attempt 2/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s0.md
[queue5] 2026-12-06 13:12:31 A40-v23-press_g400-e10-press-s0: DONE  press_button/on n=45 pressed=45 n1_correct=37 n2_correct=31 confirmed=45 count_correct=24 success=24 prog=0.68; errors=5
```

## A40-v23-press_g400-e10-press-s1 (done, attempt 2, GPU 1)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 7,
  "time": "2026-12-06 03:05:47",
  "why": "4 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s1.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2578 episodes, 25 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300082/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300083/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300092/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/press_g400_e10/on/press_button/seed_4300093/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300035/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300064/ERROR.json: camera.py", line 375, in get_third_view_rgb\n    return _get_rgb(self.third_view_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 371, in _get_rgb\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s1.log):
```
[pool] 2026-12-06 02:15:52 exec A40-v23-press_g400-e10-press-s1 GPU 7 
[pool] 2026-12-06 02:16:00 A40-v23-press_g400-e10-press-s1: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s1.log
[pool] 2026-12-06 03:05:47 A40-v23-press_g400-e10-press-s1: attempt 1 failed (4 episodes ended with ERROR.json (re-run retries only those)); retry after 03:15 on any empty GPU

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s1 GPU 1 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s1: start (attempt 2/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s1.md
[queue5] 2026-12-06 13:16:47 A40-v23-press_g400-e10-press-s1: DONE  press_button/on n=50 pressed=50 n1_correct=38 n2_correct=34 confirmed=50 count_correct=24 success=24 prog=0.64; errors=3
```

## A40-v23-press_g400-e10-press-s2 (done, attempt 2, GPU 2)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 3,
  "time": "2026-12-06 03:05:53",
  "why": "6 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s2.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2599 episodes, 21 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300035/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300064/ERROR.json: camera.py", line 375, in get_third_view_rgb\n    return _get_rgb(self.third_view_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 371, in _get_rgb\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s2.log):
```
[pool] 2026-12-06 02:19:05 exec A40-v23-press_g400-e10-press-s2 GPU 3 
[pool] 2026-12-06 02:19:13 A40-v23-press_g400-e10-press-s2: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s2.log
[pool] 2026-12-06 03:05:53 A40-v23-press_g400-e10-press-s2: attempt 1 failed (6 episodes ended with ERROR.json (re-run retries only those)); retry after 03:15 on any empty GPU

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s2 GPU 2 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s2: start (attempt 2/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s2.md
[queue5] 2026-12-06 13:36:23 A40-v23-press_g400-e10-press-s2: DONE  press_button/on n=70 pressed=70 n1_correct=52 n2_correct=45 confirmed=70 count_correct=32 success=32 prog=0.62
```

## A40-v23-press_g400-e10-press-s3 (done, attempt 2, GPU 3)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 6,
  "time": "2026-12-06 03:05:53",
  "why": "6 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s3.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2601 episodes, 21 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300035/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300064/ERROR.json: camera.py", line 375, in get_third_view_rgb\n    return _get_rgb(self.third_view_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 371, in _get_rgb\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s3.log):
```
[pool] 2026-12-06 02:22:57 exec A40-v23-press_g400-e10-press-s3 GPU 6 
[pool] 2026-12-06 02:23:05 A40-v23-press_g400-e10-press-s3: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s3.log
[pool] 2026-12-06 03:05:53 A40-v23-press_g400-e10-press-s3: attempt 1 failed (6 episodes ended with ERROR.json (re-run retries only those)); retry after 03:15 on any empty GPU

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s3 GPU 3 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s3: start (attempt 2/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s3.md
[queue5] 2026-12-06 13:37:31 A40-v23-press_g400-e10-press-s3: DONE  press_button/on n=72 pressed=72 n1_correct=54 n2_correct=46 confirmed=72 count_correct=33 success=33 prog=0.62
```

## A40-v23-press_g400-e10-press-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s4.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2618 episodes, 19 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300076/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s4.log):
```

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s4 GPU 4 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s4: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s4.md
[queue5] 2026-12-06 13:57:21 A40-v23-press_g400-e10-press-s4: DONE  press_button/on n=89 pressed=89 n1_correct=68 n2_correct=57 confirmed=89 count_correct=42 success=42 prog=0.64
```

## A40-v23-press_g400-e10-press-s5 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s5.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2612 episodes, 20 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300035/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s5.log):
```

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s5 GPU 5 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s5: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s5.md
[queue5] 2026-12-06 13:50:48 A40-v23-press_g400-e10-press-s5: DONE  press_button/on n=83 pressed=83 n1_correct=62 n2_correct=53 confirmed=83 count_correct=38 success=38 prog=0.62
```

## A40-v23-press_g400-e10-press-s6 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s6.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2620 episodes, 19 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300076/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s6.log):
```

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s6 GPU 6 
[pool] 2026-12-06 12:41:58 A40-v23-press_g400-e10-press-s6: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s6.md
[queue5] 2026-12-06 13:57:51 A40-v23-press_g400-e10-press-s6: DONE  press_button/on n=91 pressed=91 n1_correct=70 n2_correct=58 confirmed=91 count_correct=43 success=43 prog=0.64
```

## A40-v23-press_g400-e10-press-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s7.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2619 episodes, 19 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300047/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300066/ERROR.json: y", line 351, in get_rgba\n    res["left_camera"]["rgba"] = _get_rgba(self.left_camera)\n  File "/workspace/FastWAM/resources/RMBench/envs/camera/camera.py", line 336, in _get_rgba\n    camera_rgba = camera.get_picture("Color")\nRuntimeError: vk::Device::createFenceUnique: ErrorOutOfHostMemory\n\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300074/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300076/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s7.log):
```

[pool] 2026-12-06 12:41:49 exec A40-v23-press_g400-e10-press-s7 GPU 7 
[pool] 2026-12-06 12:41:59 A40-v23-press_g400-e10-press-s7: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s7.md
[queue5] 2026-12-06 13:57:47 A40-v23-press_g400-e10-press-s7: DONE  press_button/on n=90 pressed=90 n1_correct=69 n2_correct=58 confirmed=90 count_correct=43 success=43 prog=0.64
```

## A40-v23-press_g400-e10-press-s8 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s8.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2628 episodes, 16 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300045/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300055/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300076/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300077/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300084/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300085/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s8.log):
```

[pool] 2026-12-06 13:12:55 exec A40-v23-press_g400-e10-press-s8 GPU 0 
[pool] 2026-12-06 13:13:02 A40-v23-press_g400-e10-press-s8: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s8.md
[queue5] 2026-12-06 14:11:11 A40-v23-press_g400-e10-press-s8: DONE  press_button/on n=98 pressed=98 n1_correct=76 n2_correct=65 confirmed=98 count_correct=49 success=49 prog=0.66
```

## A40-v23-press_g400-e10-press-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s9.log):
```
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2633 episodes, 14 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300057/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300067/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300076/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300077/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300084/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300085/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300086/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300087/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e10-press-s9.log):
```

[pool] 2026-12-06 13:16:46 exec A40-v23-press_g400-e10-press-s9 GPU 1 
[pool] 2026-12-06 13:16:54 A40-v23-press_g400-e10-press-s9: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e10-press-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s9.md
[queue5] 2026-12-06 14:22:29 A40-v23-press_g400-e10-press-s9: DONE  press_button/on n=100 pressed=100 n1_correct=77 n2_correct=67 confirmed=100 count_correct=50 success=50 prog=0.65
```

## A40-V23-C40-verdict (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-verdict.log):
```

[queue5] 2026-12-06 14:20:19 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c40

== v23:press_g400_e10: success 50; slopes 0.931 / 0.992

== e17:press_fast_e30: success 26; slopes 1.007 / 1.067
{"run": "card 40 press_g400 (45 official + 360 generated press_button scenes) against press_fast", "sesoi": 0.15, "finished": {"press_g400_e10": 100, "press_fast_e30": 100}, "main": {"scenes": 100, "new": 50, "ref": 26, "D": 0.24, "ci95": [0.1, 0.37], "only_new": 39, "only_ref": 15}, "verdict": "UNCERTAIN", "extension": {"r2_finished": {"press_g400_e10": 0, "press_fast_e30": 0}, "verdict": "WAIT (r2 evaluations: the pre-set extension)"}, "described": {"press_g400_e10": {"n1_error": {"over": 23, "right": 77, "under": 0}, "n2_error": {"over": 24, "right": 67, "under": 9}, "success": 50, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 0.931, "table_card_to_pressed": {"1": {"1": 1, "2": 6, "3": 3}, "2": {"2": 7, "3": 3}, "3": {"3": 14, "4": 2}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 12, "7": 1}, "7": {"7": 11, "8": 2}, "8": {"8": 3, "9": 1}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 0.992, "table_card_to_pressed": {"1": {"1": 19, "2": 7, "3": 1}, "2": {"1": 7, "2": 9, "3": 1, "4": 2}, "3": {"2": 1, "3": 11, "4": 6, "5": 1}, "4": {"4": 15, "5": 1}, "5": {"4": 1, "5": 6, "6": 2}, "6": {"6": 3, "7": 2}, "7": {"7": 2, "8": 1}, "8": {"8": 1}, "9": {"9": 1}}}, "success": 50}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 0.345, "N1": -0.02, "N2": 0.979}, "r2": 0.888}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 0.292, "N1": -0.078, "N2": 0.982, "n1": 0.064}, "r2": 0.888}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.583, "N1": 0.931}, "r2": 0.953}, "success_by_N1_plus_N2": {"2": "0/2", "3": "1/3", "4": "1/2", "5": "3/10", "6": "5/10", "7": "6/16", "8": "8/13", "9": "13/21", "10": "13/23"}}, "press_fast_e30": {"n1_error": {"over": 24, "right": 71, "under": 5}, "n2_error": {"over": 56, "right": 33, "under": 11}, "success": 26, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 1.007, "table_card_to_pressed": {"1": {"0": 1, "1": 7, "2": 2}, "2": {"1": 2, "2": 7, "3": 1}, "3": {"2": 1, "3": 8, "4": 4, "5": 1, "6": 1, "8": 1}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 9, "7": 3, "8": 1}, "7": {"7": 10, "8": 3}, "8": {"7": 1, "8": 1, "9": 2}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 1.067, "table_card_to_pressed": {"1": {"1": 10, "2": 10, "3": 3, "4": 4}, "2": {"1": 3, "2": 11, "3": 2, "4": 2, "5": 1}, "3": {"2": 1, "3": 5, "4": 2, "5": 3, "6": 1, "7": 2, "8": 3, "9": 1, "10": 1}, "4": {"3": 3, "4": 5, "5": 5, "6": 1, "7": 1, "10": 1}, "5": {"4": 1, "5": 1, "6": 2, "7": 2, "8": 1, "9": 1, "12": 1}, "6": {"5": 1, "8": 4}, "7": {"5": 1, "6": 1, "7": 1}, "8": {"9": 1}, "9": {"12": 1}}}, "success": 26}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 2.852, "N1": -0.28, "N2": 0.885}, "r2": 0.582}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 2.989, "N1": 0.124, "N2": 0.876, "n1": -0.404}, "r2": 0.595}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.235, "N1": 1.007}, "r2": 0.899}, "success_by_N1_plus_N2": {"2": "1/2", "3": "1/3", "4": "0/2", "5": "1/10", "6": "6/10", "7": "3/16", "8": "3/13", "9": "6/21", "10": "5/23"}}, "by_pair_in_training_demos": {"present": {"success": 34, "scenes": 67, "rate": 0.507}, "absent": {"success": 16, "scenes": 33, "rate": 0.485}}, "K_train_pairs": 25, "described_e5": {"scenes": 70, "new": 23, "ref": 17, "D": 0.0857, "ci95": [-0.0857, 0.2571], "only_new": 21, "only_ref": 15}, "against_87": "50 vs 87 (pure-WAM best, self-reported)"}, "expectation_written_before": {"coverage-limited (button 1 right >= 80, button 2 right >= 60, success >= 45, absent pairs no worse by > 10)": false, "not (success within 10 of 26)": false, "present_minus_absent_points": 2.2}, "seed_extension": "not due"}
V23 C40: UNCERTAIN
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C40-verdict.log):
```

[pool] 2026-12-06 14:20:11 exec A40-V23-C40-verdict GPU None 
[pool] 2026-12-06 14:20:19 A40-V23-C40-verdict: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-verdict.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-verdict.md
[queue5] 2026-12-06 14:24:44 A40-V23-C40-verdict: PASS  rc=0
```

## A40-V23-C40-gate-r2 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-gate-r2.log):
```

[queue5] 2026-12-06 14:24:47 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c40 - UNCERTAIN
V23 GATE c40 - UNCERTAIN: verdict 'UNCERTAIN' -> release
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C40-gate-r2.log):
```

[pool] 2026-12-06 14:24:39 exec A40-V23-C40-gate-r2 GPU None 
[pool] 2026-12-06 14:24:47 A40-V23-C40-gate-r2: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-gate-r2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-gate-r2.md
[queue5] 2026-12-06 14:24:55 A40-V23-C40-gate-r2: PASS  rc=0
```

## A40-v23r2-press_g400-e10-press-s0 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s0.log):
```
paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1824 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s0.log):
```

[pool] 2026-12-06 14:38:43 exec A40-v23r2-press_g400-e10-press-s0 GPU 3 
[pool] 2026-12-06 14:38:51 A40-v23r2-press_g400-e10-press-s0: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s0.md
[queue5] 2026-12-06 15:40:26 A40-v23r2-press_g400-e10-press-s0: DONE  press_button/on n=24 pressed=24 n1_correct=19 n2_correct=16 confirmed=24 count_correct=14 success=14 prog=0.71
```

## A40-v23r2-press_g400-e10-press-s1 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s1.log):
```
paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1842 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s1.log):
```

[pool] 2026-12-06 14:54:43 exec A40-v23r2-press_g400-e10-press-s1 GPU 4 
[pool] 2026-12-06 14:54:51 A40-v23r2-press_g400-e10-press-s1: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s1.md
[queue5] 2026-12-06 16:01:07 A40-v23r2-press_g400-e10-press-s1: DONE  press_button/on n=42 pressed=42 n1_correct=35 n2_correct=30 confirmed=42 count_correct=26 success=26 prog=0.74
```

## A40-v23r2-press_g400-e10-press-s2 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s2.log):
```
paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1839 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s2.log):
```

[pool] 2026-12-06 14:55:59 exec A40-v23r2-press_g400-e10-press-s2 GPU 1 
[pool] 2026-12-06 14:56:07 A40-v23r2-press_g400-e10-press-s2: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s2.md
[queue5] 2026-12-06 15:56:46 A40-v23r2-press_g400-e10-press-s2: DONE  press_button/on n=39 pressed=39 n1_correct=33 n2_correct=28 confirmed=39 count_correct=25 success=25 prog=0.75
```

## A40-v23r2-press_g400-e10-press-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s3.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on          1     0       1       0        0  1.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1878 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s3.log):
```

[pool] 2026-12-06 15:33:07 exec A40-v23r2-press_g400-e10-press-s3 GPU 5 
[pool] 2026-12-06 15:33:16 A40-v23r2-press_g400-e10-press-s3: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s3.md
[queue5] 2026-12-06 16:37:48 A40-v23r2-press_g400-e10-press-s3: DONE  press_button/on n=77 pressed=77 n1_correct=60 n2_correct=57 confirmed=77 count_correct=47 success=47 prog=0.72
```

## A40-v23r2-press_g400-e10-press-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s4.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on          2     0       2       0        0  0.500
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1884 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s4.log):
```

[pool] 2026-12-06 15:41:25 exec A40-v23r2-press_g400-e10-press-s4 GPU 3 
[pool] 2026-12-06 15:41:33 A40-v23r2-press_g400-e10-press-s4: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s4.md
[queue5] 2026-12-06 16:44:30 A40-v23r2-press_g400-e10-press-s4: DONE  press_button/on n=82 pressed=82 n1_correct=63 n2_correct=60 confirmed=82 count_correct=49 success=49 prog=0.71
```

## A40-v23r2-press_g400-e10-press-s5 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s5.log):
```
paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1867 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s5.log):
```

[pool] 2026-12-06 15:41:25 exec A40-v23r2-press_g400-e10-press-s5 GPU 6 
[pool] 2026-12-06 15:41:33 A40-v23r2-press_g400-e10-press-s5: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s5.md
[queue5] 2026-12-06 16:27:08 A40-v23r2-press_g400-e10-press-s5: DONE  press_button/on n=67 pressed=67 n1_correct=53 n2_correct=52 confirmed=67 count_correct=43 success=43 prog=0.74
```

## A40-v23r2-press_g400-e10-press-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s6.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on          4     0       3       1        0  0.625
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1892 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s6.log):
```

[pool] 2026-12-06 15:42:04 exec A40-v23r2-press_g400-e10-press-s6 GPU 2 
[pool] 2026-12-06 15:42:12 A40-v23r2-press_g400-e10-press-s6: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s6.md
[queue5] 2026-12-06 16:52:01 A40-v23r2-press_g400-e10-press-s6: DONE  press_button/on n=88 pressed=88 n1_correct=69 n2_correct=63 confirmed=88 count_correct=52 success=52 prog=0.71
```

## A40-v23r2-press_g400-e10-press-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s7.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on          6     0       3       1        2  0.625
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1900 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s7.log):
```

[pool] 2026-12-06 15:57:28 exec A40-v23r2-press_g400-e10-press-s7 GPU 1 
[pool] 2026-12-06 15:57:36 A40-v23r2-press_g400-e10-press-s7: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s7.md
[queue5] 2026-12-06 16:59:09 A40-v23r2-press_g400-e10-press-s7: DONE  press_button/on n=94 pressed=94 n1_correct=75 n2_correct=68 confirmed=94 count_correct=57 success=57 prog=0.72
```

## A40-v23r2-press_g400-e10-press-s8 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s8.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         12     0       4       4        4  1.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1910 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s8.log):
```

[pool] 2026-12-06 16:01:56 exec A40-v23r2-press_g400-e10-press-s8 GPU 4 
[pool] 2026-12-06 16:02:04 A40-v23r2-press_g400-e10-press-s8: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s8.md
[queue5] 2026-12-06 17:11:22 A40-v23r2-press_g400-e10-press-s8: DONE  press_button/on n=98 pressed=98 n1_correct=79 n2_correct=70 confirmed=98 count_correct=59 success=59 prog=0.72
```

## A40-v23r2-press_g400-e10-press-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s9.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         22     3       5       9        5  0.424
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1922 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-press_g400-e10-press-s9.log):
```

[pool] 2026-12-06 16:11:38 exec A40-v23r2-press_g400-e10-press-s9 GPU 7 
[pool] 2026-12-06 16:11:46 A40-v23r2-press_g400-e10-press-s9: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-press_g400-e10-press-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s9.md
[queue5] 2026-12-06 17:23:52 A40-v23r2-press_g400-e10-press-s9: DONE  press_button/on n=100 pressed=100 n1_correct=80 n2_correct=72 confirmed=100 count_correct=60 success=60 prog=0.72
```

## A40-v23r2-c40ref-press_fast_e30-press-s0 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s0.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         49     7       7      23       12  0.005
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1949 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s0.log):
```

[pool] 2026-12-06 16:27:43 exec A40-v23r2-c40ref-press_fast_e30-press-s0 GPU 6 
[pool] 2026-12-06 16:27:50 A40-v23r2-c40ref-press_fast_e30-press-s0: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s0.md
[queue5] 2026-12-06 17:49:15 A40-v23r2-c40ref-press_fast_e30-press-s0: DONE  press_button/on n=49 pressed=49 n1_correct=37 n2_correct=16 confirmed=49 count_correct=14 success=14 prog=0.52
```

## A40-v23r2-c40ref-press_fast_e30-press-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s1.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         69     8       8      33       20  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1969 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s1.log):
```

[pool] 2026-12-06 16:37:58 exec A40-v23r2-c40ref-press_fast_e30-press-s1 GPU 5 
[pool] 2026-12-06 16:38:06 A40-v23r2-c40ref-press_fast_e30-press-s1: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s1.md
[queue5] 2026-12-06 18:13:56 A40-v23r2-c40ref-press_fast_e30-press-s1: DONE  press_button/on n=69 pressed=69 n1_correct=50 n2_correct=20 confirmed=69 count_correct=16 success=16 prog=0.48
```

## A40-v23r2-c40ref-press_fast_e30-press-s2 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s2.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         60     7       7      29       17  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1960 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s2.log):
```

[pool] 2026-12-06 16:44:25 exec A40-v23r2-c40ref-press_fast_e30-press-s2 GPU 3 
[pool] 2026-12-06 16:44:33 A40-v23r2-c40ref-press_fast_e30-press-s2: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s2.md
[queue5] 2026-12-06 18:03:54 A40-v23r2-c40ref-press_fast_e30-press-s2: DONE  press_button/on n=60 pressed=60 n1_correct=44 n2_correct=18 confirmed=60 count_correct=14 success=14 prog=0.49
```

## A40-v23r2-c40ref-press_fast_e30-press-s3 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s3.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         76     9       9      36       22  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1976 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s3.log):
```

[pool] 2026-12-06 16:51:28 exec A40-v23r2-c40ref-press_fast_e30-press-s3 GPU 2 
[pool] 2026-12-06 16:51:36 A40-v23r2-c40ref-press_fast_e30-press-s3: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s3.md
[queue5] 2026-12-06 18:19:01 A40-v23r2-c40ref-press_fast_e30-press-s3: DONE  press_button/on n=77 pressed=77 n1_correct=58 n2_correct=23 confirmed=77 count_correct=19 success=19 prog=0.50
```

## A40-v23r2-c40ref-press_fast_e30-press-s4 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s4.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         80    10      11      37       22  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1980 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s4.log):
```

[pool] 2026-12-06 16:58:32 exec A40-v23r2-c40ref-press_fast_e30-press-s4 GPU 1 
[pool] 2026-12-06 16:58:40 A40-v23r2-c40ref-press_fast_e30-press-s4: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s4.md
[queue5] 2026-12-06 18:23:42 A40-v23r2-c40ref-press_fast_e30-press-s4: DONE  press_button/on n=80 pressed=80 n1_correct=60 n2_correct=25 confirmed=80 count_correct=21 success=21 prog=0.51
```

## A40-v23r2-c40ref-press_fast_e30-press-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s5.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         81    11      11      37       22  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1981 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s5.log):
```

[pool] 2026-12-06 17:01:06 exec A40-v23r2-c40ref-press_fast_e30-press-s5 GPU 0 
[pool] 2026-12-06 17:01:13 A40-v23r2-c40ref-press_fast_e30-press-s5: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s5.md
[queue5] 2026-12-06 18:23:53 A40-v23r2-c40ref-press_fast_e30-press-s5: DONE  press_button/on n=81 pressed=81 n1_correct=61 n2_correct=26 confirmed=81 count_correct=22 success=22 prog=0.51
```

## A40-v23r2-c40ref-press_fast_e30-press-s6 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s6.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         88    11      11      42       24  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1988 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s6.log):
```

[pool] 2026-12-06 17:10:44 exec A40-v23r2-c40ref-press_fast_e30-press-s6 GPU 4 
[pool] 2026-12-06 17:10:52 A40-v23r2-c40ref-press_fast_e30-press-s6: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s6.md
[queue5] 2026-12-06 18:37:34 A40-v23r2-c40ref-press_fast_e30-press-s6: DONE  press_button/on n=88 pressed=88 n1_correct=66 n2_correct=27 confirmed=88 count_correct=22 success=22 prog=0.50
```

## A40-v23r2-c40ref-press_fast_e30-press-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s7.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         89    12      11      42       24  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1989 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s7.log):
```

[pool] 2026-12-06 17:23:36 exec A40-v23r2-c40ref-press_fast_e30-press-s7 GPU 7 
[pool] 2026-12-06 17:23:45 A40-v23r2-c40ref-press_fast_e30-press-s7: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s7.md
[queue5] 2026-12-06 18:40:47 A40-v23r2-c40ref-press_fast_e30-press-s7: DONE  press_button/on n=89 pressed=89 n1_correct=67 n2_correct=28 confirmed=89 count_correct=23 success=23 prog=0.51
```

## A40-v23r2-c40ref-press_fast_e30-press-s8 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s8.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on         97    14      12      45       26  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 1997 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s8.log):
```

[pool] 2026-12-06 17:49:15 exec A40-v23r2-c40ref-press_fast_e30-press-s8 GPU 6 
[pool] 2026-12-06 17:49:23 A40-v23r2-c40ref-press_fast_e30-press-s8: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s8.md
[queue5] 2026-12-06 19:05:39 A40-v23r2-c40ref-press_fast_e30-press-s8: DONE  press_button/on n=97 pressed=97 n1_correct=73 n2_correct=31 confirmed=97 count_correct=26 success=26 prog=0.51
```

## A40-v23r2-c40ref-press_fast_e30-press-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s9.log):
```
  ar2_clock_e30/on         vs ar2_none_e30/on          200    22     174       0        4  0.000
  ar2_clock_e30/on         vs ar2_prop_e30/on          200   196       0       4        0  0.125
  ar2_clock_e30/on         vs ar2_v3c_e30/on           100    86      11       2        1  0.022
  ar2_clock_e30/on         vs ar_2task_e30/on          200   152      44       3        1  0.000
  ar2_clock_e30/on         vs d1_w_e30/on              100    59      40       0        1  0.000
  ar2_clock_e30/on         vs d1_wn_e30/on             100    67      32       1        0  0.000
  ar2_none_e30/on          vs ar2_prop_e30/on          200    22       0     178        0  0.000
  ar2_none_e30/on          vs ar2_v3c_e30/on           100     0       0      88       12  0.000
  ar2_none_e30/on          vs ar_2task_e30/on          200    19       3     136       42  0.000
  ar2_none_e30/on          vs d1_w_e30/on              100    17       5      42       36  0.000
  ar2_none_e30/on          vs d1_wn_e30/on             100    19       3      49       29  0.000
  ar2_prop_e30/on          vs ar2_v3c_e30/on           100    88      12       0        0  0.000
  ar2_prop_e30/on          vs ar_2task_e30/on          200   155      45       0        0  0.000
  ar2_prop_e30/on          vs d1_w_e30/on              100    59      41       0        0  0.000
  ar2_prop_e30/on          vs d1_wn_e30/on             100    68      32       0        0  0.000
  ar2_v3c_e30/on           vs ar_2task_e30/on          100    88       0      12        0  0.000
  ar_2task_e30/on          vs d1_w_e30/on              100    45      10      14       31  0.541
  ar_2task_e30/on          vs d1_wn_e30/on             100    48       7      20       25  0.019
  battery_ar_e30/on        vs battery_arprop_e30/on    100    89       1       3        7  0.625
  d1_w_e30/on              vs d1_wn_e30/on             100    50       9      18       23  0.122
  obs_cf800_e10/on         vs obs_s800_e10/on          100    40      29       6       25  0.000
  press_fast_e30/on        vs press_g400_e10/on        100    14      12      46       28  0.000
  swapT_arprop_h2_e30/on   vs swapT_ow_e30/on          100    34       7       9       50  0.804

[summary] 2000 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/r2/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23r2-c40ref-press_fast_e30-press-s9.log):
```

[pool] 2026-12-06 18:03:21 exec A40-v23r2-c40ref-press_fast_e30-press-s9 GPU 3 
[pool] 2026-12-06 18:03:29 A40-v23r2-c40ref-press_fast_e30-press-s9: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23r2-c40ref-press_fast_e30-press-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s9.md
[queue5] 2026-12-06 19:35:28 A40-v23r2-c40ref-press_fast_e30-press-s9: DONE  press_button/on n=100 pressed=100 n1_correct=75 n2_correct=31 confirmed=100 count_correct=26 success=26 prog=0.51
```

## A40-V23-C40-ext-verdict (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-ext-verdict.log):
```

[queue5] 2026-12-06 19:32:22 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c40

== v23:press_g400_e10: success 50; slopes 0.931 / 0.992

== e17:press_fast_e30: success 26; slopes 1.007 / 1.067
{"run": "card 40 press_g400 (45 official + 360 generated press_button scenes) against press_fast", "sesoi": 0.15, "finished": {"press_g400_e10": 100, "press_fast_e30": 100}, "main": {"scenes": 100, "new": 50, "ref": 26, "D": 0.24, "ci95": [0.1, 0.37], "only_new": 39, "only_ref": 15}, "verdict": "UNCERTAIN at 100 pairs -> COVERAGE HELPS PRESS at 200 pairs (pre-set extension)", "extension": {"r2_finished": {"press_g400_e10": 100, "press_fast_e30": 100}, "pooled": {"scenes": 200, "new": 110, "ref": 52, "D": 0.29, "ci95": [0.195, 0.385], "only_new": 85, "only_ref": 27}, "verdict": "COVERAGE HELPS PRESS"}, "described": {"press_g400_e10": {"n1_error": {"over": 23, "right": 77, "under": 0}, "n2_error": {"over": 24, "right": 67, "under": 9}, "success": 50, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 0.931, "table_card_to_pressed": {"1": {"1": 1, "2": 6, "3": 3}, "2": {"2": 7, "3": 3}, "3": {"3": 14, "4": 2}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 12, "7": 1}, "7": {"7": 11, "8": 2}, "8": {"8": 3, "9": 1}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 0.992, "table_card_to_pressed": {"1": {"1": 19, "2": 7, "3": 1}, "2": {"1": 7, "2": 9, "3": 1, "4": 2}, "3": {"2": 1, "3": 11, "4": 6, "5": 1}, "4": {"4": 15, "5": 1}, "5": {"4": 1, "5": 6, "6": 2}, "6": {"6": 3, "7": 2}, "7": {"7": 2, "8": 1}, "8": {"8": 1}, "9": {"9": 1}}}, "success": 50}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 0.345, "N1": -0.02, "N2": 0.979}, "r2": 0.888}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 0.292, "N1": -0.078, "N2": 0.982, "n1": 0.064}, "r2": 0.888}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.583, "N1": 0.931}, "r2": 0.953}, "success_by_N1_plus_N2": {"2": "0/2", "3": "1/3", "4": "1/2", "5": "3/10", "6": "5/10", "7": "6/16", "8": "8/13", "9": "13/21", "10": "13/23"}}, "press_fast_e30": {"n1_error": {"over": 24, "right": 71, "under": 5}, "n2_error": {"over": 56, "right": 33, "under": 11}, "success": 26, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 1.007, "table_card_to_pressed": {"1": {"0": 1, "1": 7, "2": 2}, "2": {"1": 2, "2": 7, "3": 1}, "3": {"2": 1, "3": 8, "4": 4, "5": 1, "6": 1, "8": 1}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 9, "7": 3, "8": 1}, "7": {"7": 10, "8": 3}, "8": {"7": 1, "8": 1, "9": 2}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 1.067, "table_card_to_pressed": {"1": {"1": 10, "2": 10, "3": 3, "4": 4}, "2": {"1": 3, "2": 11, "3": 2, "4": 2, "5": 1}, "3": {"2": 1, "3": 5, "4": 2, "5": 3, "6": 1, "7": 2, "8": 3, "9": 1, "10": 1}, "4": {"3": 3, "4": 5, "5": 5, "6": 1, "7": 1, "10": 1}, "5": {"4": 1, "5": 1, "6": 2, "7": 2, "8": 1, "9": 1, "12": 1}, "6": {"5": 1, "8": 4}, "7": {"5": 1, "6": 1, "7": 1}, "8": {"9": 1}, "9": {"12": 1}}}, "success": 26}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 2.852, "N1": -0.28, "N2": 0.885}, "r2": 0.582}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 2.989, "N1": 0.124, "N2": 0.876, "n1": -0.404}, "r2": 0.595}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.235, "N1": 1.007}, "r2": 0.899}, "success_by_N1_plus_N2": {"2": "1/2", "3": "1/3", "4": "0/2", "5": "1/10", "6": "6/10", "7": "3/16", "8": "3/13", "9": "6/21", "10": "5/23"}}, "by_pair_in_training_demos": {"present": {"success": 34, "scenes": 67, "rate": 0.507}, "absent": {"success": 16, "scenes": 33, "rate": 0.485}}, "K_train_pairs": 25, "described_e5": {"scenes": 76, "new": 29, "ref": 18, "D": 0.1447, "ci95": [-0.0132, 0.3026], "only_new": 26, "only_ref": 15}, "against_87": "50 vs 87 (pure-WAM best, self-reported)"}, "expectation_written_before": {"coverage-limited (button 1 right >= 80, button 2 right >= 60, success >= 45, absent pairs no worse by > 10)": false, "not (success within 10 of 26)": false, "present_minus_absent_points": 2.2}, "seed_extension": "DUE (both arms seed 18; pooled interval when they exist)
V23 C40: UNCERTAIN at 100 pairs -> COVERAGE HELPS PRESS at 200 pairs (pre-set extension)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C40-ext-verdict.log):
```

[pool] 2026-12-06 19:32:14 exec A40-V23-C40-ext-verdict GPU None 
[pool] 2026-12-06 19:32:22 A40-V23-C40-ext-verdict: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-ext-verdict.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-ext-verdict.md
[queue5] 2026-12-06 19:36:08 A40-V23-C40-ext-verdict: PASS  rc=0
```

## A40-fetch-rank_joint4-e30 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log):
```
[fetch] 2026-12-06 15:33:11 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 15:38:11 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 15:43:12 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 15:48:12 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 15:53:13 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 15:58:13 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:03:14 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:08:14 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:13:15 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:18:16 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:23:16 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:28:17 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:33:17 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:38:18 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:43:18 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:48:19 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:53:20 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 16:58:20 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:03:21 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:08:21 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:13:22 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:18:22 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:23:23 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:28:23 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/rank_joint4_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rank_joint4-e30.log):
```
[pool] 2026-12-03 09:25:35 exec A40-fetch-rank_joint4-e30 GPU None 
[pool] 2026-12-03 09:25:45 A40-fetch-rank_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rank_joint4-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rank_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rank_joint4-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rank_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log
```

## A40-fetch-rank_joint4-e20 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log):
```
[fetch] 2026-12-06 15:33:17 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 15:38:17 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 15:43:18 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 15:48:18 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 15:53:19 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 15:58:19 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:03:20 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:08:21 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:13:21 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:18:22 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:23:22 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:28:23 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:33:23 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:38:24 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:43:24 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:48:25 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:53:25 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 16:58:26 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:03:26 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:08:27 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:13:27 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:18:28 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:23:28 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:28:29 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/rank_joint4_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rank_joint4-e20.log):
```
[pool] 2026-12-03 09:25:35 exec A40-fetch-rank_joint4-e20 GPU None 
[pool] 2026-12-03 09:25:45 A40-fetch-rank_joint4-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rank_joint4-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rank_joint4-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rank_joint4-e20 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rank_joint4-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log
```

## A40-fetch-ar_joint4-e30 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4-e30.log):
```
[fetch] 2026-12-06 15:33:11 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 15:38:12 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 15:43:12 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 15:48:13 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 15:53:13 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 15:58:14 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:03:14 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:08:15 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:13:15 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:18:16 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:23:16 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:28:17 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:33:17 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:38:18 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:43:18 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:48:19 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:53:20 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 16:58:20 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:03:21 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:08:21 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:13:22 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:18:22 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:23:23 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:28:23 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/ar_joint4_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-ar_joint4-e30.log):
```

[pool] 2026-12-05 14:40:11 exec A40-fetch-ar_joint4-e30 GPU None 
[pool] 2026-12-05 14:40:19 A40-fetch-ar_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-ar_joint4-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-ar_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4-e30.log
```

## A40-fetch-joint4_s18-e30 (running, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-06 12:40:32",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s18-e30.log):
```
[fetch] 2026-12-06 15:33:14 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 15:38:14 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 15:43:15 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 15:48:15 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 15:53:16 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 15:58:16 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:03:17 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:08:17 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:13:18 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:18:18 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:23:19 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:28:19 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:33:20 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:38:20 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:43:21 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:48:21 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:53:22 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 16:58:22 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:03:23 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:08:23 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:13:24 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:18:25 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:23:25 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:28:26 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/joint4_s18_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint4_s18-e30.log):
```

[pool] 2026-12-05 14:40:11 exec A40-fetch-joint4_s18-e30 GPU None 
[pool] 2026-12-05 14:40:19 A40-fetch-joint4_s18-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s18-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-joint4_s18-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-joint4_s18-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s18-e30.log
```

## A40-c41desc-joint4-swapT-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c41desc-joint4-swapT-s3.log):
```
[decide] 2026-12-05 17:39:37 joint4_e30/on swap_T seed=4300047 frame=160/600 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-05 17:39:47 joint4_e30/on swap_T seed=4300047 frame=192/600 hist=3 policy=0.6s elapsed=92s
[decide] 2026-12-05 17:39:58 joint4_e30/on swap_T seed=4300047 frame=224/600 hist=3 policy=0.6s elapsed=103s
[decide] 2026-12-05 17:40:12 joint4_e30/on swap_T seed=4300047 frame=256/600 hist=3 policy=0.6s elapsed=117s
[closed-loop] 2026-12-05 17:40:29 done  joint4_e30/on swap_T seed=4300047 success=True targets=283/600 reward=1.0 lift=None  183s
[closed-loop] 2026-12-05 17:40:29 start joint4_e30/on swap_T seed=4300052 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/joint4_e30/on/swap_T/seed_4300052
[decide] 2026-12-05 17:41:26 joint4_e30/on swap_T seed=4300052 frame=0/600 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-05 17:41:37 joint4_e30/on swap_T seed=4300052 frame=32/600 hist=2 policy=0.6s elapsed=17s
[decide] 2026-12-05 17:41:52 joint4_e30/on swap_T seed=4300052 frame=64/600 hist=3 policy=0.6s elapsed=32s
[decide] 2026-12-05 17:42:12 joint4_e30/on swap_T seed=4300052 frame=96/600 hist=3 policy=0.6s elapsed=52s
[decide] 2026-12-05 17:42:29 joint4_e30/on swap_T seed=4300052 frame=128/600 hist=3 policy=0.6s elapsed=69s
[decide] 2026-12-05 17:42:40 joint4_e30/on swap_T seed=4300052 frame=160/600 hist=3 policy=0.6s elapsed=80s
[decide] 2026-12-05 17:42:51 joint4_e30/on swap_T seed=4300052 frame=192/600 hist=3 policy=0.6s elapsed=91s
[decide] 2026-12-05 17:43:02 joint4_e30/on swap_T seed=4300052 frame=224/600 hist=3 policy=0.6s elapsed=102s
[decide] 2026-12-05 17:43:13 joint4_e30/on swap_T seed=4300052 frame=256/600 hist=3 policy=0.6s elapsed=113s
[decide] 2026-12-05 17:43:32 joint4_e30/on swap_T seed=4300052 frame=288/600 hist=3 policy=0.6s elapsed=132s
[closed-loop] 2026-12-05 17:43:35 done  joint4_e30/on swap_T seed=4300052 success=True targets=291/600 reward=1.0 lift=None  186s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            47     0.94  [0.83,0.98]         -    0.94      311        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            10     0.90  [0.60,0.98]         -    0.90      325        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 57 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c41desc-joint4-swapT-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 01:43:52 A40-c41desc-joint4-swapT-s3: DONE  swap_T/on n=47  prog=0.00
```

## A40-c41desc-joint4-swapT-s4 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c41desc-joint4-swapT-s4.log):
```
[decide] 2026-12-05 17:46:31 joint4_e30/on swap_T seed=4300048 frame=128/600 hist=3 policy=0.6s elapsed=67s
[decide] 2026-12-05 17:46:45 joint4_e30/on swap_T seed=4300048 frame=160/600 hist=3 policy=0.6s elapsed=82s
[decide] 2026-12-05 17:47:07 joint4_e30/on swap_T seed=4300048 frame=192/600 hist=3 policy=0.6s elapsed=103s
[decide] 2026-12-05 17:47:27 joint4_e30/on swap_T seed=4300048 frame=224/600 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-05 17:47:38 joint4_e30/on swap_T seed=4300048 frame=256/600 hist=3 policy=0.6s elapsed=134s
[closed-loop] 2026-12-05 17:47:50 done  joint4_e30/on swap_T seed=4300048 success=True targets=288/600 reward=1.0 lift=None  187s
[closed-loop] 2026-12-05 17:47:50 start joint4_e30/on swap_T seed=4300053 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/joint4_e30/on/swap_T/seed_4300053
[decide] 2026-12-05 17:48:38 joint4_e30/on swap_T seed=4300053 frame=0/600 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-05 17:48:50 joint4_e30/on swap_T seed=4300053 frame=32/600 hist=2 policy=0.6s elapsed=18s
[decide] 2026-12-05 17:49:15 joint4_e30/on swap_T seed=4300053 frame=64/600 hist=3 policy=0.6s elapsed=43s
[decide] 2026-12-05 17:49:27 joint4_e30/on swap_T seed=4300053 frame=96/600 hist=3 policy=0.6s elapsed=55s
[decide] 2026-12-05 17:49:40 joint4_e30/on swap_T seed=4300053 frame=128/600 hist=3 policy=0.6s elapsed=68s
[decide] 2026-12-05 17:50:03 joint4_e30/on swap_T seed=4300053 frame=160/600 hist=3 policy=0.6s elapsed=91s
[decide] 2026-12-05 17:50:20 joint4_e30/on swap_T seed=4300053 frame=192/600 hist=3 policy=0.6s elapsed=108s
[decide] 2026-12-05 17:50:40 joint4_e30/on swap_T seed=4300053 frame=224/600 hist=3 policy=0.6s elapsed=128s
[decide] 2026-12-05 17:50:51 joint4_e30/on swap_T seed=4300053 frame=256/600 hist=3 policy=0.6s elapsed=139s
[closed-loop] 2026-12-05 17:51:03 done  joint4_e30/on swap_T seed=4300053 success=True targets=287/600 reward=1.0 lift=None  192s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            19     0.89  [0.69,0.97]         -    0.89      325        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 69 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c41desc-joint4-swapT-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 01:51:20 A40-c41desc-joint4-swapT-s4: DONE  swap_T/on n=50  prog=0.00
```

## A40-c41desc-joint4-swapT-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c41desc-joint4-swapT-report.log):
```
     T2: lifted True at 72 by right (max 19.5 cm), down at 283 z 0.758; to target 0.6 cm / 0.4 deg; to own start 17.5 cm
  seed 4300050: success 1; targets 289; grippers [1.0, 0.7]; start yaw diff 39.2
     T1: lifted True at 73 by left (max 19.4 cm), down at 176 z 0.76; to target 0.4 cm / 5.8 deg; to own start 18.4 cm
     T2: lifted True at 73 by right (max 21.9 cm), down at 283 z 0.758; to target 0.9 cm / 6.2 deg; to own start 17.9 cm
  seed 4300051: success 1; targets 285; grippers [1.0, 0.69]; start yaw diff 35.6
     T1: lifted True at 74 by left (max 19.5 cm), down at 175 z 0.76; to target 0.5 cm / 14.2 deg; to own start 18.2 cm
     T2: lifted True at 73 by right (max 24.2 cm), down at 279 z 0.758; to target 0.5 cm / 2.3 deg; to own start 17.5 cm
  seed 4300052: success 1; targets 291; grippers [1.0, 0.7]; start yaw diff 28.7
     T1: lifted True at 74 by left (max 20.5 cm), down at 173 z 0.76; to target 0.2 cm / 10.6 deg; to own start 18.3 cm
     T2: lifted True at 74 by right (max 19.8 cm), down at 285 z 0.758; to target 0.3 cm / 5.7 deg; to own start 18.1 cm
  seed 4300053: success 1; targets 287; grippers [1.0, 0.72]; start yaw diff 56.7
     T1: lifted True at 73 by left (max 24.1 cm), down at 170 z 0.76; to target 0.2 cm / 4.1 deg; to own start 18.2 cm
     T2: lifted True at 73 by right (max 19.5 cm), down at 281 z 0.758; to target 0.5 cm / 0.9 deg; to own start 18.1 cm
   47  success   e.g. seeds ['4300000', '4300001', '4300002', '4300003']
    3  POSE: both within 2.5 cm, an angle >= 15 deg off   e.g. seeds ['4300013', '4300026', '4300049']

SWAPT SPLIT: written outputs/fullft/SWAPT_SPLIT_joint4_e30.json

== swaptdiag:joint4_e30: back-at-own-start failures 0, successes 5
  SUCCESS 4300000: later T_block2 (right); at closest {"target": 261, "hand_to_other_start_cm": 0.4, "block_angle_to_required_deg": 9.2, "block_to_other_start_cm": 1.0, "block_above_own_start_cm": 7.7, "gripper": 0.41}; near the other start {"targets": 26, "min_angle_deg": 8.8}
  SUCCESS 4300001: later T_block2 (right); at closest {"target": 289, "hand_to_other_start_cm": 1.5, "block_angle_to_required_deg": 5.2, "block_to_other_start_cm": 0.3, "block_above_own_start_cm": 0.0, "gripper": 0.45}; near the other start {"targets": 26, "min_angle_deg": 4.9}
  SUCCESS 4300002: later T_block2 (right); at closest {"target": 270, "hand_to_other_start_cm": 0.1, "block_angle_to_required_deg": 9.4, "block_to_other_start_cm": 1.1, "block_above_own_start_cm": 7.6, "gripper": 0.41}; near the other start {"targets": 27, "min_angle_deg": 8.9}
  SUCCESS 4300003: later T_block2 (right); at closest {"target": 281, "hand_to_other_start_cm": 1.3, "block_angle_to_required_deg": 1.9, "block_to_other_start_cm": 0.1, "block_above_own_start_cm": 4.7, "gripper": 0.41}; near the other start {"targets": 25, "min_angle_deg": 1.7}
  SUCCESS 4300004: later T_block2 (right); at closest {"target": 278, "hand_to_other_start_cm": 0.7, "block_angle_to_required_deg": 7.0, "block_to_other_start_cm": 0.7, "block_above_own_start_cm": 5.3, "gripper": 0.41}; near the other start {"targets": 25, "min_angle_deg": 5.8}
DIAG 12: written outputs/fullft/SWAPT_DIAG12_joint4_e30.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c41desc-joint4-swapT-report.log):
```

[pool] 2026-12-06 01:51:13 exec A40-c41desc-joint4-swapT-report GPU None 
[pool] 2026-12-06 01:51:21 A40-c41desc-joint4-swapT-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c41desc-joint4-swapT-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c41desc-joint4-swapT-report.md
[queue5] 2026-12-06 01:52:09 A40-c41desc-joint4-swapT-report: PASS  rc=0
```

## A40-d18b-swapT_joint3_s18-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-s0.log):
```
[decide] 2026-12-05 17:54:07 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=96/600 hist=3 policy=0.5s elapsed=48s
[decide] 2026-12-05 17:54:18 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=128/600 hist=3 policy=0.5s elapsed=59s
[decide] 2026-12-05 17:54:29 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=160/600 hist=3 policy=0.5s elapsed=70s
[decide] 2026-12-05 17:54:44 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=192/600 hist=3 policy=0.5s elapsed=85s
[decide] 2026-12-05 17:55:05 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=224/600 hist=3 policy=0.5s elapsed=106s
[decide] 2026-12-05 17:55:15 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=256/600 hist=3 policy=0.5s elapsed=116s
[decide] 2026-12-05 17:55:25 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=288/600 hist=3 policy=0.5s elapsed=126s
[decide] 2026-12-05 17:55:35 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=320/600 hist=3 policy=0.5s elapsed=136s
[decide] 2026-12-05 17:55:45 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=352/600 hist=3 policy=0.6s elapsed=146s
[decide] 2026-12-05 17:56:00 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=384/600 hist=3 policy=0.6s elapsed=161s
[decide] 2026-12-05 17:56:22 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=416/600 hist=3 policy=0.5s elapsed=183s
[decide] 2026-12-05 17:56:36 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=448/600 hist=3 policy=0.6s elapsed=197s
[decide] 2026-12-05 17:56:46 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=480/600 hist=3 policy=0.6s elapsed=207s
[decide] 2026-12-05 17:56:56 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=512/600 hist=3 policy=0.5s elapsed=217s
[decide] 2026-12-05 17:57:06 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=544/600 hist=3 policy=0.6s elapsed=227s
[decide] 2026-12-05 17:57:16 swapT_joint3_s18_e30_from51/on swap_T seed=4300103 frame=576/600 hist=3 policy=0.6s elapsed=237s
[closed-loop] 2026-12-05 17:57:26 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300103 success=False targets=600/600 reward=0.0 lift=None  292s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            29     0.86  [0.69,0.95]         -    0.86      335        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 79 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 01:57:40 A40-d18b-swapT_joint3_s18-s0: DONE  swap_T/on n=29  prog=0.00
```

## A40-d18b-swapT_joint3_s18-s1 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-s1.log):
```
[decide] 2026-12-05 18:04:35 swapT_joint3_s18_e30_from51/on swap_T seed=4300099 frame=192/600 hist=3 policy=0.6s elapsed=94s
[decide] 2026-12-05 18:04:48 swapT_joint3_s18_e30_from51/on swap_T seed=4300099 frame=224/600 hist=3 policy=0.6s elapsed=107s
[decide] 2026-12-05 18:05:04 swapT_joint3_s18_e30_from51/on swap_T seed=4300099 frame=256/600 hist=3 policy=0.6s elapsed=122s
[decide] 2026-12-05 18:05:14 swapT_joint3_s18_e30_from51/on swap_T seed=4300099 frame=288/600 hist=3 policy=0.6s elapsed=133s
[closed-loop] 2026-12-05 18:05:18 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300099 success=True targets=293/600 reward=1.0 lift=None  176s
[closed-loop] 2026-12-05 18:05:18 start swapT_joint3_s18_e30_from51/on swap_T seed=4300104 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/swapT_joint3_s18_e30_from51/on/swap_T/seed_4300104
[decide] 2026-12-05 18:06:12 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=0/600 hist=0 policy=0.5s elapsed=12s
[decide] 2026-12-05 18:06:23 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=32/600 hist=2 policy=0.6s elapsed=23s
[decide] 2026-12-05 18:06:35 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=64/600 hist=3 policy=0.6s elapsed=35s
[decide] 2026-12-05 18:06:47 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=96/600 hist=3 policy=0.6s elapsed=47s
[decide] 2026-12-05 18:07:05 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=128/600 hist=3 policy=0.6s elapsed=64s
[decide] 2026-12-05 18:07:16 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=160/600 hist=3 policy=0.6s elapsed=76s
[decide] 2026-12-05 18:07:26 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=192/600 hist=3 policy=0.6s elapsed=86s
[decide] 2026-12-05 18:07:37 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=224/600 hist=3 policy=0.6s elapsed=97s
[decide] 2026-12-05 18:07:57 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=256/600 hist=3 policy=0.6s elapsed=117s
[decide] 2026-12-05 18:08:13 swapT_joint3_s18_e30_from51/on swap_T seed=4300104 frame=288/600 hist=3 policy=0.6s elapsed=133s
[closed-loop] 2026-12-05 18:08:16 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300104 success=True targets=292/600 reward=1.0 lift=None  179s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            43     0.86  [0.73,0.93]         -    0.86      336        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 93 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 02:08:33 A40-d18b-swapT_joint3_s18-s1: DONE  swap_T/on n=43  prog=0.00
```

## A40-d18b-swapT_joint3_s18-s2 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-s2.log):
```
[decide] 2026-12-05 18:06:01 swapT_joint3_s18_e30_from51/on swap_T seed=4300100 frame=192/600 hist=3 policy=0.6s elapsed=91s
[decide] 2026-12-05 18:06:17 swapT_joint3_s18_e30_from51/on swap_T seed=4300100 frame=224/600 hist=3 policy=0.6s elapsed=107s
[decide] 2026-12-05 18:06:27 swapT_joint3_s18_e30_from51/on swap_T seed=4300100 frame=256/600 hist=3 policy=0.6s elapsed=117s
[decide] 2026-12-05 18:06:38 swapT_joint3_s18_e30_from51/on swap_T seed=4300100 frame=288/600 hist=3 policy=0.6s elapsed=128s
[closed-loop] 2026-12-05 18:06:43 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300100 success=True targets=298/600 reward=1.0 lift=None  173s
[closed-loop] 2026-12-05 18:06:43 start swapT_joint3_s18_e30_from51/on swap_T seed=4300105 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/swapT_joint3_s18_e30_from51/on/swap_T/seed_4300105
[decide] 2026-12-05 18:07:29 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=0/600 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-05 18:07:42 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=32/600 hist=2 policy=0.6s elapsed=20s
[decide] 2026-12-05 18:08:01 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=64/600 hist=3 policy=0.6s elapsed=38s
[decide] 2026-12-05 18:08:18 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=96/600 hist=3 policy=0.6s elapsed=55s
[decide] 2026-12-05 18:08:29 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=128/600 hist=3 policy=0.6s elapsed=66s
[decide] 2026-12-05 18:08:40 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=160/600 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-05 18:08:55 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=192/600 hist=3 policy=0.6s elapsed=93s
[decide] 2026-12-05 18:09:10 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=224/600 hist=3 policy=0.6s elapsed=107s
[decide] 2026-12-05 18:09:20 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=256/600 hist=3 policy=0.6s elapsed=118s
[decide] 2026-12-05 18:09:31 swapT_joint3_s18_e30_from51/on swap_T seed=4300105 frame=288/600 hist=3 policy=0.6s elapsed=128s
[closed-loop] 2026-12-05 18:09:34 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300105 success=True targets=291/600 reward=1.0 lift=None  171s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            45     0.87  [0.74,0.94]         -    0.87      334        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 95 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 02:09:51 A40-d18b-swapT_joint3_s18-s2: DONE  swap_T/on n=45  prog=0.00
```

## A40-d18b-swapT_joint3_s18-s3 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-s3.log):
```
[decide] 2026-12-05 18:10:31 swapT_joint3_s18_e30_from51/on swap_T seed=4300101 frame=192/600 hist=3 policy=0.5s elapsed=71s
[decide] 2026-12-05 18:10:41 swapT_joint3_s18_e30_from51/on swap_T seed=4300101 frame=224/600 hist=3 policy=0.5s elapsed=82s
[decide] 2026-12-05 18:10:51 swapT_joint3_s18_e30_from51/on swap_T seed=4300101 frame=256/600 hist=3 policy=0.5s elapsed=92s
[decide] 2026-12-05 18:11:02 swapT_joint3_s18_e30_from51/on swap_T seed=4300101 frame=288/600 hist=3 policy=0.5s elapsed=102s
[closed-loop] 2026-12-05 18:11:07 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300101 success=True targets=299/600 reward=1.0 lift=None  147s
[closed-loop] 2026-12-05 18:11:07 start swapT_joint3_s18_e30_from51/on swap_T seed=4300106 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/swapT_joint3_s18_e30_from51/on/swap_T/seed_4300106
[decide] 2026-12-05 18:11:59 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=0/600 hist=0 policy=0.4s elapsed=6s
[decide] 2026-12-05 18:12:10 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=32/600 hist=2 policy=0.5s elapsed=17s
[decide] 2026-12-05 18:12:24 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=64/600 hist=3 policy=0.5s elapsed=30s
[decide] 2026-12-05 18:12:40 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=96/600 hist=3 policy=0.5s elapsed=46s
[decide] 2026-12-05 18:12:52 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=128/600 hist=3 policy=0.6s elapsed=58s
[decide] 2026-12-05 18:13:08 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=160/600 hist=3 policy=0.5s elapsed=75s
[decide] 2026-12-05 18:13:18 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=192/600 hist=3 policy=0.5s elapsed=85s
[decide] 2026-12-05 18:13:29 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=224/600 hist=3 policy=0.5s elapsed=96s
[decide] 2026-12-05 18:13:39 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=256/600 hist=3 policy=0.5s elapsed=106s
[decide] 2026-12-05 18:13:50 swapT_joint3_s18_e30_from51/on swap_T seed=4300106 frame=288/600 hist=3 policy=0.5s elapsed=116s
[closed-loop] 2026-12-05 18:13:53 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300106 success=True targets=294/600 reward=1.0 lift=None  166s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            48     0.85  [0.73,0.93]         -    0.85      338        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 98 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 02:14:10 A40-d18b-swapT_joint3_s18-s3: DONE  swap_T/on n=48  prog=0.00
```

## A40-d18b-swapT_joint3_s18-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-s4.log):
```
[decide] 2026-12-05 18:14:04 swapT_joint3_s18_e30_from51/on swap_T seed=4300102 frame=160/600 hist=3 policy=0.5s elapsed=69s
[decide] 2026-12-05 18:14:15 swapT_joint3_s18_e30_from51/on swap_T seed=4300102 frame=192/600 hist=3 policy=0.6s elapsed=79s
[decide] 2026-12-05 18:14:26 swapT_joint3_s18_e30_from51/on swap_T seed=4300102 frame=224/600 hist=3 policy=0.6s elapsed=90s
[decide] 2026-12-05 18:14:37 swapT_joint3_s18_e30_from51/on swap_T seed=4300102 frame=256/600 hist=3 policy=0.6s elapsed=101s
[closed-loop] 2026-12-05 18:14:55 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300102 success=True targets=285/600 reward=1.0 lift=None  162s
[closed-loop] 2026-12-05 18:14:55 start swapT_joint3_s18_e30_from51/on swap_T seed=4300107 target_limit=600 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/swapT_joint3_s18_e30_from51/on/swap_T/seed_4300107
[decide] 2026-12-05 18:15:48 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=0/600 hist=0 policy=0.5s elapsed=7s
[decide] 2026-12-05 18:15:59 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=32/600 hist=2 policy=0.6s elapsed=18s
[decide] 2026-12-05 18:16:11 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=64/600 hist=3 policy=0.6s elapsed=29s
[decide] 2026-12-05 18:16:23 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=96/600 hist=3 policy=0.6s elapsed=41s
[decide] 2026-12-05 18:16:33 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=128/600 hist=3 policy=0.5s elapsed=52s
[decide] 2026-12-05 18:16:45 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=160/600 hist=3 policy=0.6s elapsed=63s
[decide] 2026-12-05 18:16:55 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=192/600 hist=3 policy=0.6s elapsed=74s
[decide] 2026-12-05 18:17:06 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=224/600 hist=3 policy=0.6s elapsed=85s
[decide] 2026-12-05 18:17:17 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=256/600 hist=3 policy=0.6s elapsed=95s
[decide] 2026-12-05 18:17:27 swapT_joint3_s18_e30_from51/on swap_T seed=4300107 frame=288/600 hist=3 policy=0.6s elapsed=106s
[closed-loop] 2026-12-05 18:17:31 done  swapT_joint3_s18_e30_from51/on swap_T seed=4300107 success=True targets=293/600 reward=1.0 lift=None  156s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            50     0.94  [0.84,0.98]         -    0.94      310        -        -        -    0.6
swapT_joint3_s18_e30_from51/onswap_T            50     0.86  [0.74,0.93]         -    0.86      336        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p

[summary] 100 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 02:17:48 A40-d18b-swapT_joint3_s18-s4: DONE  swap_T/on n=50  prog=0.00
```

## A40-d18b-swapT_joint3_s18-report (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-report.log):
```
     T2: lifted True at 74 by right (max 20.1 cm), down at 286 z 0.758; to target 0.2 cm / 5.6 deg; to own start 18.2 cm
  seed 4300104: success 1; targets 292; grippers [1.0, 0.71]; start yaw diff 67.4
     T1: lifted True at 74 by left (max 19.8 cm), down at 175 z 0.76; to target 0.3 cm / 15.0 deg; to own start 18.3 cm
     T2: lifted True at 74 by right (max 20.4 cm), down at 286 z 0.758; to target 0.8 cm / 10.3 deg; to own start 18.3 cm
  seed 4300105: success 1; targets 291; grippers [1.0, 0.71]; start yaw diff 10.4
     T1: lifted True at 73 by left (max 19.6 cm), down at 176 z 0.76; to target 0.1 cm / 5.5 deg; to own start 18.0 cm
     T2: lifted True at 73 by right (max 22.6 cm), down at 285 z 0.758; to target 0.5 cm / 4.5 deg; to own start 18.0 cm
  seed 4300106: success 1; targets 294; grippers [1.0, 0.72]; start yaw diff 43.1
     T1: lifted True at 74 by left (max 20.4 cm), down at 175 z 0.76; to target 0.5 cm / 14.8 deg; to own start 18.1 cm
     T2: lifted True at 74 by right (max 19.8 cm), down at 288 z 0.758; to target 0.3 cm / 0.5 deg; to own start 17.8 cm
  seed 4300107: success 1; targets 293; grippers [1.0, 0.67]; start yaw diff 50.5
     T1: lifted True at 74 by left (max 19.9 cm), down at 175 z 0.76; to target 0.2 cm / 4.9 deg; to own start 18.0 cm
     T2: lifted True at 74 by right (max 22.1 cm), down at 287 z 0.758; to target 0.9 cm / 10.2 deg; to own start 18.0 cm
   43  success   e.g. seeds ['4300054', '4300057', '4300058', '4300059']
    7  POSE: both within 2.5 cm, an angle >= 15 deg off   e.g. seeds ['4300055', '4300083', '4300088', '4300089']

SWAPT SPLIT: written outputs/fullft/SWAPT_SPLIT_swapT_joint3_s18_e30_from51.json

== swaptdiag:swapT_joint3_s18_e30_from51: back-at-own-start failures 0, successes 5
  SUCCESS 4300054: later T_block2 (right); at closest {"target": 277, "hand_to_other_start_cm": 1.0, "block_angle_to_required_deg": 4.8, "block_to_other_start_cm": 0.3, "block_above_own_start_cm": 4.4, "gripper": 0.41}; near the other start {"targets": 24, "min_angle_deg": 3.8}
  SUCCESS 4300057: later T_block2 (right); at closest {"target": 271, "hand_to_other_start_cm": 0.7, "block_angle_to_required_deg": 6.3, "block_to_other_start_cm": 0.8, "block_above_own_start_cm": 7.8, "gripper": 0.41}; near the other start {"targets": 26, "min_angle_deg": 6.0}
  SUCCESS 4300058: later T_block2 (right); at closest {"target": 279, "hand_to_other_start_cm": 0.9, "block_angle_to_required_deg": 4.8, "block_to_other_start_cm": 0.3, "block_above_own_start_cm": 6.2, "gripper": 0.41}; near the other start {"targets": 25, "min_angle_deg": 3.7}
  SUCCESS 4300059: later T_block2 (right); at closest {"target": 284, "hand_to_other_start_cm": 1.0, "block_angle_to_required_deg": 7.3, "block_to_other_start_cm": 0.1, "block_above_own_start_cm": 3.6, "gripper": 0.42}; near the other start {"targets": 25, "min_angle_deg": 6.2}
  SUCCESS 4300060: later T_block2 (right); at closest {"target": 266, "hand_to_other_start_cm": 1.5, "block_angle_to_required_deg": 9.2, "block_to_other_start_cm": 1.2, "block_above_own_start_cm": 7.6, "gripper": 0.41}; near the other start {"targets": 26, "min_angle_deg": 8.8}
DIAG 12: written outputs/fullft/SWAPT_DIAG12_swapT_joint3_s18_e30_from51.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-d18b-swapT_joint3_s18-report.log):
```

[pool] 2026-12-06 02:17:49 exec A40-d18b-swapT_joint3_s18-report GPU None 
[pool] 2026-12-06 02:17:59 A40-d18b-swapT_joint3_s18-report: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-d18b-swapT_joint3_s18-report.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d18b-swapT_joint3_s18-report.md
[queue5] 2026-12-06 02:18:50 A40-d18b-swapT_joint3_s18-report: PASS  rc=0
```

## A40-c47-gen-ranking (done, attempt 3, GPU 5)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 1,
  "time": "2026-12-06 02:12:21",
  "why": "rc=1: missing file"
 },
 {
  "attempt": 2,
  "gpu": 2,
  "time": "2026-12-06 15:40:08",
  "why": "stalled: nothing written for 120 min"
 },
 {
  "attempt": 3,
  "gpu": 5,
  "time": "2026-12-06 20:17:47",
  "why": "stalled: nothing written for 120 min"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-gen-ranking.log):
```
FileNotFoundError: [Errno 2] No such file or directory: '/workspace/FastWAM-memory2/outputs/memory_v2/press/dense_blocks_ranking_try_v1/IDENTITY.json'
[tgen] 2026-12-05 18:12:21 blocks_ranking_try: card 8's render gate (background): exit 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/GEN_CHECK_RENDER.json'
[tgen] 2026-12-05 18:12:21 blocks_ranking_try: RENDER GATE FAIL: nothing generated, cached or uploaded (report)
[tgen] 2026-12-05 18:12:21 finished, exit code 1; log /workspace/FastWAM-memory2/outputs/fullft/TASK_GEN_blocks_ranking_try_20261205_1748.txt

[queue5] 2026-12-06 13:36:06 $ bash -c cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES TASK=blocks_ranking_try START=41000000 N=400 CHUNK_REST_MIN=0 bash scripts/fullft/task_gen_5090.sh
[tgen] 2026-12-06 05:36:08 blocks_ranking_try: checkout 2e4f3a7 card 47 ranking generation on the A40: fetch the off; GPU 2; seeds from 41000000, 400 scenes
[tgen] 2026-12-06 05:36:08 blocks_ranking_try: build prerequisites: ok /restore-tmp/dense_joint_v1/common.py MISSING /workspace/FastWAM-memory2/outputs/s1_dense_joint_h100_v1/IDENTITY.json 
xargs: echo: terminated by signal 13
[tgen] dense_blocks_ranking_try_v1/IDENTITY.json fetched from the cache relay, sha256 514dfbe88637 as in its manifest -> /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/official_IDENTITY.json
[gencheck] episode 0: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [1027, 1030]; instruction same True
[gencheck] episode 1: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [1951, 1960]; instruction same True
[gencheck] episode 2: PASS; cam 0 mean 0.0 >8 0.0; cam 1 mean 0.0 >8 0.0; cam 2 mean 0.0 >8 0.0 (away 0.0, 0.0, 0.0); frames [1949, 1954]; instruction same True
GEN CHECK (background) PASS
[tgen] 2026-12-06 05:36:17 blocks_ranking_try: card 8's render gate (background): exit 0
[tgen] 2026-12-06 05:36:17 blocks_ranking_try: training scenes: up to 50 of 400 from seed 41000000

[queue5] 2026-12-06 18:13:06 $ bash -c cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES TASK=blocks_ranking_try START=41000000 N=400 CHUNK_REST_MIN=0 bash scripts/fullft/task_gen_5090.sh
[tgen] 2026-12-06 10:13:06 blocks_ranking_try: checkout e40d52b task_gen_5090.sh: the build-prerequisite line checke; GPU 5; seeds from 41000000, 400 scenes
[tgen] 2026-12-06 10:13:06 blocks_ranking_try: build prerequisites: ok /restore-tmp/dense_joint_v1/common.py ok /workspace/FastWAM/outputs/s1_dense_joint_h100_v1/IDENTITY.json 
xargs: echo: terminated by signal 13
[tgen] 2026-12-06 10:13:06 blocks_ranking_try: training scenes: up to 66 of 400 from seed 41000000
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c47-gen-ranking.log):
```
[pool] 2026-12-06 13:36:06 A40-c47-gen-ranking: start (attempt 2/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-gen-ranking.log
[pool] 2026-12-06 15:40:08 A40-c47-gen-ranking: attempt 2 failed (stalled: nothing written for 120 min); retry after 15:50 on any empty GPU

[pool] 2026-12-06 18:12:58 exec A40-c47-gen-ranking GPU 5 
[pool] 2026-12-06 18:13:06 A40-c47-gen-ranking: start (attempt 3/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-gen-ranking.log
[pool] 2026-12-06 20:17:47 A40-c47-gen-ranking: attempt 3 failed (stalled: nothing written for 120 min); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c47-gen-ranking.md
[queue5] 2026-12-06 20:17:55 A40-c47-gen-ranking: ERROR  rc=-13
```

## A40-c47-gen-ranking-2 (running, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-gen-ranking-2.log):
```
[tgen] 2026-12-06 13:49:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 48 hdf5
[tgen] 2026-12-06 13:59:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 50 hdf5
[tgen] 2026-12-06 14:09:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 51 hdf5
[tgen] 2026-12-06 14:19:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 53 hdf5
[tgen] 2026-12-06 14:29:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 55 hdf5
[tgen] 2026-12-06 14:39:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 56 hdf5
[tgen] 2026-12-06 14:49:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 58 hdf5
[tgen] 2026-12-06 14:59:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 61 hdf5
[tgen] 2026-12-06 15:09:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 64 hdf5
[tgen] 2026-12-06 15:19:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 65 hdf5
[tgen] 2026-12-06 15:29:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 68 hdf5
[tgen] 2026-12-06 15:39:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 70 hdf5
[tgen] 2026-12-06 15:49:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 73 hdf5
[tgen] 2026-12-06 15:59:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 76 hdf5
[tgen] 2026-12-06 16:09:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 78 hdf5
[tgen] 2026-12-06 16:19:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 79 hdf5
[tgen] 2026-12-06 16:29:13 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 81 hdf5
[tgen] 2026-12-06 16:37:16 blocks_ranking_try: training gen exit 0; 84 hdf5
[tgen] 2026-12-06 16:37:16 blocks_ranking_try: rest 0 min
[tgen] 2026-12-06 16:37:16 blocks_ranking_try: training scenes: up to 134 of 400 from seed 41000000
[tgen] 2026-12-06 16:47:16 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 84 hdf5
[tgen] 2026-12-06 16:57:16 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 84 hdf5
[tgen] 2026-12-06 17:07:16 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 85 hdf5
[tgen] 2026-12-06 17:17:16 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 87 hdf5
[tgen] 2026-12-06 17:27:16 blocks_ranking_try: generating into /workspace/FastWAM-memory2/outputs/fullft/gen_blocks_ranking_try/train: 88 hdf5
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c47-gen-ranking-2.log):
```

[pool] 2026-12-06 20:19:04 exec A40-c47-gen-ranking-2 GPU 4 
[pool] 2026-12-06 20:19:12 A40-c47-gen-ranking-2: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-gen-ranking-2.log
```

## A40-v23-rank_joint4-e10-rank-s4 (done, attempt 2, GPU 3)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 0,
  "time": "2026-12-06 03:05:47",
  "why": "4 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s4.log):
```
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2646 episodes, 7 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300065/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300075/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300077/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300085/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300087/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300096/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300098/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 14:37:30 A40-v23-rank_joint4-e10-rank-s4: DONE  blocks_ranking_try/on n=72  prog=0.00; errors=7
```

## A40-v23-rank_joint4-e10-rank-s5 (done, attempt 2, GPU 5)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 2,
  "time": "2026-12-06 03:05:58",
  "why": "7 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s5.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2669 episodes, 1 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300098/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 15:31:42 A40-v23-rank_joint4-e10-rank-s5: DONE  blocks_ranking_try/on n=89  prog=0.00; errors=1
```

## A40-v23-rank_joint4-e10-rank-s6 (done, attempt 2, GPU 4)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 5,
  "time": "2026-12-06 03:05:47",
  "why": "4 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s6.log):
```
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2657 episodes, 5 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300077/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300085/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300087/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300096/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300098/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 14:53:27 A40-v23-rank_joint4-e10-rank-s6: DONE  blocks_ranking_try/on n=78  prog=0.00; errors=4
```

## A40-v23-rank_joint4-e10-rank-s7 (done, attempt 2, GPU 6)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 1,
  "time": "2026-12-06 03:05:54",
  "why": "6 episodes ended with ERROR.json (re-run retries only those)"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s7.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2673 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 15:40:11 A40-v23-rank_joint4-e10-rank-s7: DONE  blocks_ranking_try/on n=93  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s8.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2676 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 16:10:10 A40-v23-rank_joint4-e10-rank-s8: DONE  blocks_ranking_try/on n=96  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s9 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s9.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2680 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-06 16:59:39 A40-v23-rank_joint4-e10-rank-s9: DONE  blocks_ranking_try/on n=100  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s0 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s0.log):
```
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2660 episodes, 4 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300085/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300087/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300096/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
   ERROR /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rank_joint4_e10/on/blocks_ranking_try/seed_4300098/ERROR.json: fused-env/lib/python3.10/site-packages/curobo/types/math.py", line 215, in from_list\n    position = torch.as_tensor(\n  File "/opt/rmbench-fused-env/lib/python3.10/site-packages/torch/cuda/__init__.py", line 319, in _lazy_init\n    torch._C._cuda_init()\nRuntimeError: No CUDA GPUs are available\n')
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 14:54:42 A40-v23-rank_joint4-e10-rearr-s0: DONE  rearrange_blocks/on n=10  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s1 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s1.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2716 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 18:56:08 A40-v23-rank_joint4-e10-rearr-s1: DONE  rearrange_blocks/on n=46  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s2.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2717 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 18:57:19 A40-v23-rank_joint4-e10-rearr-s2: DONE  rearrange_blocks/on n=47  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s3.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2721 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:01:22 A40-v23-rank_joint4-e10-rearr-s3: DONE  rearrange_blocks/on n=51  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s4.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2735 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:11:43 A40-v23-rank_joint4-e10-rearr-s4: DONE  rearrange_blocks/on n=65  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s5 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s5.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2742 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:17:09 A40-v23-rank_joint4-e10-rearr-s5: DONE  rearrange_blocks/on n=72  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s6.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2772 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:38:18 A40-v23-rank_joint4-e10-rearr-s6: DONE  rearrange_blocks/on n=96  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s7.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2777 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:41:10 A40-v23-rank_joint4-e10-rearr-s7: DONE  rearrange_blocks/on n=99  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s8 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s8.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2778 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:41:29 A40-v23-rank_joint4-e10-rearr-s8: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rank_joint4-e10-rearr-s9 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rearr-s9.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2776 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 19:40:13 A40-v23-rank_joint4-e10-rearr-s9: DONE  rearrange_blocks/on n=98  prog=0.00
```

## A40-V23-DESC-c46e10-rank (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-DESC-c46e10-rank.log):
```

[queue5] 2026-12-06 18:41:20 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v22_verdict.py desc blocks_ranking_try v20:ranking_v3a_e30 v23:rank_joint4_e10 --name=c46e10rank
{"run": "plan v22 described: v23:rank_joint4_e10 beside v20:ranking_v3a_e30 (blocks_ranking_try)", "reference": "v20:ranking_v3a_e30", "reference_success": 91, "items": {"v23:rank_joint4_e10": {"finished": 100, "success": 55, "against_reference": {"scenes": 100, "new": 55, "ref": 91, "D": -0.36, "ci95": [-0.47, -0.25], "only_new": 4, "only_ref": 40}}}, "verdict": "DESCRIBED"}
V22 DESC c46e10rank: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-DESC-c46e10-rank.log):
```

[pool] 2026-12-06 18:41:12 exec A40-V23-DESC-c46e10-rank GPU None 
[pool] 2026-12-06 18:41:20 A40-V23-DESC-c46e10-rank: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-DESC-c46e10-rank.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-DESC-c46e10-rank.md
[queue5] 2026-12-06 18:41:28 A40-V23-DESC-c46e10-rank: PASS  rc=0
```

## A40-V23-DESC-c46e10-rearr (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-DESC-c46e10-rearr.log):
```

[queue5] 2026-12-06 19:42:03 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v22_verdict.py desc rearrange_blocks v22:rearr_joint3_e30 v23:rank_joint4_e10 --name=c46e10rearr
{"run": "plan v22 described: v23:rank_joint4_e10 beside v22:rearr_joint3_e30 (rearrange_blocks)", "reference": "v22:rearr_joint3_e30", "reference_success": 96, "items": {"v23:rank_joint4_e10": {"finished": 100, "success": 79, "against_reference": {"scenes": 100, "new": 79, "ref": 96, "D": -0.17, "ci95": [-0.25, -0.09], "only_new": 2, "only_ref": 19}, "classes": {"success": 79, "pressed twice or more (after step 1 was complete)": 16, "never pressed: block1 placed on the empty mat": 4, "stage 1, then moved block1 again (which-block error)": 1}}}, "verdict": "DESCRIBED"}
V22 DESC c46e10rearr: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-DESC-c46e10-rearr.log):
```

[pool] 2026-12-06 19:41:55 exec A40-V23-DESC-c46e10-rearr GPU None 
[pool] 2026-12-06 19:42:03 A40-V23-DESC-c46e10-rearr: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-DESC-c46e10-rearr.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-DESC-c46e10-rearr.md
[queue5] 2026-12-06 19:42:56 A40-V23-DESC-c46e10-rearr: PASS  rc=0
```

## A40-STEPA-table-v2 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-STEPA-table-v2.log):
```
swap_blocks|ar2_v3c_e30|v20: 100/100
swap_blocks|ar_2task_e10|lc: 6/100
swap_blocks|ar_2task_e10|stepa: 6/100
swap_blocks|ar_2task_e20|lc: 41/100
swap_blocks|ar_2task_e20|stepa: 41/100
swap_blocks|ar_2task_e30_e1airgrasp_hid|e1: 32/50
swap_blocks|ar_2task_e30_e1airgrasp_vis|e1: 32/50
swap_blocks|ar_2task_e30_e1fidget_hid|e1: 35/50
swap_blocks|ar_2task_e30_e1fidget_vis|e1: 32/50
swap_blocks|ar_2task_e30_e1pause_hid|e1: 33/50
swap_blocks|ar_2task_e30_e1pause_vis|e1: 32/50
swap_blocks|ar_2task_e30|g1: 56/100
swap_blocks|ar_2task_e30|r2: 55/100
swap_blocks|d1_w_e30_smoke|d1smoke: 1/1
swap_blocks|d1_w_e30|d1: 61/100
swap_blocks|d1_w_e30|r2: 59/100
swap_blocks|d1_wn_e30_smoke|d1smoke: 0/1
swap_blocks|d1_wn_e30|d1: 61/100
swap_blocks|d1_wn_e30|r2: 68/100
swap_blocks|joint4_e30|v23: 99/100
swap_blocks|joint4p_e30|v23: 99/100
swap_blocks|rearr_joint3_e30|v22: 99/100
swap_blocks|swapT_joint3_e30|v20: 100/100
swap_blocks|swapT_joint3_s18_e30|v22: 99/100
STEPA TABLE: 348 rows, 34 stage rows -> outputs/fullft/STEPA_TABLE.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-STEPA-table-v2.log):
```

[pool] 2026-12-06 22:41:27 exec A40-STEPA-table-v2 GPU None 
[pool] 2026-12-06 22:41:34 A40-STEPA-table-v2: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-STEPA-table-v2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-STEPA-table-v2.md
[queue5] 2026-12-06 23:20:28 A40-STEPA-table-v2: PASS  rc=0
```

## A40-v23-press_g400-e5-press-s7 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s7.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2793 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s7.log):
```

[pool] 2026-12-06 19:13:25 exec A40-v23-press_g400-e5-press-s7 GPU 4 
[pool] 2026-12-06 19:13:35 A40-v23-press_g400-e5-press-s7: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s7.md
[queue5] 2026-12-06 20:20:12 A40-v23-press_g400-e5-press-s7: DONE  press_button/on n=93 pressed=93 n1_correct=58 n2_correct=51 confirmed=93 count_correct=36 success=36 prog=0.56
```

## A40-v23-press_g400-e5-press-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s8.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2798 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s8.log):
```

[pool] 2026-12-06 19:18:35 exec A40-v23-press_g400-e5-press-s8 GPU 7 
[pool] 2026-12-06 19:18:44 A40-v23-press_g400-e5-press-s8: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s8.md
[queue5] 2026-12-06 20:37:39 A40-v23-press_g400-e5-press-s8: DONE  press_button/on n=98 pressed=98 n1_correct=62 n2_correct=53 confirmed=98 count_correct=37 success=37 prog=0.55
```

## A40-v23-press_g400-e5-press-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s9.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      58       4        9  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on 100    28      55       5       12  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    29      62       4        5  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on 100    26      52       7       15  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on 100    31      61       2        6  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on 100    31      64       2        3  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on 100    22      11      25       42  0.029

[summary] 2800 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s9.log):
```

[pool] 2026-12-06 19:33:32 exec A40-v23-press_g400-e5-press-s9 GPU 3 
[pool] 2026-12-06 19:33:40 A40-v23-press_g400-e5-press-s9: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s9.md
[queue5] 2026-12-06 20:52:18 A40-v23-press_g400-e5-press-s9: DONE  press_button/on n=100 pressed=100 n1_correct=63 n2_correct=53 confirmed=100 count_correct=37 success=37 prog=0.55
```

## A40-v23off-press_g400-e10-press-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s0.log):
```
[decide] 2026-12-06 13:11:17 press_g400_e10_off/on press_button seed=4300045 frame=896/1500 hist=3 policy=0.6s elapsed=324s
[decide] 2026-12-06 13:11:27 press_g400_e10_off/on press_button seed=4300045 frame=928/1500 hist=3 policy=0.6s elapsed=334s
[decide] 2026-12-06 13:11:37 press_g400_e10_off/on press_button seed=4300045 frame=960/1500 hist=3 policy=0.6s elapsed=343s
[decide] 2026-12-06 13:11:46 press_g400_e10_off/on press_button seed=4300045 frame=992/1500 hist=3 policy=0.6s elapsed=353s
[decide] 2026-12-06 13:11:58 press_g400_e10_off/on press_button seed=4300045 frame=1024/1500 hist=3 policy=0.6s elapsed=365s
[decide] 2026-12-06 13:12:12 press_g400_e10_off/on press_button seed=4300045 frame=1056/1500 hist=3 policy=0.6s elapsed=379s
[decide] 2026-12-06 13:12:22 press_g400_e10_off/on press_button seed=4300045 frame=1088/1500 hist=3 policy=0.6s elapsed=389s
[decide] 2026-12-06 13:12:32 press_g400_e10_off/on press_button seed=4300045 frame=1120/1500 hist=3 policy=0.6s elapsed=399s
[decide] 2026-12-06 13:12:42 press_g400_e10_off/on press_button seed=4300045 frame=1152/1500 hist=3 policy=0.6s elapsed=409s
[decide] 2026-12-06 13:12:54 press_g400_e10_off/on press_button seed=4300045 frame=1184/1500 hist=3 policy=0.6s elapsed=421s
[decide] 2026-12-06 13:13:09 press_g400_e10_off/on press_button seed=4300045 frame=1216/1500 hist=3 policy=0.6s elapsed=436s
[decide] 2026-12-06 13:13:19 press_g400_e10_off/on press_button seed=4300045 frame=1248/1500 hist=3 policy=0.6s elapsed=446s
[decide] 2026-12-06 13:13:29 press_g400_e10_off/on press_button seed=4300045 frame=1280/1500 hist=3 policy=0.6s elapsed=456s
[decide] 2026-12-06 13:13:39 press_g400_e10_off/on press_button seed=4300045 frame=1312/1500 hist=3 policy=0.6s elapsed=466s
[decide] 2026-12-06 13:13:49 press_g400_e10_off/on press_button seed=4300045 frame=1344/1500 hist=3 policy=0.6s elapsed=476s
[decide] 2026-12-06 13:13:58 press_g400_e10_off/on press_button seed=4300045 frame=1376/1500 hist=3 policy=0.6s elapsed=485s
[decide] 2026-12-06 13:14:08 press_g400_e10_off/on press_button seed=4300045 frame=1408/1500 hist=3 policy=0.6s elapsed=495s
[decide] 2026-12-06 13:14:18 press_g400_e10_off/on press_button seed=4300045 frame=1440/1500 hist=3 policy=0.6s elapsed=505s
[decide] 2026-12-06 13:14:28 press_g400_e10_off/on press_button seed=4300045 frame=1472/1500 hist=3 policy=0.6s elapsed=515s
[closed-loop] 2026-12-06 13:14:40 done  press_g400_e10_off/on press_button seed=4300045 success=False targets=1500/1500 reward=0.0 lift=None  566s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
press_g400_e10_off/on   press_button      42     0.00  [0.00,0.08]         -    0.00     1500        -        -        -    0.6

[summary] 42 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23off-press_g400-e10-press-s0.log):
```

[pool] 2026-12-06 19:40:00 exec A40-v23off-press_g400-e10-press-s0 GPU 2 
[pool] 2026-12-06 19:40:07 A40-v23off-press_g400-e10-press-s0: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s0.md
[queue5] 2026-12-06 21:17:07 A40-v23off-press_g400-e10-press-s0: DONE  press_button/on n=42 pressed=42 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
```

## A40-v23off-press_g400-e10-press-s1 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s1.log):
```
[decide] 2026-12-06 13:13:37 press_g400_e10_off/on press_button seed=4300046 frame=896/1500 hist=3 policy=0.6s elapsed=315s
[decide] 2026-12-06 13:13:47 press_g400_e10_off/on press_button seed=4300046 frame=928/1500 hist=3 policy=0.6s elapsed=325s
[decide] 2026-12-06 13:13:57 press_g400_e10_off/on press_button seed=4300046 frame=960/1500 hist=3 policy=0.6s elapsed=335s
[decide] 2026-12-06 13:14:07 press_g400_e10_off/on press_button seed=4300046 frame=992/1500 hist=3 policy=0.6s elapsed=345s
[decide] 2026-12-06 13:14:17 press_g400_e10_off/on press_button seed=4300046 frame=1024/1500 hist=3 policy=0.6s elapsed=355s
[decide] 2026-12-06 13:14:27 press_g400_e10_off/on press_button seed=4300046 frame=1056/1500 hist=3 policy=0.6s elapsed=365s
[decide] 2026-12-06 13:14:38 press_g400_e10_off/on press_button seed=4300046 frame=1088/1500 hist=3 policy=0.6s elapsed=376s
[decide] 2026-12-06 13:14:47 press_g400_e10_off/on press_button seed=4300046 frame=1120/1500 hist=3 policy=0.6s elapsed=386s
[decide] 2026-12-06 13:14:58 press_g400_e10_off/on press_button seed=4300046 frame=1152/1500 hist=3 policy=0.6s elapsed=396s
[decide] 2026-12-06 13:15:08 press_g400_e10_off/on press_button seed=4300046 frame=1184/1500 hist=3 policy=0.6s elapsed=406s
[decide] 2026-12-06 13:15:18 press_g400_e10_off/on press_button seed=4300046 frame=1216/1500 hist=3 policy=0.6s elapsed=416s
[decide] 2026-12-06 13:15:28 press_g400_e10_off/on press_button seed=4300046 frame=1248/1500 hist=3 policy=0.6s elapsed=426s
[decide] 2026-12-06 13:15:38 press_g400_e10_off/on press_button seed=4300046 frame=1280/1500 hist=3 policy=0.6s elapsed=436s
[decide] 2026-12-06 13:15:47 press_g400_e10_off/on press_button seed=4300046 frame=1312/1500 hist=3 policy=0.6s elapsed=446s
[decide] 2026-12-06 13:15:57 press_g400_e10_off/on press_button seed=4300046 frame=1344/1500 hist=3 policy=0.6s elapsed=456s
[decide] 2026-12-06 13:16:07 press_g400_e10_off/on press_button seed=4300046 frame=1376/1500 hist=3 policy=0.6s elapsed=465s
[decide] 2026-12-06 13:16:20 press_g400_e10_off/on press_button seed=4300046 frame=1408/1500 hist=3 policy=0.6s elapsed=478s
[decide] 2026-12-06 13:16:35 press_g400_e10_off/on press_button seed=4300046 frame=1440/1500 hist=3 policy=0.6s elapsed=493s
[decide] 2026-12-06 13:16:44 press_g400_e10_off/on press_button seed=4300046 frame=1472/1500 hist=3 policy=0.6s elapsed=503s
[closed-loop] 2026-12-06 13:16:57 done  press_g400_e10_off/on press_button seed=4300046 success=False targets=1500/1500 reward=0.0 lift=None  565s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
press_g400_e10_off/on   press_button      45     0.00  [0.00,0.08]         -    0.00     1500        -        -        -    0.6

[summary] 45 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23off-press_g400-e10-press-s1.log):
```

[pool] 2026-12-06 19:41:55 exec A40-v23off-press_g400-e10-press-s1 GPU 6 
[pool] 2026-12-06 19:42:04 A40-v23off-press_g400-e10-press-s1: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s1.md
[queue5] 2026-12-06 21:19:35 A40-v23off-press_g400-e10-press-s1: DONE  press_button/on n=45 pressed=45 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
```

## A40-v23off-press_g400-e10-press-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s2.log):
```
[decide] 2026-12-06 13:13:58 press_g400_e10_off/on press_button seed=4300047 frame=896/1500 hist=3 policy=0.6s elapsed=304s
[decide] 2026-12-06 13:14:08 press_g400_e10_off/on press_button seed=4300047 frame=928/1500 hist=3 policy=0.6s elapsed=313s
[decide] 2026-12-06 13:14:18 press_g400_e10_off/on press_button seed=4300047 frame=960/1500 hist=3 policy=0.6s elapsed=323s
[decide] 2026-12-06 13:14:28 press_g400_e10_off/on press_button seed=4300047 frame=992/1500 hist=3 policy=0.6s elapsed=333s
[decide] 2026-12-06 13:14:38 press_g400_e10_off/on press_button seed=4300047 frame=1024/1500 hist=3 policy=0.6s elapsed=343s
[decide] 2026-12-06 13:14:47 press_g400_e10_off/on press_button seed=4300047 frame=1056/1500 hist=3 policy=0.6s elapsed=353s
[decide] 2026-12-06 13:14:57 press_g400_e10_off/on press_button seed=4300047 frame=1088/1500 hist=3 policy=0.6s elapsed=362s
[decide] 2026-12-06 13:15:07 press_g400_e10_off/on press_button seed=4300047 frame=1120/1500 hist=3 policy=0.6s elapsed=372s
[decide] 2026-12-06 13:15:17 press_g400_e10_off/on press_button seed=4300047 frame=1152/1500 hist=3 policy=0.6s elapsed=382s
[decide] 2026-12-06 13:15:27 press_g400_e10_off/on press_button seed=4300047 frame=1184/1500 hist=3 policy=0.6s elapsed=392s
[decide] 2026-12-06 13:15:36 press_g400_e10_off/on press_button seed=4300047 frame=1216/1500 hist=3 policy=0.6s elapsed=401s
[decide] 2026-12-06 13:15:46 press_g400_e10_off/on press_button seed=4300047 frame=1248/1500 hist=3 policy=0.6s elapsed=411s
[decide] 2026-12-06 13:15:56 press_g400_e10_off/on press_button seed=4300047 frame=1280/1500 hist=3 policy=0.6s elapsed=421s
[decide] 2026-12-06 13:16:06 press_g400_e10_off/on press_button seed=4300047 frame=1312/1500 hist=3 policy=0.6s elapsed=431s
[decide] 2026-12-06 13:16:18 press_g400_e10_off/on press_button seed=4300047 frame=1344/1500 hist=3 policy=0.6s elapsed=443s
[decide] 2026-12-06 13:16:32 press_g400_e10_off/on press_button seed=4300047 frame=1376/1500 hist=3 policy=0.6s elapsed=457s
[decide] 2026-12-06 13:16:42 press_g400_e10_off/on press_button seed=4300047 frame=1408/1500 hist=3 policy=0.6s elapsed=467s
[decide] 2026-12-06 13:16:52 press_g400_e10_off/on press_button seed=4300047 frame=1440/1500 hist=3 policy=0.6s elapsed=477s
[decide] 2026-12-06 13:17:07 press_g400_e10_off/on press_button seed=4300047 frame=1472/1500 hist=3 policy=0.6s elapsed=492s
[closed-loop] 2026-12-06 13:17:29 done  press_g400_e10_off/on press_button seed=4300047 success=False targets=1500/1500 reward=0.0 lift=None  559s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
press_g400_e10_off/on   press_button      46     0.00  [0.00,0.08]         -    0.00     1500        -        -        -    0.6

[summary] 46 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23off-press_g400-e10-press-s2.log):
```

[pool] 2026-12-06 19:42:33 exec A40-v23off-press_g400-e10-press-s2 GPU 0 
[pool] 2026-12-06 19:42:42 A40-v23off-press_g400-e10-press-s2: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s2.md
[queue5] 2026-12-06 21:20:08 A40-v23off-press_g400-e10-press-s2: DONE  press_button/on n=46 pressed=46 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
```

## A40-v23off-press_g400-e10-press-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s3.log):
```
[decide] 2026-12-06 13:12:36 press_g400_e10_off/on press_button seed=4300048 frame=896/1500 hist=3 policy=0.6s elapsed=312s
[decide] 2026-12-06 13:12:47 press_g400_e10_off/on press_button seed=4300048 frame=928/1500 hist=3 policy=0.6s elapsed=323s
[decide] 2026-12-06 13:13:02 press_g400_e10_off/on press_button seed=4300048 frame=960/1500 hist=3 policy=0.6s elapsed=338s
[decide] 2026-12-06 13:13:11 press_g400_e10_off/on press_button seed=4300048 frame=992/1500 hist=3 policy=0.6s elapsed=348s
[decide] 2026-12-06 13:13:21 press_g400_e10_off/on press_button seed=4300048 frame=1024/1500 hist=3 policy=0.6s elapsed=357s
[decide] 2026-12-06 13:13:30 press_g400_e10_off/on press_button seed=4300048 frame=1056/1500 hist=3 policy=0.6s elapsed=367s
[decide] 2026-12-06 13:13:40 press_g400_e10_off/on press_button seed=4300048 frame=1088/1500 hist=3 policy=0.6s elapsed=376s
[decide] 2026-12-06 13:13:49 press_g400_e10_off/on press_button seed=4300048 frame=1120/1500 hist=3 policy=0.6s elapsed=386s
[decide] 2026-12-06 13:13:59 press_g400_e10_off/on press_button seed=4300048 frame=1152/1500 hist=3 policy=0.6s elapsed=395s
[decide] 2026-12-06 13:14:08 press_g400_e10_off/on press_button seed=4300048 frame=1184/1500 hist=3 policy=0.6s elapsed=405s
[decide] 2026-12-06 13:14:18 press_g400_e10_off/on press_button seed=4300048 frame=1216/1500 hist=3 policy=0.6s elapsed=414s
[decide] 2026-12-06 13:14:27 press_g400_e10_off/on press_button seed=4300048 frame=1248/1500 hist=3 policy=0.6s elapsed=423s
[decide] 2026-12-06 13:14:37 press_g400_e10_off/on press_button seed=4300048 frame=1280/1500 hist=3 policy=0.6s elapsed=433s
[decide] 2026-12-06 13:14:46 press_g400_e10_off/on press_button seed=4300048 frame=1312/1500 hist=3 policy=0.6s elapsed=443s
[decide] 2026-12-06 13:14:56 press_g400_e10_off/on press_button seed=4300048 frame=1344/1500 hist=3 policy=0.6s elapsed=452s
[decide] 2026-12-06 13:15:05 press_g400_e10_off/on press_button seed=4300048 frame=1376/1500 hist=3 policy=0.6s elapsed=462s
[decide] 2026-12-06 13:15:15 press_g400_e10_off/on press_button seed=4300048 frame=1408/1500 hist=3 policy=0.6s elapsed=471s
[decide] 2026-12-06 13:15:25 press_g400_e10_off/on press_button seed=4300048 frame=1440/1500 hist=3 policy=0.6s elapsed=481s
[decide] 2026-12-06 13:15:34 press_g400_e10_off/on press_button seed=4300048 frame=1472/1500 hist=3 policy=0.6s elapsed=490s
[closed-loop] 2026-12-06 13:15:46 done  press_g400_e10_off/on press_button seed=4300048 success=False targets=1500/1500 reward=0.0 lift=None  541s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
press_g400_e10_off/on   press_button      43     0.00  [0.00,0.08]         -    0.00     1500        -        -        -    0.6

[summary] 43 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23off-press_g400-e10-press-s3.log):
```

[pool] 2026-12-06 19:43:12 exec A40-v23off-press_g400-e10-press-s3 GPU 1 
[pool] 2026-12-06 19:43:19 A40-v23off-press_g400-e10-press-s3: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s3.md
[queue5] 2026-12-06 21:18:16 A40-v23off-press_g400-e10-press-s3: DONE  press_button/on n=43 pressed=43 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
```

## A40-v23off-press_g400-e10-press-s4 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s4.log):
```
[decide] 2026-12-06 13:46:11 press_g400_e10_off/on press_button seed=4300049 frame=896/1500 hist=3 policy=0.6s elapsed=354s
[decide] 2026-12-06 13:46:25 press_g400_e10_off/on press_button seed=4300049 frame=928/1500 hist=3 policy=0.6s elapsed=368s
[decide] 2026-12-06 13:46:35 press_g400_e10_off/on press_button seed=4300049 frame=960/1500 hist=3 policy=0.6s elapsed=378s
[decide] 2026-12-06 13:46:51 press_g400_e10_off/on press_button seed=4300049 frame=992/1500 hist=3 policy=0.6s elapsed=394s
[decide] 2026-12-06 13:47:08 press_g400_e10_off/on press_button seed=4300049 frame=1024/1500 hist=3 policy=0.6s elapsed=411s
[decide] 2026-12-06 13:47:18 press_g400_e10_off/on press_button seed=4300049 frame=1056/1500 hist=3 policy=0.6s elapsed=421s
[decide] 2026-12-06 13:47:28 press_g400_e10_off/on press_button seed=4300049 frame=1088/1500 hist=3 policy=0.6s elapsed=431s
[decide] 2026-12-06 13:47:38 press_g400_e10_off/on press_button seed=4300049 frame=1120/1500 hist=3 policy=0.6s elapsed=441s
[decide] 2026-12-06 13:47:48 press_g400_e10_off/on press_button seed=4300049 frame=1152/1500 hist=3 policy=0.6s elapsed=451s
[decide] 2026-12-06 13:47:58 press_g400_e10_off/on press_button seed=4300049 frame=1184/1500 hist=3 policy=0.6s elapsed=461s
[decide] 2026-12-06 13:48:08 press_g400_e10_off/on press_button seed=4300049 frame=1216/1500 hist=3 policy=0.6s elapsed=471s
[decide] 2026-12-06 13:48:17 press_g400_e10_off/on press_button seed=4300049 frame=1248/1500 hist=3 policy=0.6s elapsed=481s
[decide] 2026-12-06 13:48:34 press_g400_e10_off/on press_button seed=4300049 frame=1280/1500 hist=3 policy=0.6s elapsed=497s
[decide] 2026-12-06 13:48:44 press_g400_e10_off/on press_button seed=4300049 frame=1312/1500 hist=3 policy=0.6s elapsed=507s
[decide] 2026-12-06 13:48:56 press_g400_e10_off/on press_button seed=4300049 frame=1344/1500 hist=3 policy=0.6s elapsed=519s
[decide] 2026-12-06 13:49:11 press_g400_e10_off/on press_button seed=4300049 frame=1376/1500 hist=3 policy=0.6s elapsed=534s
[decide] 2026-12-06 13:49:21 press_g400_e10_off/on press_button seed=4300049 frame=1408/1500 hist=3 policy=0.6s elapsed=544s
[decide] 2026-12-06 13:49:30 press_g400_e10_off/on press_button seed=4300049 frame=1440/1500 hist=3 policy=0.6s elapsed=553s
[decide] 2026-12-06 13:49:43 press_g400_e10_off/on press_button seed=4300049 frame=1472/1500 hist=3 policy=0.6s elapsed=566s
[closed-loop] 2026-12-06 13:49:59 done  press_g400_e10_off/on press_button seed=4300049 success=False targets=1500/1500 reward=0.0 lift=None  621s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
press_g400_e10_off/on   press_button      50     0.02  [0.00,0.10]         -    0.00     1475        -        -        -    0.6

[summary] 50 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23off/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23off-press_g400-e10-press-s4.log):
```

[pool] 2026-12-06 20:19:43 exec A40-v23off-press_g400-e10-press-s4 GPU 5 
[pool] 2026-12-06 20:19:53 A40-v23off-press_g400-e10-press-s4: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23off-press_g400-e10-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s4.md
[queue5] 2026-12-06 21:52:46 A40-v23off-press_g400-e10-press-s4: DONE  press_button/on n=50 pressed=50 n1_correct=4 n2_correct=3 confirmed=5 count_correct=1 success=1 prog=0.23
```

## A40-V23-C40-report-e5-off (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-report-e5-off.log):
```

[queue5] 2026-12-06 21:50:57 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c40

== v23:press_g400_e10: success 50; slopes 0.931 / 0.992

== e17:press_fast_e30: success 26; slopes 1.007 / 1.067
{"run": "card 40 press_g400 (45 official + 360 generated press_button scenes) against press_fast", "sesoi": 0.15, "finished": {"press_g400_e10": 100, "press_fast_e30": 100}, "main": {"scenes": 100, "new": 50, "ref": 26, "D": 0.24, "ci95": [0.1, 0.37], "only_new": 39, "only_ref": 15}, "verdict": "UNCERTAIN at 100 pairs -> COVERAGE HELPS PRESS at 200 pairs (pre-set extension)", "extension": {"r2_finished": {"press_g400_e10": 100, "press_fast_e30": 100}, "pooled": {"scenes": 200, "new": 110, "ref": 52, "D": 0.29, "ci95": [0.195, 0.385], "only_new": 85, "only_ref": 27}, "verdict": "COVERAGE HELPS PRESS"}, "described": {"press_g400_e10": {"n1_error": {"over": 23, "right": 77, "under": 0}, "n2_error": {"over": 24, "right": 67, "under": 9}, "success": 50, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 0.931, "table_card_to_pressed": {"1": {"1": 1, "2": 6, "3": 3}, "2": {"2": 7, "3": 3}, "3": {"3": 14, "4": 2}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 12, "7": 1}, "7": {"7": 11, "8": 2}, "8": {"8": 3, "9": 1}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 0.992, "table_card_to_pressed": {"1": {"1": 19, "2": 7, "3": 1}, "2": {"1": 7, "2": 9, "3": 1, "4": 2}, "3": {"2": 1, "3": 11, "4": 6, "5": 1}, "4": {"4": 15, "5": 1}, "5": {"4": 1, "5": 6, "6": 2}, "6": {"6": 3, "7": 2}, "7": {"7": 2, "8": 1}, "8": {"8": 1}, "9": {"9": 1}}}, "success": 50}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 0.345, "N1": -0.02, "N2": 0.979}, "r2": 0.888}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 0.292, "N1": -0.078, "N2": 0.982, "n1": 0.064}, "r2": 0.888}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.583, "N1": 0.931}, "r2": 0.953}, "success_by_N1_plus_N2": {"2": "0/2", "3": "1/3", "4": "1/2", "5": "3/10", "6": "5/10", "7": "6/16", "8": "8/13", "9": "13/21", "10": "13/23"}}, "press_fast_e30": {"n1_error": {"over": 24, "right": 71, "under": 5}, "n2_error": {"over": 56, "right": 33, "under": 11}, "success": 26, "pressed_x_card": {"button1": {"episodes": 100, "slope_pressed_on_card": 1.007, "table_card_to_pressed": {"1": {"0": 1, "1": 7, "2": 2}, "2": {"1": 2, "2": 7, "3": 1}, "3": {"2": 1, "3": 8, "4": 4, "5": 1, "6": 1, "8": 1}, "4": {"4": 10}, "5": {"5": 14, "6": 3}, "6": {"6": 9, "7": 3, "8": 1}, "7": {"7": 10, "8": 3}, "8": {"7": 1, "8": 1, "9": 2}, "9": {"9": 5, "10": 2}}}, "button2": {"episodes": 100, "slope_pressed_on_card": 1.067, "table_card_to_pressed": {"1": {"1": 10, "2": 10, "3": 3, "4": 4}, "2": {"1": 3, "2": 11, "3": 2, "4": 2, "5": 1}, "3": {"2": 1, "3": 5, "4": 2, "5": 3, "6": 1, "7": 2, "8": 3, "9": 1, "10": 1}, "4": {"3": 3, "4": 5, "5": 5, "6": 1, "7": 1, "10": 1}, "5": {"4": 1, "5": 1, "6": 2, "7": 2, "8": 1, "9": 1, "12": 1}, "6": {"5": 1, "8": 4}, "7": {"5": 1, "6": 1, "7": 1}, "8": {"9": 1}, "9": {"12": 1}}}, "success": 26}, "lstsq_button2_on_N1_N2": {"n": 100, "coef": {"intercept": 2.852, "N1": -0.28, "N2": 0.885}, "r2": 0.582}, "lstsq_button2_on_N1_N2_n1": {"n": 100, "coef": {"intercept": 2.989, "N1": 0.124, "N2": 0.876, "n1": -0.404}, "r2": 0.595}, "lstsq_button1_on_N1": {"n": 100, "coef": {"intercept": 0.235, "N1": 1.007}, "r2": 0.899}, "success_by_N1_plus_N2": {"2": "1/2", "3": "1/3", "4": "0/2", "5": "1/10", "6": "6/10", "7": "3/16", "8": "3/13", "9": "6/21", "10": "5/23"}}, "by_pair_in_training_demos": {"present": {"success": 34, "scenes": 67, "rate": 0.507}, "absent": {"success": 16, "scenes": 33, "rate": 0.485}}, "K_train_pairs": 25, "described_e5": {"scenes": 100, "new": 37, "ref": 26, "D": 0.11, "ci95": [-0.03, 0.25], "only_new": 33, "only_ref": 22}, "record_off_1_50": {"scenes": 50, "new": 1, "ref": 23, "D": -0.44, "ci95": [-0.58, -0.3], "only_new": 0, "only_ref": 22}, "against_87": "50 vs 87 (pure-WAM best, self-reported)"}, "expectation_written_before": {"coverage-limited (button 1 right >= 80, button 2 right >= 60, success >= 45, absent pairs no worse by > 10)": false, "not (success within 10 of 26)": fa
V23 C40: UNCERTAIN at 100 pairs -> COVERAGE HELPS PRESS at 200 pairs (pre-set extension)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C40-report-e5-off.log):
```

[pool] 2026-12-06 21:50:49 exec A40-V23-C40-report-e5-off GPU None 
[pool] 2026-12-06 21:50:57 A40-V23-C40-report-e5-off: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C40-report-e5-off.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-report-e5-off.md
[queue5] 2026-12-06 21:54:43 A40-V23-C40-report-e5-off: PASS  rc=0
```

## A40-fetch-press_fast_long-e90 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_fast_long-e90.log):
```
[fetch] 2026-12-06 15:31:35 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 15:36:35 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 15:41:36 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 15:46:36 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 15:51:37 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 15:56:37 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:01:38 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:06:39 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:11:39 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:16:40 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:21:40 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:26:41 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:31:41 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:36:42 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:41:42 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:46:43 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:51:43 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 16:56:44 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:01:44 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:06:45 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:11:45 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:16:46 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:21:47 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:26:47 waiting for exports/press_fast_long_e90 on the relay
[fetch] 2026-12-06 17:31:48 waiting for exports/press_fast_long_e90 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_fast_long-e90.log):
```

[pool] 2026-12-06 21:41:14 exec A40-fetch-press_fast_long-e90 GPU None 
[pool] 2026-12-06 21:41:22 A40-fetch-press_fast_long-e90: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_fast_long-e90.log
```

## A40-v23-joint9-e10-smoke-put (running, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint9-e10-smoke-put.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt --label joint9_e10_smoke --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_put_back_block --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke --tasks put_back_block --execute 8 --limit 1
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint9-e10-smoke-put.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v23-joint9-e10-smoke-put GPU 0 
[pool] 2026-12-07 01:31:36 A40-v23-joint9-e10-smoke-put: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint9-e10-smoke-put.log
```

## A40-v24-press_g400-e5-fill-s0 (running, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s0.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 0/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s0.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s0 GPU 1 
[pool] 2026-12-07 01:31:36 A40-v24-press_g400-e5-fill-s0: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s0.log
```

## A40-v24-press_g400-e5-fill-s1 (running, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s1.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 1/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s1.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s1 GPU 2 
[pool] 2026-12-07 01:31:36 A40-v24-press_g400-e5-fill-s1: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s1.log
```

## A40-v24-press_g400-e5-fill-s2 (running, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s2.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 2/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s2.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s2 GPU 3 
[pool] 2026-12-07 01:31:36 A40-v24-press_g400-e5-fill-s2: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s2.log
```

## A40-v24-press_g400-e5-fill-s3 (running, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s3.log):
```

[queue5] 2026-12-07 01:31:37 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 3/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s3.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s3 GPU 5 
[pool] 2026-12-07 01:31:37 A40-v24-press_g400-e5-fill-s3: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s3.log
```

## A40-v24-press_g400-e5-fill-s4 (running, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s4.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 4/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s4.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s4 GPU 6 
[pool] 2026-12-07 01:31:36 A40-v24-press_g400-e5-fill-s4: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s4.log
```

## A40-v24-press_g400-e5-fill-s5 (running, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s5.log):
```

[queue5] 2026-12-07 01:31:36 $ /opt/mwam/bin/python -m fastwam.memory_v2.online run --checkpoint /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt --label press_g400_e5 --modes on --scenes /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/scenes_seed42_n100_press_button --output /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23 --tasks press_button --execute 8 --limit 100 --shard 5/10
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v24-press_g400-e5-fill-s5.log):
```

[pool] 2026-12-07 01:31:27 exec A40-v24-press_g400-e5-fill-s5 GPU 7 
[pool] 2026-12-07 01:31:36 A40-v24-press_g400-e5-fill-s5: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v24-press_g400-e5-fill-s5.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log):
```
[fetch] 2026-12-06 15:33:12 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 15:38:12 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 15:43:13 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 15:48:13 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 15:53:14 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 15:58:14 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:03:15 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:08:16 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:13:16 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:18:17 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:23:17 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:28:18 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:33:18 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:38:19 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:43:19 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:48:20 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:53:21 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 16:58:21 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:03:22 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:08:22 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:13:23 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:18:23 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:23:24 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:28:24 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/swapT_joint3_ow_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e10.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log):
```
[fetch] 2026-12-06 15:33:14 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 15:38:14 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 15:43:15 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 15:48:15 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 15:53:16 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 15:58:16 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:03:17 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:08:17 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:13:18 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:18:18 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:23:19 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:28:19 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:33:20 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:38:20 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:43:21 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:48:22 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:53:22 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 16:58:23 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:03:23 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:08:24 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:13:24 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:18:25 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:23:25 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:28:26 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/swapT_joint3_ow_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e20.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log
```

## A40-fetch-rearr_pw_s19-e30 (running, attempt 3, GPU None)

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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log):
```
[fetch] 2026-12-06 15:33:17 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 15:38:17 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 15:43:18 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 15:48:18 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 15:53:19 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 15:58:19 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:03:20 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:08:21 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:13:21 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:18:22 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:23:22 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:28:23 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:33:23 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:38:24 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:48:25 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:53:26 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 16:58:26 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:03:27 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:08:27 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:13:28 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:18:28 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:23:29 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:28:30 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-06 17:33:30 waiting for exports/rearr_pw_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_s19-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[fetch] 2026-12-06 15:33:11 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 15:38:12 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 15:43:12 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 15:48:13 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 15:53:13 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 15:58:14 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:03:14 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:08:15 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:13:15 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:18:16 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:23:16 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:28:17 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:33:17 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:38:18 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:43:19 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:48:19 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:53:20 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 16:58:20 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:03:21 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:08:21 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:13:22 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:18:22 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:23:23 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:28:24 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/rearr_pw_h100_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[fetch] 2026-12-06 15:33:18 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 15:38:18 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 15:43:19 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 15:48:19 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 15:53:20 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 15:58:20 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:03:21 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:08:22 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:13:22 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:18:23 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:23:23 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:28:24 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:33:24 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:38:25 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:43:25 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:48:26 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:53:27 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 16:58:27 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:03:28 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:08:28 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:13:29 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:18:29 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:23:30 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:28:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-06 17:33:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log
```

## A40-v22-swapT_ar_s18-e30-smoke (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-smoke.log):
```
  rearr_pw_h100_s18_e30_smoke/on vs rearrange_ar_s18_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_s18_e30_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_long_s18_e45_smoke/on vs rearr_pw_long_s18_e60_smoke/on   1     0       0       1        0  1.000
  rearr_pw_long_s18_e45_smoke/on vs rearr_pw_rp_e30_smoke/on   1     0       0       1        0  1.000
  rearr_pw_long_s18_e45_smoke/on vs rearr_pw_s18_rp_e30_smoke/on   1     0       0       1        0  1.000
  rearr_pw_long_s18_e45_smoke/on vs rearrange_ar_s18_e30_smoke/on   1     0       0       1        0  1.000
  rearr_pw_long_s18_e45_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       0       0        1  1.000
  rearr_pw_long_s18_e60_smoke/on vs rearr_pw_rp_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_long_s18_e60_smoke/on vs rearr_pw_s18_rp_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_long_s18_e60_smoke/on vs rearrange_ar_s18_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_long_s18_e60_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_rp_e30_smoke/on vs rearr_pw_s18_rp_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_rp_e30_smoke/on vs rearrange_ar_s18_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_rp_e30_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_s18_rp_e30_smoke/on vs rearrange_ar_s18_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_s18_rp_e30_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       1       0        0  1.000
  rearrange_ar_s18_e30_smoke/on vs rearrange_arprop_s18_e30_smoke/on   1     0       1       0        0  1.000
  swapT_ar_ow_e30_smoke/on vs swapT_ar_s18_e30_smoke/on   1     0       0       0        1  1.000
  swapT_ar_ow_e30_smoke/on vs swapT_joint3_s18_e30_smoke/on   1     0       0       1        0  1.000
  swapT_ar_ow_e30_smoke/on vs swapT_ow_e30_smoke/on      1     0       0       0        1  1.000
  swapT_ar_s18_e30_smoke/on vs swapT_joint3_s18_e30_smoke/on   1     0       0       1        0  1.000
  swapT_ar_s18_e30_smoke/on vs swapT_ow_e30_smoke/on      1     0       0       0        1  1.000
  swapT_joint3_s18_e30_smoke/on vs swapT_ow_e30_smoke/on      1     0       1       0        0  1.000

[summary] 25 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 20:43:57 A40-v22-swapT_ar_s18-e30-smoke: PASS  swap_T/on n=1  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s0.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       18     4       1       5        8  0.219
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       18     7       2       2        7  1.000
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   18     8       1       8        1  0.039
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           18     7       2       4        5  0.688
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       18     5       4       3        6  1.000
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3218 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 21:23:10 A40-v22-swapT_ar_s18-e30-swapT-s0: DONE  swap_T/on n=18  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s1 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s1.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       28     7       2       6       13  0.289
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       28     9       5       4       10  1.000
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   28    12       1      11        4  0.006
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           28     9       4       6        9  0.754
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       28     8       5       5       10  1.000
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3228 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 21:29:57 A40-v22-swapT_ar_s18-e30-swapT-s1: DONE  swap_T/on n=28  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s2 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s2.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       73    18       5      12       38  0.143
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       73    23      12       7       31  0.359
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   73    27       3      36        7  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           73    21       9      15       28  0.307
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       73    19      11      13       30  0.839
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3273 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:01:05 A40-v22-swapT_ar_s18-e30-swapT-s2: DONE  swap_T/on n=73  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s3.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       72    18       4      12       38  0.077
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       72    23      12       7       30  0.359
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   72    27       3      35        7  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           72    21       9      14       28  0.405
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       72    19      11      13       29  0.839
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3272 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:00:15 A40-v22-swapT_ar_s18-e30-swapT-s3: DONE  swap_T/on n=72  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s4 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s4.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       80    20       5      13       42  0.096
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       80    26      12       7       35  0.359
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   80    30       3      39        8  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           80    23      10      16       31  0.327
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       80    21      12      15       32  0.701
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3280 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:06:20 A40-v22-swapT_ar_s18-e30-swapT-s4: DONE  swap_T/on n=80  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s5.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       68    18       4      12       34  0.077
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       68    23      11       7       27  0.481
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   68    27       3      32        6  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           68    21       9      14       24  0.405
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       68    19      11      11       27  1.000
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3268 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 21:58:27 A40-v22-swapT_ar_s18-e30-swapT-s5: DONE  swap_T/on n=68  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s6 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s6.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       83    21       5      13       44  0.096
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       83    27      12       7       37  0.359
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   83    31       3      41        8  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           83    24      10      16       33  0.327
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       83    22      12      15       34  0.701
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3283 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:08:14 A40-v22-swapT_ar_s18-e30-swapT-s6: DONE  swap_T/on n=83  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s7 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s7.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       86    22       5      13       46  0.096
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       86    28      13       7       38  0.263
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   86    32       3      43        8  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           86    25      10      16       35  0.327
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       86    22      13      15       36  0.851
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3286 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:11:37 A40-v22-swapT_ar_s18-e30-swapT-s7: DONE  swap_T/on n=86  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s8 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s8.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on       97    25       5      16       51  0.027
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on       97    33      14       8       42  0.286
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on   97    38       3      48        8  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on           97    28      13      17       39  0.585
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on       97    25      16      15       41  1.000
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3297 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:30:01 A40-v22-swapT_ar_s18-e30-swapT-s8: DONE  swap_T/on n=97  prog=0.00
```

## A40-v22-swapT_ar_s18-e30-swapT-s9 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-swapT_ar_s18-e30-swapT-s9.log):
```
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_ar_s18_e30/on      100    25       5      16       54  0.027
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_ar_s18_e30/on      100    33      14       8       45  0.286
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_ar_s18_e30/on      vs swapT_joint3_s18_e30/on  100    38       3      50        9  0.000
  swapT_ar_s18_e30/on      vs swapT_ow_e30/on          100    28      13      17       42  0.585
  swapT_ar_s18_e30/on      vs swapT_ow_s18_e30/on      100    25      16      15       44  1.000
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3300 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-swapT_ar_s18-e30-swapT-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 22:40:39 A40-v22-swapT_ar_s18-e30-swapT-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-V22-DESC-fill_swapT (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V22-DESC-fill_swapT.log):
```

[queue5] 2026-12-06 22:40:56 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v22_verdict.py desc swap_T e6:swapT_ar_e30 v22:swapT_ar_s18_e30 --name=fill_swapT
{"run": "plan v22 described: v22:swapT_ar_s18_e30 beside e6:swapT_ar_e30 (swap_T)", "reference": "e6:swapT_ar_e30", "reference_success": 51, "items": {"v22:swapT_ar_s18_e30": {"finished": 100, "success": 41, "against_reference": {"scenes": 100, "new": 41, "ref": 51, "D": -0.1, "ci95": [-0.21, 0.01], "only_new": 12, "only_ref": 22}}}, "verdict": "DESCRIBED"}
V22 DESC fill_swapT: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V22-DESC-fill_swapT.log):
```

[pool] 2026-12-06 22:40:48 exec A40-V22-DESC-fill_swapT GPU None 
[pool] 2026-12-06 22:40:56 A40-V22-DESC-fill_swapT: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V22-DESC-fill_swapT.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V22-DESC-fill_swapT.md
[queue5] 2026-12-06 22:41:04 A40-V22-DESC-fill_swapT: PASS  rc=0
```

## A40-fetch-cover_none-e30 (running, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-11-29 13:57:35",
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log):
```
[fetch] 2026-12-06 15:33:14 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 15:38:15 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 15:43:15 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 15:48:16 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 15:53:16 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 15:58:17 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:03:17 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:08:18 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:13:18 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:18:19 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:23:19 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:28:20 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:33:21 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:38:21 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:43:22 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:48:22 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:53:23 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 16:58:23 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:03:24 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:08:24 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:13:25 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:18:26 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:23:26 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:28:27 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/cover_none_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-cover_none-e30.log):
```
[pool] 2026-12-03 08:56:34 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-12-06 12:41:59 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log
```

## A40-fetch-obs_s800_s18-e10 (running, attempt 3, GPU None)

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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log):
```
[fetch] 2026-12-06 15:33:15 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 15:38:16 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 15:43:16 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 15:48:17 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 15:53:17 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 15:58:18 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:03:18 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:08:19 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:13:19 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:18:20 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:23:20 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:28:21 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:33:22 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:38:22 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:43:23 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:48:23 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:53:24 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 16:58:24 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:03:25 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:08:25 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:13:26 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:18:27 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:23:27 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:28:28 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-06 17:33:29 waiting for exports/obs_s800_s18_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-obs_s800_s18-e10.log):
```
[pool] 2026-12-03 08:56:35 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log

[pool] 2026-12-06 12:41:49 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-06 12:42:00 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log):
```
[autoprune-loop] 2026-12-06 18:42:46 next check in 60 min
[autoprune-loop] 2026-12-06 19:42:46 usage refresh + check
[autoprune-loop] 2026-12-06 19:42:52 usage refreshed; prune check
HF PRUNE AUTO: 79.2% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 19:42:52 next check in 60 min
[autoprune-loop] 2026-12-06 20:42:52 usage refresh + check
[autoprune-loop] 2026-12-06 20:42:58 usage refreshed; prune check
HF PRUNE AUTO: 78.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 20:42:58 next check in 60 min
[autoprune-loop] 2026-12-06 21:42:58 usage refresh + check
[autoprune-loop] 2026-12-06 21:43:05 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 21:43:05 next check in 60 min
[autoprune-loop] 2026-12-06 22:43:05 usage refresh + check
[autoprune-loop] 2026-12-06 22:43:11 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 22:43:11 next check in 60 min
[autoprune-loop] 2026-12-06 23:43:11 usage refresh + check
[autoprune-loop] 2026-12-06 23:43:18 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 23:43:18 next check in 60 min
[autoprune-loop] 2026-12-07 00:43:18 usage refresh + check
[autoprune-loop] 2026-12-07 00:43:24 usage refreshed; prune check
HF PRUNE AUTO: 78.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-07 00:43:24 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop3.log):
```
[pool] 2026-12-03 08:56:35 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-03 08:56:46 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-06 12:41:49 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-06 12:42:00 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log):
```
[autoprune-loop] 2026-12-06 18:42:46 next check in 60 min
[autoprune-loop] 2026-12-06 19:42:46 usage refresh + check
[autoprune-loop] 2026-12-06 19:42:52 usage refreshed; prune check
HF PRUNE AUTO: 79.2% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 19:42:52 next check in 60 min
[autoprune-loop] 2026-12-06 20:42:52 usage refresh + check
[autoprune-loop] 2026-12-06 20:42:58 usage refreshed; prune check
HF PRUNE AUTO: 78.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 20:42:58 next check in 60 min
[autoprune-loop] 2026-12-06 21:42:58 usage refresh + check
[autoprune-loop] 2026-12-06 21:43:05 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 21:43:05 next check in 60 min
[autoprune-loop] 2026-12-06 22:43:05 usage refresh + check
[autoprune-loop] 2026-12-06 22:43:11 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 22:43:11 next check in 60 min
[autoprune-loop] 2026-12-06 23:43:11 usage refresh + check
[autoprune-loop] 2026-12-06 23:43:18 usage refreshed; prune check
HF PRUNE AUTO: 76.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-06 23:43:18 next check in 60 min
[autoprune-loop] 2026-12-07 00:43:18 usage refresh + check
[autoprune-loop] 2026-12-07 00:43:24 usage refreshed; prune check
HF PRUNE AUTO: 78.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-07 00:43:24 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop4.log):
```
[pool] 2026-12-03 08:56:35 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-03 08:56:46 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-06 12:41:49 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-06 12:41:59 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log
```

## verdicts in the last 24.0 h

- A40-V23-C38-verdict: **PASS** (2026-12-06 01:42:21) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-verdict.md
- A40-V23-C38-gate-avg3: **ERROR** (2026-12-06 02:03:31) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-gate-avg3.md
- A40-V23-C38-gate-r2: **ERROR** (2026-12-06 02:03:30) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-gate-r2.md
- A40-fetch-rearr_pw_h100_wa19-avg3: **SKIPPED** (2026-12-06 02:04:00) 
- A40-v23-rearr_pw_h100_wa19-avg3-smoke: **SKIPPED** (2026-12-06 02:04:00) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s0: **SKIPPED** (2026-12-06 02:04:00) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s1: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s2: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s3: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s4: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s5: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s6: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s7: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s8: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23-rearr_pw_h100_wa19-avg3-rearr-s9: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s0: **SKIPPED** (2026-12-06 02:04:01) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s1: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s2: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s3: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s4: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s5: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s6: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s7: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s8: **SKIPPED** (2026-12-06 02:04:02) 
- A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s9: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s0: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s1: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s2: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s3: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s4: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s5: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s6: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s7: **SKIPPED** (2026-12-06 02:04:03) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s8: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s9: **SKIPPED** (2026-12-06 02:04:04) 
- A40-fetch-rearr_pw_h100_wa20-avg3: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-smoke: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s0: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s1: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s2: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s3: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s4: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s5: **SKIPPED** (2026-12-06 02:04:04) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s6: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s7: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s8: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23-rearr_pw_h100_wa20-avg3-rearr-s9: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s0: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s1: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s2: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s3: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s4: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s5: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s6: **SKIPPED** (2026-12-06 02:04:05) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s7: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s8: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s9: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s0: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s1: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s2: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s3: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s4: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s5: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s6: **SKIPPED** (2026-12-06 02:04:06) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s7: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s8: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s9: **SKIPPED** (2026-12-06 02:04:07) 
- A40-fetch-rearr_pw_h100_wa21-avg3: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-smoke: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s0: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s1: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s2: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s3: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s4: **SKIPPED** (2026-12-06 02:04:07) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s5: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s6: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s7: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s8: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23-rearr_pw_h100_wa21-avg3-rearr-s9: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s0: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s1: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s2: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s3: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s4: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s5: **SKIPPED** (2026-12-06 02:04:08) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s6: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s7: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s8: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s9: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s0: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s1: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s2: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s3: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s4: **SKIPPED** (2026-12-06 02:04:09) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s5: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s6: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s7: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s8: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s9: **SKIPPED** (2026-12-06 02:04:10) 
- A40-fetch-rearr_pw_h100_wa22-avg3: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23-rearr_pw_h100_wa22-avg3-smoke: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s0: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s1: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s2: **SKIPPED** (2026-12-06 02:04:10) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s3: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s4: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s5: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s6: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s7: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s8: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23-rearr_pw_h100_wa22-avg3-rearr-s9: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s0: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s1: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s2: **SKIPPED** (2026-12-06 02:04:11) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s3: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s4: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s5: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s6: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s7: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s8: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s9: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s0: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s1: **SKIPPED** (2026-12-06 02:04:12) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s2: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s3: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s4: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s5: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s6: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s7: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s8: **SKIPPED** (2026-12-06 02:04:13) 
- A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s9: **SKIPPED** (2026-12-06 02:04:13) 
- A40-V23-C38-report-avg3: **PASS** (2026-12-06 02:10:22) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-report-avg3.md
- A40-V23-C38-ext-verdict: **PASS** (2026-12-06 02:10:19) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C38-ext-verdict.md
- A40-fetch-press_g400-e10: **PASS** (2026-12-06 02:02:37) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-press_g400-e10.md
- A40-v23-press_g400-e10-smoke: **PASS** (2026-12-06 02:14:11) press_button/on n=1 pressed=1 n1_correct=1 n2_correct=1 confirmed=1 count_correct=1 success=1 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-smoke.md
- A40-v23-press_g400-e10-press-s0: **DONE** (2026-12-06 13:11:22) press_button/on n=45 pressed=45 n1_correct=37 n2_correct=31 confirmed=45 count_correct=24 success=24 prog=0.68; errors=5
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s0.md
- A40-v23-press_g400-e10-press-s1: **DONE** (2026-12-06 13:15:26) press_button/on n=50 pressed=50 n1_correct=38 n2_correct=34 confirmed=50 count_correct=24 success=24 prog=0.64; errors=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s1.md
- A40-v23-press_g400-e10-press-s2: **DONE** (2026-12-06 13:34:31) press_button/on n=70 pressed=70 n1_correct=52 n2_correct=45 confirmed=70 count_correct=32 success=32 prog=0.62
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s2.md
- A40-v23-press_g400-e10-press-s3: **DONE** (2026-12-06 13:35:36) press_button/on n=72 pressed=72 n1_correct=54 n2_correct=46 confirmed=72 count_correct=33 success=33 prog=0.62
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s3.md
- A40-v23-press_g400-e10-press-s4: **DONE** (2026-12-06 13:54:59) press_button/on n=89 pressed=89 n1_correct=68 n2_correct=57 confirmed=89 count_correct=42 success=42 prog=0.64
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s4.md
- A40-v23-press_g400-e10-press-s5: **DONE** (2026-12-06 13:48:37) press_button/on n=83 pressed=83 n1_correct=62 n2_correct=53 confirmed=83 count_correct=38 success=38 prog=0.62
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s5.md
- A40-v23-press_g400-e10-press-s6: **DONE** (2026-12-06 13:55:30) press_button/on n=91 pressed=91 n1_correct=70 n2_correct=58 confirmed=91 count_correct=43 success=43 prog=0.64
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s6.md
- A40-v23-press_g400-e10-press-s7: **DONE** (2026-12-06 13:55:25) press_button/on n=90 pressed=90 n1_correct=69 n2_correct=58 confirmed=90 count_correct=43 success=43 prog=0.64
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s7.md
- A40-v23-press_g400-e10-press-s8: **DONE** (2026-12-06 14:08:49) press_button/on n=98 pressed=98 n1_correct=76 n2_correct=65 confirmed=98 count_correct=49 success=49 prog=0.66
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s8.md
- A40-v23-press_g400-e10-press-s9: **DONE** (2026-12-06 14:20:02) press_button/on n=100 pressed=100 n1_correct=77 n2_correct=67 confirmed=100 count_correct=50 success=50 prog=0.65
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e10-press-s9.md
- A40-V23-C40-verdict: **PASS** (2026-12-06 14:24:34) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-verdict.md
- A40-V23-C40-gate-r2: **PASS** (2026-12-06 14:24:47) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-gate-r2.md
- A40-v23r2-press_g400-e10-press-s0: **DONE** (2026-12-06 15:39:47) press_button/on n=24 pressed=24 n1_correct=19 n2_correct=16 confirmed=24 count_correct=14 success=14 prog=0.71
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s0.md
- A40-v23r2-press_g400-e10-press-s1: **DONE** (2026-12-06 16:00:13) press_button/on n=42 pressed=42 n1_correct=35 n2_correct=30 confirmed=42 count_correct=26 success=26 prog=0.74
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s1.md
- A40-v23r2-press_g400-e10-press-s2: **DONE** (2026-12-06 15:55:57) press_button/on n=39 pressed=39 n1_correct=33 n2_correct=28 confirmed=39 count_correct=25 success=25 prog=0.75
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s2.md
- A40-v23r2-press_g400-e10-press-s3: **DONE** (2026-12-06 16:36:14) press_button/on n=77 pressed=77 n1_correct=60 n2_correct=57 confirmed=77 count_correct=47 success=47 prog=0.72
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s3.md
- A40-v23r2-press_g400-e10-press-s4: **DONE** (2026-12-06 16:42:48) press_button/on n=82 pressed=82 n1_correct=63 n2_correct=60 confirmed=82 count_correct=49 success=49 prog=0.71
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s4.md
- A40-v23r2-press_g400-e10-press-s5: **DONE** (2026-12-06 16:25:50) press_button/on n=67 pressed=67 n1_correct=53 n2_correct=52 confirmed=67 count_correct=43 success=43 prog=0.74
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s5.md
- A40-v23r2-press_g400-e10-press-s6: **DONE** (2026-12-06 16:50:09) press_button/on n=88 pressed=88 n1_correct=69 n2_correct=63 confirmed=88 count_correct=52 success=52 prog=0.71
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s6.md
- A40-v23r2-press_g400-e10-press-s7: **DONE** (2026-12-06 16:57:14) press_button/on n=94 pressed=94 n1_correct=75 n2_correct=68 confirmed=94 count_correct=57 success=57 prog=0.72
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s7.md
- A40-v23r2-press_g400-e10-press-s8: **DONE** (2026-12-06 17:09:24) press_button/on n=98 pressed=98 n1_correct=79 n2_correct=70 confirmed=98 count_correct=59 success=59 prog=0.72
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s8.md
- A40-v23r2-press_g400-e10-press-s9: **DONE** (2026-12-06 17:21:49) press_button/on n=100 pressed=100 n1_correct=80 n2_correct=72 confirmed=100 count_correct=60 success=60 prog=0.72
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-press_g400-e10-press-s9.md
- A40-v23r2-c40ref-press_fast_e30-press-s0: **DONE** (2026-12-06 17:47:34) press_button/on n=49 pressed=49 n1_correct=37 n2_correct=16 confirmed=49 count_correct=14 success=14 prog=0.52
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s0.md
- A40-v23r2-c40ref-press_fast_e30-press-s1: **DONE** (2026-12-06 18:11:27) press_button/on n=69 pressed=69 n1_correct=50 n2_correct=20 confirmed=69 count_correct=16 success=16 prog=0.48
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s1.md
- A40-v23r2-c40ref-press_fast_e30-press-s2: **DONE** (2026-12-06 18:01:42) press_button/on n=60 pressed=60 n1_correct=44 n2_correct=18 confirmed=60 count_correct=14 success=14 prog=0.49
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s2.md
- A40-v23r2-c40ref-press_fast_e30-press-s3: **DONE** (2026-12-06 18:16:21) press_button/on n=77 pressed=77 n1_correct=58 n2_correct=23 confirmed=77 count_correct=19 success=19 prog=0.50
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s3.md
- A40-v23r2-c40ref-press_fast_e30-press-s4: **DONE** (2026-12-06 18:20:57) press_button/on n=80 pressed=80 n1_correct=60 n2_correct=25 confirmed=80 count_correct=21 success=21 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s4.md
- A40-v23r2-c40ref-press_fast_e30-press-s5: **DONE** (2026-12-06 18:21:11) press_button/on n=81 pressed=81 n1_correct=61 n2_correct=26 confirmed=81 count_correct=22 success=22 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s5.md
- A40-v23r2-c40ref-press_fast_e30-press-s6: **DONE** (2026-12-06 18:34:33) press_button/on n=88 pressed=88 n1_correct=66 n2_correct=27 confirmed=88 count_correct=22 success=22 prog=0.50
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s6.md
- A40-v23r2-c40ref-press_fast_e30-press-s7: **DONE** (2026-12-06 18:37:45) press_button/on n=89 pressed=89 n1_correct=67 n2_correct=28 confirmed=89 count_correct=23 success=23 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s7.md
- A40-v23r2-c40ref-press_fast_e30-press-s8: **DONE** (2026-12-06 19:02:24) press_button/on n=97 pressed=97 n1_correct=73 n2_correct=31 confirmed=97 count_correct=26 success=26 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s8.md
- A40-v23r2-c40ref-press_fast_e30-press-s9: **DONE** (2026-12-06 19:32:08) press_button/on n=100 pressed=100 n1_correct=75 n2_correct=31 confirmed=100 count_correct=26 success=26 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23r2-c40ref-press_fast_e30-press-s9.md
- A40-V23-C40-ext-verdict: **PASS** (2026-12-06 19:36:01) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-ext-verdict.md
- A40-c41desc-joint4-swapT-s3: **DONE** (2026-12-06 01:43:44) swap_T/on n=47  prog=0.00
- A40-c41desc-joint4-swapT-s4: **DONE** (2026-12-06 01:51:13) swap_T/on n=50  prog=0.00
- A40-c41desc-joint4-swapT-report: **PASS** (2026-12-06 01:52:01) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c41desc-joint4-swapT-report.md
- A40-d18b-swapT_joint3_s18-s0: **DONE** (2026-12-06 01:57:32) swap_T/on n=29  prog=0.00
- A40-d18b-swapT_joint3_s18-s1: **DONE** (2026-12-06 02:08:25) swap_T/on n=43  prog=0.00
- A40-d18b-swapT_joint3_s18-s2: **DONE** (2026-12-06 02:09:43) swap_T/on n=45  prog=0.00
- A40-d18b-swapT_joint3_s18-s3: **DONE** (2026-12-06 02:14:03) swap_T/on n=48  prog=0.00
- A40-d18b-swapT_joint3_s18-s4: **DONE** (2026-12-06 02:17:41) swap_T/on n=50  prog=0.00
- A40-d18b-swapT_joint3_s18-report: **PASS** (2026-12-06 02:18:42) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-d18b-swapT_joint3_s18-report.md
- A40-c47-gen-ranking: **ERROR** (2026-12-06 20:17:47) rc=-13
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c47-gen-ranking.md
- A40-v23-rank_joint4-e10-rank-s4: **DONE** (2026-12-06 14:37:22) blocks_ranking_try/on n=72  prog=0.00; errors=7
- A40-v23-rank_joint4-e10-rank-s5: **DONE** (2026-12-06 15:31:35) blocks_ranking_try/on n=89  prog=0.00; errors=1
- A40-v23-rank_joint4-e10-rank-s6: **DONE** (2026-12-06 14:53:20) blocks_ranking_try/on n=78  prog=0.00; errors=4
- A40-v23-rank_joint4-e10-rank-s7: **DONE** (2026-12-06 15:40:03) blocks_ranking_try/on n=93  prog=0.00
- A40-v23-rank_joint4-e10-rank-s8: **DONE** (2026-12-06 16:10:02) blocks_ranking_try/on n=96  prog=0.00
- A40-v23-rank_joint4-e10-rank-s9: **DONE** (2026-12-06 16:59:31) blocks_ranking_try/on n=100  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s0: **DONE** (2026-12-06 14:54:34) rearrange_blocks/on n=10  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s1: **DONE** (2026-12-06 18:56:00) rearrange_blocks/on n=46  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s2: **DONE** (2026-12-06 18:57:12) rearrange_blocks/on n=47  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s3: **DONE** (2026-12-06 19:01:14) rearrange_blocks/on n=51  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s4: **DONE** (2026-12-06 19:11:35) rearrange_blocks/on n=65  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s5: **DONE** (2026-12-06 19:17:02) rearrange_blocks/on n=72  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s6: **DONE** (2026-12-06 19:38:10) rearrange_blocks/on n=96  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s7: **DONE** (2026-12-06 19:41:03) rearrange_blocks/on n=99  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s8: **DONE** (2026-12-06 19:41:21) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rank_joint4-e10-rearr-s9: **DONE** (2026-12-06 19:40:06) rearrange_blocks/on n=98  prog=0.00
- A40-V23-DESC-c46e10-rank: **PASS** (2026-12-06 18:41:21) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-DESC-c46e10-rank.md
- A40-V23-DESC-c46e10-rearr: **PASS** (2026-12-06 19:42:48) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-DESC-c46e10-rearr.md
- A40-STEPA-table-v2: **PASS** (2026-12-06 23:20:21) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-STEPA-table-v2.md
- A40-v23-press_g400-e5-press-s7: **DONE** (2026-12-06 20:17:32) press_button/on n=93 pressed=93 n1_correct=58 n2_correct=51 confirmed=93 count_correct=36 success=36 prog=0.56
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s7.md
- A40-v23-press_g400-e5-press-s8: **DONE** (2026-12-06 20:34:47) press_button/on n=98 pressed=98 n1_correct=62 n2_correct=53 confirmed=98 count_correct=37 success=37 prog=0.55
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s8.md
- A40-v23-press_g400-e5-press-s9: **DONE** (2026-12-06 20:49:22) press_button/on n=100 pressed=100 n1_correct=63 n2_correct=53 confirmed=100 count_correct=37 success=37 prog=0.55
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s9.md
- A40-v23off-press_g400-e10-press-s0: **DONE** (2026-12-06 21:15:13) press_button/on n=42 pressed=42 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s0.md
- A40-v23off-press_g400-e10-press-s1: **DONE** (2026-12-06 21:17:33) press_button/on n=45 pressed=45 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s1.md
- A40-v23off-press_g400-e10-press-s2: **DONE** (2026-12-06 21:18:05) press_button/on n=46 pressed=46 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s2.md
- A40-v23off-press_g400-e10-press-s3: **DONE** (2026-12-06 21:16:20) press_button/on n=43 pressed=43 n1_correct=3 n2_correct=2 confirmed=4 count_correct=0 success=0 prog=0.21
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s3.md
- A40-v23off-press_g400-e10-press-s4: **DONE** (2026-12-06 21:50:37) press_button/on n=50 pressed=50 n1_correct=4 n2_correct=3 confirmed=5 count_correct=1 success=1 prog=0.23
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23off-press_g400-e10-press-s4.md
- A40-V23-C40-report-e5-off: **PASS** (2026-12-06 21:54:35) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C40-report-e5-off.md
- A40-v22-swapT_ar_s18-e30-smoke: **PASS** (2026-12-06 20:43:50) swap_T/on n=1  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s0: **DONE** (2026-12-06 21:23:03) swap_T/on n=18  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s1: **DONE** (2026-12-06 21:29:49) swap_T/on n=28  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s2: **DONE** (2026-12-06 22:00:57) swap_T/on n=73  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s3: **DONE** (2026-12-06 22:00:08) swap_T/on n=72  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s4: **DONE** (2026-12-06 22:06:11) swap_T/on n=80  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s5: **DONE** (2026-12-06 21:58:19) swap_T/on n=68  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s6: **DONE** (2026-12-06 22:08:06) swap_T/on n=83  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s7: **DONE** (2026-12-06 22:11:30) swap_T/on n=86  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s8: **DONE** (2026-12-06 22:29:54) swap_T/on n=97  prog=0.00
- A40-v22-swapT_ar_s18-e30-swapT-s9: **DONE** (2026-12-06 22:40:31) swap_T/on n=100  prog=0.00
- A40-V22-DESC-fill_swapT: **PASS** (2026-12-06 22:40:57) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V22-DESC-fill_swapT.md

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-06 17:49:15 A40-v23r2-c40ref-press_fast_e30-press-s8: started on GPU 6 (attempt 1, exec pid 108679)
[pool] 2026-12-06 18:03:21 A40-v23r2-c40ref-press_fast_e30-press-s9: started on GPU 3 (attempt 1, exec pid 113986)
[pool] 2026-12-06 18:12:58 A40-c47-gen-ranking: started on GPU 5 (attempt 3, exec pid 116702)
[pool] 2026-12-06 18:18:06 A40-v23-rank_joint4-e10-rearr-s1: started on GPU 2 (attempt 1, exec pid 119092)
[pool] 2026-12-06 18:22:37 A40-v23-rank_joint4-e10-rearr-s2: started on GPU 0 (attempt 1, exec pid 121413)
[pool] 2026-12-06 18:22:37 A40-v23-rank_joint4-e10-rearr-s3: started on GPU 1 (attempt 1, exec pid 121414)
[pool] 2026-12-06 18:36:05 A40-v23-rank_joint4-e10-rearr-s4: started on GPU 4 (attempt 1, exec pid 126773)
[pool] 2026-12-06 18:39:16 A40-v23-rank_joint4-e10-rearr-s5: started on GPU 7 (attempt 1, exec pid 128552)
[pool] 2026-12-06 18:57:57 A40-v23-rank_joint4-e10-rearr-s6: started on GPU 2 (attempt 1, exec pid 139009)
[pool] 2026-12-06 18:58:36 A40-v23-rank_joint4-e10-rearr-s7: started on GPU 0 (attempt 1, exec pid 139437)
[pool] 2026-12-06 19:03:04 A40-v23-rank_joint4-e10-rearr-s8: started on GPU 1 (attempt 1, exec pid 141692)
[pool] 2026-12-06 19:03:42 A40-v23-rank_joint4-e10-rearr-s9: started on GPU 6 (attempt 1, exec pid 142087)
[pool] 2026-12-06 19:13:25 A40-v23-press_g400-e5-press-s7: started on GPU 4 (attempt 1, exec pid 147167)
[pool] 2026-12-06 19:18:35 A40-v23-press_g400-e5-press-s8: started on GPU 7 (attempt 1, exec pid 149352)
[pool] 2026-12-06 19:33:32 A40-v23-press_g400-e5-press-s9: started on GPU 3 (attempt 1, exec pid 158212)
[pool] 2026-12-06 19:40:00 A40-v23off-press_g400-e10-press-s0: started on GPU 2 (attempt 1, exec pid 161048)
[pool] 2026-12-06 19:41:55 A40-v23off-press_g400-e10-press-s1: started on GPU 6 (attempt 1, exec pid 161604)
[pool] 2026-12-06 19:42:33 A40-v23off-press_g400-e10-press-s2: started on GPU 0 (attempt 1, exec pid 162022)
[pool] 2026-12-06 19:43:12 A40-v23off-press_g400-e10-press-s3: started on GPU 1 (attempt 1, exec pid 162608)
[pool] 2026-12-06 20:17:47 A40-c47-gen-ranking: nothing written for 125 min: SIGTERM group 116814 (will retry)
[pool] 2026-12-06 20:19:04 A40-c47-gen-ranking-2: started on GPU 4 (attempt 1, exec pid 173095)
[pool] 2026-12-06 20:19:43 A40-v23off-press_g400-e10-press-s4: started on GPU 5 (attempt 1, exec pid 173446)
[pool] 2026-12-06 20:36:20 A40-v22-swapT_ar_s18-e30-smoke: started on GPU 7 (attempt 1, exec pid 179136)
[pool] 2026-12-06 20:45:18 A40-v22-swapT_ar_s18-e30-swapT-s0: started on GPU 7 (attempt 1, exec pid 181643)
[pool] 2026-12-06 20:51:05 A40-v22-swapT_ar_s18-e30-swapT-s1: started on GPU 3 (attempt 1, exec pid 183746)
[pool] 2026-12-06 21:16:40 A40-v22-swapT_ar_s18-e30-swapT-s2: started on GPU 2 (attempt 1, exec pid 193002)
[pool] 2026-12-06 21:17:57 A40-v22-swapT_ar_s18-e30-swapT-s3: started on GPU 1 (attempt 1, exec pid 193856)
[pool] 2026-12-06 21:19:16 A40-v22-swapT_ar_s18-e30-swapT-s4: started on GPU 6 (attempt 1, exec pid 194616)
[pool] 2026-12-06 21:19:54 A40-v22-swapT_ar_s18-e30-swapT-s5: started on GPU 0 (attempt 1, exec pid 195140)
[pool] 2026-12-06 21:24:23 A40-v22-swapT_ar_s18-e30-swapT-s6: started on GPU 7 (attempt 1, exec pid 197252)
[pool] 2026-12-06 21:31:28 A40-v22-swapT_ar_s18-e30-swapT-s7: started on GPU 3 (attempt 1, exec pid 202145)
[pool] 2026-12-06 21:52:07 A40-v22-swapT_ar_s18-e30-swapT-s8: started on GPU 5 (attempt 1, exec pid 211947)
[pool] 2026-12-06 21:59:50 A40-v22-swapT_ar_s18-e30-swapT-s9: started on GPU 0 (attempt 1, exec pid 217268)
[pool] 2026-12-07 01:31:27 A40-v23-joint9-e10-smoke-put: started on GPU 0 (attempt 1, exec pid 240408)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s0: started on GPU 1 (attempt 1, exec pid 240409)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s1: started on GPU 2 (attempt 1, exec pid 240410)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s2: started on GPU 3 (attempt 1, exec pid 240411)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s3: started on GPU 5 (attempt 1, exec pid 240412)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s4: started on GPU 6 (attempt 1, exec pid 240413)
[pool] 2026-12-07 01:31:27 A40-v24-press_g400-e5-fill-s5: started on GPU 7 (attempt 1, exec pid 240414)
```
## lane cpu log (last 10 lines)
```
```

disk free: 5766G
