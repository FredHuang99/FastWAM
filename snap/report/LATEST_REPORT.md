# pool5 report 2026-12-06 00:25:31 (GPU18)

```
== pool5 2026-12-06 00:25:31 on GPU18: dispatcher pid 1372 ALIVE (last beat 2026-12-06 00:25:31); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:  35704/46068 MiB,  97% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2
   GPU 1:  18579/46068 MiB,  94% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 2:  19161/46068 MiB,  41% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4
   GPU 3:  19255/46068 MiB,  55% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5
   GPU 4:  17450/46068 MiB,   1% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0
   GPU 5:  15043/46068 MiB,   0% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3
   GPU 6:  19161/46068 MiB,  52% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1
   GPU 7:  19161/46068 MiB,  41% busy  -> A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6
   queue5 lane processes: 
   tasks: 3765 done, 31 running, 1810 pending, 237 on hold

RUNNING
  A40-fetch-rearr_pw_long-e60 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_long_s18-e60 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_long-e60 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-swapT_joint3_ow-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_long-e45 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_long_s18-e45 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_long-e45 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0 closed_loop GPU 4  attempt 1  since 12-05 23:49  [pool]  8/10 episodes  ETA 12-06 00:33 (0.1 h)    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1 closed_loop GPU 6  attempt 1  since 12-05 23:50  [pool]  8/10 episodes  ETA 12-06 00:34 (0.1 h)    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2 closed_loop GPU 0  attempt 1  since 12-05 23:51  [pool]  6/10 episodes  ETA 12-06 00:44 (0.3 h)    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3 closed_loop GPU 5  attempt 1  since 12-05 23:52  [pool]  7/10 episodes  ETA 12-06 00:39 (0.2 h)    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4 closed_loop GPU 2  attempt 1  since 12-05 23:54  [pool]  6/10 episodes  ETA 12-06 00:43 (0.3 h)    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5 closed_loop GPU 3  attempt 1  since 12-06 00:20  [pool]  0/10 episodes  ETA ?    last write 0 min ago
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6 closed_loop GPU 7  attempt 1  since 12-06 00:20  [pool]  0/10 episodes  ETA ?    last write 0 min ago
  A40-fetch-joint9-e30 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-joint9-e20 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-press_g400-e10 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rank_joint4-e30 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rank_joint4-e20 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-ar_joint4-e30 shell       GPU None  attempt 1  since 12-05 14:40  [pool]    last write 4 min ago
  A40-fetch-joint4_s18-e30 shell       GPU None  attempt 1  since 12-05 14:40  [pool]    last write 4 min ago
  A40-fetch-swapT_joint3_ow-e10 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-swapT_joint3_ow-e20 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_s19-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_s19-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-rearr_pw_h100_s20-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-swapT_ar_s18-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-cover_none-e30 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-fetch-obs_s800_s18-e10 shell       GPU None  attempt 3  since 12-04 17:30  [pool]    last write 2 min ago
  A40-HF-autoprune-loop3 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 52 min ago
  A40-HF-autoprune-loop4 shell       GPU None  attempt 1  since 12-04 17:30  [pool]    last write 43 min ago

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
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rearr_pw_h100_wa22-avg10-rearr-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-V23-C38-verdict shell       after A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s7, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s8, A40-v23-rearr_pw_h100_wa22-avg10-rearr-s9
  A40-V23-C38-gate-avg3 shell       after A40-V23-C38-verdict
  A40-V23-C38-gate-r2 shell       after A40-V23-C38-verdict
  A40-fetch-rearr_pw_h100_wa19-avg3 shell       after A40-V23-C38-gate-avg3
  A40-v23-rearr_pw_h100_wa19-avg3-smoke closed_loop after A40-fetch-rearr_pw_h100_wa19-avg3
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s0 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s1 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s2 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s3 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s4 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s5 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s6 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s7 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s8 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23-rearr_pw_h100_wa19-avg3-rearr-s9 closed_loop after A40-v23-rearr_pw_h100_wa19-avg3-smoke
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-fetch-rearr_pw_h100_wa20-avg3 shell       after A40-V23-C38-gate-avg3
  A40-v23-rearr_pw_h100_wa20-avg3-smoke closed_loop after A40-fetch-rearr_pw_h100_wa20-avg3
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s0 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s1 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s2 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s3 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s4 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s5 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s6 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s7 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s8 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23-rearr_pw_h100_wa20-avg3-rearr-s9 closed_loop after A40-v23-rearr_pw_h100_wa20-avg3-smoke
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-fetch-rearr_pw_h100_wa21-avg3 shell       after A40-V23-C38-gate-avg3
  A40-v23-rearr_pw_h100_wa21-avg3-smoke closed_loop after A40-fetch-rearr_pw_h100_wa21-avg3
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s0 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s1 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s2 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s3 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s4 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s5 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s6 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s7 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s8 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23-rearr_pw_h100_wa21-avg3-rearr-s9 closed_loop after A40-v23-rearr_pw_h100_wa21-avg3-smoke
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-fetch-rearr_pw_h100_wa22-avg3 shell       after A40-V23-C38-gate-avg3
  A40-v23-rearr_pw_h100_wa22-avg3-smoke closed_loop after A40-fetch-rearr_pw_h100_wa22-avg3
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s0 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s1 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s2 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s3 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s4 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s5 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s6 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s7 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s8 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23-rearr_pw_h100_wa22-avg3-rearr-s9 closed_loop after A40-v23-rearr_pw_h100_wa22-avg3-smoke
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s0 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s1 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s2 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s3 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s4 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s5 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s6 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s7 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s8 closed_loop after A40-V23-C38-gate-r2
  A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s9 closed_loop after A40-V23-C38-gate-r2
  A40-V23-C38-report-avg3 shell       after A40-v23-rearr_pw_h100_wa19-avg3-rearr-s0, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s1, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s2, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s3, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s4, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s5, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s6, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s7, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s8, A40-v23-rearr_pw_h100_wa19-avg3-rearr-s9, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s0, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s1, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s2, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s3, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s4, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s5, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s6, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s7, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s8, A40-v23-rearr_pw_h100_wa20-avg3-rearr-s9, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s0, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s1, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s2, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s3, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s4, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s5, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s6, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s7, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s8, A40-v23-rearr_pw_h100_wa21-avg3-rearr-s9, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s0, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s1, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s2, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s3, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s4, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s5, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s6, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s7, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s8, A40-v23-rearr_pw_h100_wa22-avg3-rearr-s9
  A40-V23-C38-ext-verdict shell       after A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s0, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s1, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s2, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s3, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s4, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s5, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s6, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s7, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s8, A40-v23r2-rearr_pw_h100_wa19-e30-rearr-s9, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s0, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s1, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s2, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s3, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s4, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s5, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s6, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s7, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s8, A40-v23r2-rearr_pw_h100_wa19-avg10-rearr-s9, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s0, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s1, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s2, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s3, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s4, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s5, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s6, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s7, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s8, A40-v23r2-rearr_pw_h100_wa20-e30-rearr-s9, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s0, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s1, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s2, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s3, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s4, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s5, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s6, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s7, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s8, A40-v23r2-rearr_pw_h100_wa20-avg10-rearr-s9, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s0, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s1, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s2, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s3, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s4, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s5, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s6, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s7, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s8, A40-v23r2-rearr_pw_h100_wa21-e30-rearr-s9, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s0, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s1, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s2, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s3, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s4, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s5, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s6, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s7, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s8, A40-v23r2-rearr_pw_h100_wa21-avg10-rearr-s9, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s0, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s1, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s2, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s3, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s4, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s5, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s6, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s7, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s8, A40-v23r2-rearr_pw_h100_wa22-e30-rearr-s9, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s0, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s1, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s2, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s3, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s4, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s5, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s6, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s7, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s8, A40-v23r2-rearr_pw_h100_wa22-avg10-rearr-s9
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
  A40-v23r2-c42ref-press_fast_e30-press-s0 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s1 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s2 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s3 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s4 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s5 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s6 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s7 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s8 closed_loop after A40-V23-C42-gate-r2-press
  A40-v23r2-c42ref-press_fast_e30-press-s9 closed_loop after A40-V23-C42-gate-r2-press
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
  A40-v23-press_g400-e10-smoke closed_loop after A40-fetch-press_g400-e10
  A40-v23-press_g400-e10-press-s0 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s1 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s2 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s3 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s4 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s5 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s6 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s7 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s8 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23-press_g400-e10-press-s9 closed_loop after A40-v23-press_g400-e10-smoke
  A40-V23-C40-verdict shell       after A40-v23-press_g400-e10-press-s0, A40-v23-press_g400-e10-press-s1, A40-v23-press_g400-e10-press-s2, A40-v23-press_g400-e10-press-s3, A40-v23-press_g400-e10-press-s4, A40-v23-press_g400-e10-press-s5, A40-v23-press_g400-e10-press-s6, A40-v23-press_g400-e10-press-s7, A40-v23-press_g400-e10-press-s8, A40-v23-press_g400-e10-press-s9
  A40-V23-C40-gate-r2 shell       after A40-V23-C40-verdict
  A40-v23r2-press_g400-e10-press-s0 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s1 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s2 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s3 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s4 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s5 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s6 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s7 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s8 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-press_g400-e10-press-s9 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s0 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s1 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s2 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s3 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s4 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s5 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s6 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s7 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s8 closed_loop after A40-V23-C40-gate-r2
  A40-v23r2-c40ref-press_fast_e30-press-s9 closed_loop after A40-V23-C40-gate-r2
  A40-V23-C40-ext-verdict shell       after A40-v23r2-press_g400-e10-press-s0, A40-v23r2-press_g400-e10-press-s1, A40-v23r2-press_g400-e10-press-s2, A40-v23r2-press_g400-e10-press-s3, A40-v23r2-press_g400-e10-press-s4, A40-v23r2-press_g400-e10-press-s5, A40-v23r2-press_g400-e10-press-s6, A40-v23r2-press_g400-e10-press-s7, A40-v23r2-press_g400-e10-press-s8, A40-v23r2-press_g400-e10-press-s9, A40-v23r2-c40ref-press_fast_e30-press-s0, A40-v23r2-c40ref-press_fast_e30-press-s1, A40-v23r2-c40ref-press_fast_e30-press-s2, A40-v23r2-c40ref-press_fast_e30-press-s3, A40-v23r2-c40ref-press_fast_e30-press-s4, A40-v23r2-c40ref-press_fast_e30-press-s5, A40-v23r2-c40ref-press_fast_e30-press-s6, A40-v23r2-c40ref-press_fast_e30-press-s7, A40-v23r2-c40ref-press_fast_e30-press-s8, A40-v23r2-c40ref-press_fast_e30-press-s9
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
  A40-c41desc-joint4-swapT-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-c41desc-joint4-swapT-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-c41desc-joint4-swapT-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-c41desc-joint4-swapT-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-c41desc-joint4-swapT-report shell       after A40-c41desc-joint4-swapT-s1, A40-c41desc-joint4-swapT-s2, A40-c41desc-joint4-swapT-s3, A40-c41desc-joint4-swapT-s4
  A40-d18b-swapT_joint3_s18-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d18b-swapT_joint3_s18-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d18b-swapT_joint3_s18-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d18b-swapT_joint3_s18-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d18b-swapT_joint3_s18-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-d18b-swapT_joint3_s18-report shell       after A40-d18b-swapT_joint3_s18-s0, A40-d18b-swapT_joint3_s18-s1, A40-d18b-swapT_joint3_s18-s2, A40-d18b-swapT_joint3_s18-s3, A40-d18b-swapT_joint3_s18-s4
  A40-c47-gen-ranking shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rank-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-rank_joint4-e10-rearr-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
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
  A40-V23-C46-report-e10e20 shell       after A40-v23-rank_joint4-e10-rank-s4, A40-v23-rank_joint4-e10-rank-s5, A40-v23-rank_joint4-e10-rank-s6, A40-v23-rank_joint4-e10-rank-s7, A40-v23-rank_joint4-e10-rank-s8, A40-v23-rank_joint4-e10-rank-s9, A40-v23-rank_joint4-e10-rearr-s0, A40-v23-rank_joint4-e10-rearr-s1, A40-v23-rank_joint4-e10-rearr-s2, A40-v23-rank_joint4-e10-rearr-s3, A40-v23-rank_joint4-e10-rearr-s4, A40-v23-rank_joint4-e10-rearr-s5, A40-v23-rank_joint4-e10-rearr-s6, A40-v23-rank_joint4-e10-rearr-s7, A40-v23-rank_joint4-e10-rearr-s8, A40-v23-rank_joint4-e10-rearr-s9, A40-v23-rank_joint4-e20-rank-s0, A40-v23-rank_joint4-e20-rank-s1, A40-v23-rank_joint4-e20-rank-s2, A40-v23-rank_joint4-e20-rank-s3, A40-v23-rank_joint4-e20-rank-s4, A40-v23-rank_joint4-e20-rank-s5, A40-v23-rank_joint4-e20-rank-s6, A40-v23-rank_joint4-e20-rank-s7, A40-v23-rank_joint4-e20-rank-s8, A40-v23-rank_joint4-e20-rank-s9, A40-v23-rank_joint4-e20-rearr-s0, A40-v23-rank_joint4-e20-rearr-s1, A40-v23-rank_joint4-e20-rearr-s2, A40-v23-rank_joint4-e20-rearr-s3, A40-v23-rank_joint4-e20-rearr-s4, A40-v23-rank_joint4-e20-rearr-s5, A40-v23-rank_joint4-e20-rearr-s6, A40-v23-rank_joint4-e20-rearr-s7, A40-v23-rank_joint4-e20-rearr-s8, A40-v23-rank_joint4-e20-rearr-s9
  A40-v23-press_g400-e5-press-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-press_g400-e5-press-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23-press_g400-e5-press-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-v23off-press_g400-e10-press-s0 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23off-press_g400-e10-press-s1 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23off-press_g400-e10-press-s2 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23off-press_g400-e10-press-s3 closed_loop after A40-v23-press_g400-e10-smoke
  A40-v23off-press_g400-e10-press-s4 closed_loop after A40-v23-press_g400-e10-smoke
  A40-V23-C40-report-e5-off shell       after A40-v23-press_g400-e5-press-s7, A40-v23-press_g400-e5-press-s8, A40-v23-press_g400-e5-press-s9, A40-v23off-press_g400-e10-press-s0, A40-v23off-press_g400-e10-press-s1, A40-v23off-press_g400-e10-press-s2, A40-v23off-press_g400-e10-press-s3, A40-v23off-press_g400-e10-press-s4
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
  A40-v23-joint9-e10-smoke-put closed_loop on hold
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
  A40-v23-joint9-e10-cover-s0 closed_loop on hold
  A40-v23-joint9-e10-cover-s1 closed_loop on hold
  A40-v23-joint9-e10-cover-s2 closed_loop on hold
  A40-v23-joint9-e10-cover-s3 closed_loop on hold
  A40-v23-joint9-e10-cover-s4 closed_loop on hold
  A40-v23-joint9-e10-cover-s5 closed_loop on hold
  A40-v23-joint9-e10-cover-s6 closed_loop on hold
  A40-v23-joint9-e10-cover-s7 closed_loop on hold
  A40-v23-joint9-e10-cover-s8 closed_loop on hold
  A40-v23-joint9-e10-cover-s9 closed_loop on hold
  A40-v23-joint9-e10-batt-s0 closed_loop on hold
  A40-v23-joint9-e10-batt-s1 closed_loop on hold
  A40-v23-joint9-e10-batt-s2 closed_loop on hold
  A40-v23-joint9-e10-batt-s3 closed_loop on hold
  A40-v23-joint9-e10-batt-s4 closed_loop on hold
  A40-v23-joint9-e10-batt-s5 closed_loop on hold
  A40-v23-joint9-e10-batt-s6 closed_loop on hold
  A40-v23-joint9-e10-batt-s7 closed_loop on hold
  A40-v23-joint9-e10-batt-s8 closed_loop on hold
  A40-v23-joint9-e10-batt-s9 closed_loop on hold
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
  A40-v23-joint9-e10-rank-s0 closed_loop on hold
  A40-v23-joint9-e10-rank-s1 closed_loop on hold
  A40-v23-joint9-e10-rank-s2 closed_loop on hold
  A40-v23-joint9-e10-rank-s3 closed_loop on hold
  A40-v23-joint9-e10-rank-s4 closed_loop on hold
  A40-v23-joint9-e10-rank-s5 closed_loop on hold
  A40-v23-joint9-e10-rank-s6 closed_loop on hold
  A40-v23-joint9-e10-rank-s7 closed_loop on hold
  A40-v23-joint9-e10-rank-s8 closed_loop on hold
  A40-v23-joint9-e10-rank-s9 closed_loop on hold
  A40-v23-joint9-e10-press-s0 closed_loop on hold
  A40-v23-joint9-e10-press-s1 closed_loop on hold
  A40-v23-joint9-e10-press-s2 closed_loop on hold
  A40-v23-joint9-e10-press-s3 closed_loop on hold
  A40-v23-joint9-e10-press-s4 closed_loop on hold
  A40-v23-joint9-e10-press-s5 closed_loop on hold
  A40-v23-joint9-e10-press-s6 closed_loop on hold
  A40-v23-joint9-e10-press-s7 closed_loop on hold
  A40-v23-joint9-e10-press-s8 closed_loop on hold
  A40-v23-joint9-e10-press-s9 closed_loop on hold
  A40-v23-joint9-e10-obs-s0 closed_loop on hold
  A40-v23-joint9-e10-obs-s1 closed_loop on hold
  A40-v23-joint9-e10-obs-s2 closed_loop on hold
  A40-v23-joint9-e10-obs-s3 closed_loop on hold
  A40-v23-joint9-e10-obs-s4 closed_loop on hold
  A40-v23-joint9-e10-obs-s5 closed_loop on hold
  A40-v23-joint9-e10-obs-s6 closed_loop on hold
  A40-v23-joint9-e10-obs-s7 closed_loop on hold
  A40-v23-joint9-e10-obs-s8 closed_loop on hold
  A40-v23-joint9-e10-obs-s9 closed_loop on hold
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
  A40-v22-swapT_ar_s18-e30-smoke closed_loop after A40-fetch-swapT_ar_s18-e30
  A40-v22-swapT_ar_s18-e30-swapT-s0 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s1 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s2 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s3 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s4 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s5 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s6 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s7 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s8 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-v22-swapT_ar_s18-e30-swapT-s9 closed_loop after A40-v22-swapT_ar_s18-e30-smoke
  A40-V22-DESC-fill_swapT shell       after A40-v22-swapT_ar_s18-e30-swapT-s0, A40-v22-swapT_ar_s18-e30-swapT-s1, A40-v22-swapT_ar_s18-e30-swapT-s2, A40-v22-swapT_ar_s18-e30-swapT-s3, A40-v22-swapT_ar_s18-e30-swapT-s4, A40-v22-swapT_ar_s18-e30-swapT-s5, A40-v22-swapT_ar_s18-e30-swapT-s6, A40-v22-swapT_ar_s18-e30-swapT-s7, A40-v22-swapT_ar_s18-e30-swapT-s8, A40-v22-swapT_ar_s18-e30-swapT-s9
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
  A40-V23-C41-gate-r2-swapT attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-rearr attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-put attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V23-C41-gate-r2-swap attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-d18-gate       attempt 3: rc=3: non-zero exit  -> now done ERROR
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
  A40-fetch-swapT_ar_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now running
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
  12-05 23:31  A40-v23-rank_joint4-e10-rank-s3 DONE          blocks_ranking_try/on n=40  prog=0.00
  12-05 23:44  A40-v23-rearr_pw_h100_wa22-e30-rearr-s6 DONE          rearrange_blocks/on n=88  prog=0.00
  12-05 23:47  A40-v23-rearr_pw_h100_wa22-avg10-smoke PASS          rearrange_blocks/on n=1  prog=0.00
  12-05 23:48  A40-v23-rearr_pw_h100_wa22-e30-rearr-s8 DONE          rearrange_blocks/on n=91  prog=0.00
  12-05 23:49  A40-v23-rearr_pw_h100_wa22-e30-rearr-s5 DONE          rearrange_blocks/on n=92  prog=0.00
  12-05 23:50  A40-v23-rearr_pw_h100_wa22-e30-rearr-s7 DONE          rearrange_blocks/on n=93  prog=0.00
  12-06 00:18  A40-c41desc-joint4-swapT-s0 DONE          swap_T/on n=10  prog=0.00
  12-06 00:18  A40-v23-rearr_pw_h100_wa22-e30-rearr-s9 DONE          rearrange_blocks/on n=100  prog=0.00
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log):
```
[fetch] 2026-12-05 14:23:26 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:28:26 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:33:27 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:38:27 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:43:28 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:48:28 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:53:29 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 14:58:30 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:03:30 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:08:31 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:13:31 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:18:32 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:23:32 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:28:33 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:33:33 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:38:34 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:43:34 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:48:35 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:53:35 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 15:58:36 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 16:03:37 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 16:08:37 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 16:13:38 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 16:18:38 waiting for exports/rearr_pw_long_e60 on the relay
[fetch] 2026-12-05 16:23:39 waiting for exports/rearr_pw_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e60.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-11-30 14:11:00 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[fetch] 2026-12-05 14:23:22 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:28:23 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:33:23 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:38:24 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:48:25 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 14:58:26 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:08:27 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:13:28 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:18:28 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:23:29 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:28:29 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:33:30 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:38:30 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:43:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:53:32 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 16:03:33 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 16:13:34 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 16:18:35 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
[fetch] 2026-12-05 16:23:35 waiting for exports/rearr_pw_h100_long_s18_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e60.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-11-30 14:11:01 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e60 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long_s18-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log):
```
[fetch] 2026-12-05 14:23:22 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:33:23 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 14:58:26 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:08:27 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:18:28 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:28:29 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:38:30 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_h100_long_e60 on the relay
[fetch] 2026-12-05 16:23:35 waiting for exports/rearr_pw_h100_long_e60 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e60.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-11-30 14:11:01 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e60 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_long-e60: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e60.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log):
```
[fetch] 2026-12-05 14:23:24 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:28:24 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:33:25 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:38:26 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:43:26 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:48:27 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:53:27 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 14:58:28 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:03:28 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:08:29 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:13:29 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:18:30 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:23:30 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:28:31 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:33:31 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:38:32 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:43:32 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:48:33 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:53:33 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 15:58:34 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 16:03:35 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 16:08:35 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 16:13:36 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 16:18:36 waiting for exports/swapT_joint3_ow_e30 on the relay
[fetch] 2026-12-05 16:23:37 waiting for exports/swapT_joint3_ow_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-03 08:56:43 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log):
```
[fetch] 2026-12-05 14:23:24 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:28:24 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:33:25 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:38:25 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:43:26 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:48:27 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:53:27 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 14:58:28 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:03:28 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:08:29 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:13:29 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:18:30 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:23:30 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:28:31 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:33:31 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:38:32 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:43:32 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:48:33 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:53:33 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 15:58:34 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 16:03:35 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 16:08:35 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 16:13:36 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 16:18:36 waiting for exports/rearr_pw_long_e45 on the relay
[fetch] 2026-12-05 16:23:37 waiting for exports/rearr_pw_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_long-e45.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_long-e45.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:48:30 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/rearr_pw_h100_long_s18_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long_s18-e45.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long_s18-e45 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-rearr_pw_h100_long_s18-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long_s18-e45.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log):
```
[fetch] 2026-12-05 14:23:22 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:33:23 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:48:25 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 14:58:26 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:08:27 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:18:28 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:28:29 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:38:30 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:43:31 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:53:32 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 16:03:33 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 16:13:34 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_h100_long_e45 on the relay
[fetch] 2026-12-05 16:23:35 waiting for exports/rearr_pw_h100_long_e45 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_long-e45.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_long-e45 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_long-e45: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_long-e45.log
```

## A40-v23-rearr_pw_h100_wa19-e30-rearr-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-e30-rearr-s5.log):
```
joint4p_e20/on          rearrange_blocks 100     0.93  [0.86,0.97]      1.00    0.93      412        -        -        -    0.6
joint4p_e30/on          press_button     100     0.11  [0.06,0.19]         -    0.00     1384        -        -        -    0.6
joint4p_e30/on          put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      342        -        -        -    0.6
joint4p_e30/on          rearrange_blocks 100     0.95  [0.89,0.98]      1.00    0.95      404        -        -        -    0.6
joint4p_e30/on          swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      592        -        -        -    0.6
rearr_pw_h100_wa19_e30/onrearrange_blocks  77     0.84  [0.75,0.91]      1.00    0.84      434        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on  77     8       4      57        8  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on  77    43       6      22        6  0.004
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on  77    49      10      16        2  0.327
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on  77    61      11       4        1  0.118
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on  77    63      12       2        0  0.013

[summary] 1277 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:36:09 A40-v23-rearr_pw_h100_wa19-e30-rearr-s5: DONE  rearrange_blocks/on n=77  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-e30-rearr-s6 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-e30-rearr-s6.log):
```
joint4p_e20/on          rearrange_blocks 100     0.93  [0.86,0.97]      1.00    0.93      412        -        -        -    0.6
joint4p_e30/on          press_button     100     0.11  [0.06,0.19]         -    0.00     1384        -        -        -    0.6
joint4p_e30/on          put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      342        -        -        -    0.6
joint4p_e30/on          rearrange_blocks 100     0.95  [0.89,0.98]      1.00    0.95      404        -        -        -    0.6
joint4p_e30/on          swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      592        -        -        -    0.6
rearr_pw_h100_wa19_e30/onrearrange_blocks  87     0.83  [0.73,0.89]      1.00    0.83      440        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on  87     9       5      63       10  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on  87    47       7      25        8  0.002
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on  87    56      12      16        3  0.572
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on  87    68      14       4        1  0.031
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on  87    69      15       3        0  0.008

[summary] 1287 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:46:15 A40-v23-rearr_pw_h100_wa19-e30-rearr-s6: DONE  rearrange_blocks/on n=87  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-e30-rearr-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-e30-rearr-s7.log):
```
joint4p_e20/on          rearrange_blocks 100     0.93  [0.86,0.97]      1.00    0.93      412        -        -        -    0.6
joint4p_e30/on          press_button     100     0.11  [0.06,0.19]         -    0.00     1384        -        -        -    0.6
joint4p_e30/on          put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      342        -        -        -    0.6
joint4p_e30/on          rearrange_blocks 100     0.95  [0.89,0.98]      1.00    0.95      404        -        -        -    0.6
joint4p_e30/on          swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      592        -        -        -    0.6
rearr_pw_h100_wa19_e30/onrearrange_blocks  88     0.83  [0.74,0.89]      1.00    0.83      439        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on  88     9       5      64       10  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on  88    48       7      25        8  0.002
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on  88    56      12      17        3  0.458
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on  88    68      14       5        1  0.064
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on  88    69      15       4        0  0.019

[summary] 1288 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:48:25 A40-v23-rearr_pw_h100_wa19-e30-rearr-s7: DONE  rearrange_blocks/on n=88  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-e30-rearr-s8 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-e30-rearr-s8.log):
```
joint4p_e20/on          rearrange_blocks 100     0.93  [0.86,0.97]      1.00    0.93      412        -        -        -    0.6
joint4p_e30/on          press_button     100     0.11  [0.06,0.19]         -    0.00     1384        -        -        -    0.6
joint4p_e30/on          put_back_block   100     1.00  [0.96,1.00]      1.00    1.00      342        -        -        -    0.6
joint4p_e30/on          rearrange_blocks 100     0.95  [0.89,0.98]      1.00    0.95      404        -        -        -    0.6
joint4p_e30/on          swap_blocks      100     0.99  [0.95,1.00]      1.00    0.99      592        -        -        -    0.6
rearr_pw_h100_wa19_e30/onrearrange_blocks  90     0.83  [0.74,0.90]      1.00    0.83      438        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on  90    11       5      64       10  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on  90    49       7      26        8  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on  90    57      12      18        3  0.362
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on  90    70      14       5        1  0.064
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on  90    71      15       4        0  0.019

[summary] 1290 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:51:50 A40-v23-rearr_pw_h100_wa19-e30-rearr-s8: DONE  rearrange_blocks/on n=90  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-e30-rearr-s9 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-e30-rearr-s9.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  13     2       0      11        0  0.001
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  13     6       0       7        0  0.016
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  13    11       0       2        0  0.500
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  13    12       0       1        0  1.000
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  13    13       0       0        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  13    11       2       0        0  0.500

[summary] 1313 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 01:23:47 A40-v23-rearr_pw_h100_wa19-e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-smoke (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-smoke.log):
```
[decide] 2026-12-04 16:55:00 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=224/700 hist=3 policy=0.6s elapsed=80s
[decide] 2026-12-04 16:55:17 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=256/700 hist=3 policy=0.6s elapsed=97s
[decide] 2026-12-04 16:55:27 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=288/700 hist=3 policy=0.6s elapsed=107s
[decide] 2026-12-04 16:55:37 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=320/700 hist=3 policy=0.6s elapsed=117s
[decide] 2026-12-04 16:55:47 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=352/700 hist=3 policy=0.6s elapsed=127s
[decide] 2026-12-04 16:55:57 rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 frame=384/700 hist=3 policy=0.6s elapsed=137s
[closed-loop] 2026-12-04 16:56:01 done  rearr_pw_h100_wa19_avg10_smoke/on rearrange_blocks seed=4300000 success=True targets=391/700 reward=1.0 lift=0.12134259939193726  184s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      292        -        -        -    0.6
joint4_e20_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.6
joint4p_e10_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e20_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e30_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
rearr_pw_h100_wa19_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      391        -        -        -    0.6
rearr_pw_h100_wa19_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      382        -        -        -    0.6

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000

[summary] 7 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:56:10 A40-v23-rearr_pw_h100_wa19-avg10-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s0.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  24     7       0      16        1  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  24    15       1       8        0  0.039
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  24    20       1       3        0  0.625
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  24    22       1       1        0  1.000
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  24    23       1       0        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  24    19       4       0        1  0.125

[summary] 1324 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 01:33:24 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s0: DONE  rearrange_blocks/on n=24  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s1 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s1.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  26     7       0      17        2  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  26    15       2       9        0  0.065
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  26    20       2       4        0  0.688
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  26    23       2       1        0  1.000
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  26    24       2       0        0  0.500
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  26    20       4       1        1  0.375

[summary] 1326 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 01:35:12 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s1: DONE  rearrange_blocks/on n=26  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s2.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  49     9       0      36        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  49    31       4      14        0  0.031
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  49    32       4      13        0  0.049
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  49    44       4       1        0  0.375
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  49    44       4       1        0  0.375
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  49    39       6       3        1  0.508

[summary] 1349 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 01:55:51 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s2: DONE  rearrange_blocks/on n=49  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s3 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s3.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  54     9       1      39        5  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  54    32       5      16        1  0.027
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  54    34       6      14        0  0.115
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  54    46       5       2        1  0.453
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  54    47       6       1        0  0.125
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  54    42       6       3        3  0.508

[summary] 1354 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:01:14 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s3: DONE  rearrange_blocks/on n=54  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s4.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  68    11       1      51        5  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  68    39       5      23        1  0.001
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  68    46       6      16        0  0.052
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  68    60       5       2        1  0.453
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  68    60       6       2        0  0.289
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  68    54       8       3        3  0.227

[summary] 1368 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:12:04 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s4: DONE  rearrange_blocks/on n=68  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s5 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s5.log):
```

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10/on            vs joint4_e20/on            200    51      19      90       40  0.000
  joint4_e10/on            vs joint4p_e10/on           100    12       5      63       20  0.000
  joint4_e10/on            vs joint4p_e20/on           100    16       1      77        6  0.000
  joint4_e10/on            vs joint4p_e30/on           100    16       1      79        4  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_avg10/on  69    11       1      52        5  0.000
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  69    39       5      24        1  0.001
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  69    47       6      16        0  0.052
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  69    61       5       2        1  0.453
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  69    61       6       2        0  0.289
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  69    54       9       3        3  0.146

[summary] 1369 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:12:08 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s5: DONE  rearrange_blocks/on n=69  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s6.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on   5     0       0       4        1  0.125
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  91    48       8      31        4  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on   5     1       0       3        1  0.250
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  91    59      11      20        1  0.150
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  91    76      10       3        2  0.092
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on   5     3       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  91    76      12       3        0  0.035
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  91    67      12       7        5  0.359
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on   5     4       0       0        1  1.000

[summary] 1396 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:36:00 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s6: DONE  rearrange_blocks/on n=91  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s7.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on   5     0       0       4        1  0.125
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  93    49       8      32        4  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on   5     1       0       3        1  0.250
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  93    60      11      21        1  0.110
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  93    77      10       4        2  0.180
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on   5     3       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  93    76      12       5        0  0.143
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  93    69      12       7        5  0.359
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on   5     4       1       0        0  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on   5     4       0       0        1  1.000

[summary] 1398 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:37:09 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s7: DONE  rearrange_blocks/on n=93  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s8 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s8.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on   7     1       0       5        1  0.062
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  96    50       8      34        4  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on   7     2       0       4        1  0.125
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  96    61      11      23        1  0.058
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on   7     6       1       0        0  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  96    79      10       5        2  0.302
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on   7     5       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  96    79      12       5        0  0.143
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on   7     6       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  96    72      12       7        5  0.359
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on   7     6       1       0        0  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on   7     6       0       0        1  1.000

[summary] 1403 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:41:54 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s8: DONE  rearrange_blocks/on n=96  prog=0.00
```

## A40-v23-rearr_pw_h100_wa19-avg10-rearr-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s9.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  16     5       1       7        3  0.070
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  16     8       1       4        3  0.375
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  16    11       3       1        1  0.625
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  16    11       4       1        0  0.375
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  16    12       4       0        0  0.125
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  16    11       4       1        0  0.375
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  16    10       2       2        2  1.000

[summary] 1416 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa19-avg10-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:54:10 A40-v23-rearr_pw_h100_wa19-avg10-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-smoke (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-smoke.log):
```
[decide] 2026-12-04 16:58:33 rearr_pw_h100_wa20_e30_smoke/on rearrange_blocks seed=4300000 frame=320/700 hist=3 policy=0.5s elapsed=101s
[decide] 2026-12-04 16:58:42 rearr_pw_h100_wa20_e30_smoke/on rearrange_blocks seed=4300000 frame=352/700 hist=3 policy=0.5s elapsed=111s
[decide] 2026-12-04 16:58:52 rearr_pw_h100_wa20_e30_smoke/on rearrange_blocks seed=4300000 frame=384/700 hist=3 policy=0.5s elapsed=120s
[closed-loop] 2026-12-04 16:58:55 done  rearr_pw_h100_wa20_e30_smoke/on rearrange_blocks seed=4300000 success=True targets=388/700 reward=1.0 lift=0.12034475803375244  166s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      292        -        -        -    0.6
joint4_e20_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.6
joint4p_e10_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e20_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e30_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
rearr_pw_h100_wa19_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      391        -        -        -    0.6
rearr_pw_h100_wa19_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      382        -        -        -    0.6
rearr_pw_h100_wa20_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      388        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000

[summary] 8 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 00:59:04 A40-v23-rearr_pw_h100_wa20-e30-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s0 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s0.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  14     5       1       6        2  0.125
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on  99    51       8      36        4  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  14     7       1       4        2  0.375
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on  99    63      11      24        1  0.041
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  14    10       2       1        1  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on  99    82      10       5        2  0.302
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  14    10       3       1        0  0.625
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on  99    82      12       5        0  0.143
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  14    11       3       0        0  0.250
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on  99    75      12       7        5  0.359
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  14    10       3       1        0  0.625
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  14     9       2       2        1  1.000

[summary] 1413 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 02:52:29 A40-v23-rearr_pw_h100_wa20-e30-rearr-s0: DONE  rearrange_blocks/on n=14  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s1 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s1.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  46     7       1      29        9  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  46    27       4       9        6  0.267
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  46    28       7       8        3  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  46    34      10       2        0  0.039
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  46    36       9       0        1  0.004
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  46    34       8       2        2  0.109
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  46    31       8       5        2  0.581

[summary] 1446 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 03:19:29 A40-v23-rearr_pw_h100_wa20-e30-rearr-s1: DONE  rearrange_blocks/on n=46  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s2 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s2.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  49     8       1      31        9  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  49    29       4      10        6  0.180
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  49    29       7      10        3  0.629
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  49    37      10       2        0  0.039
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  49    39       9       0        1  0.004
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  49    37       8       2        2  0.109
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  49    34       8       5        2  0.581

[summary] 1449 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 03:22:01 A40-v23-rearr_pw_h100_wa20-e30-rearr-s2: DONE  rearrange_blocks/on n=49  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s3.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  51     9       1      32        9  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  51    31       4      10        6  0.180
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  51    31       7      10        3  0.629
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  51    38      10       3        0  0.092
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  51    41       9       0        1  0.004
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  51    38       8       3        2  0.227
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  51    35       8       6        2  0.791

[summary] 1451 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 03:23:24 A40-v23-rearr_pw_h100_wa20-e30-rearr-s3: DONE  rearrange_blocks/on n=51  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s4 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s4.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  57    10       1      37        9  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  57    37       4      10        6  0.180
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  57    36       7      11        3  0.481
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  57    44      10       3        0  0.092
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  57    46       9       1        1  0.021
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  57    44       8       3        2  0.227
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  57    41       8       6        2  0.791

[summary] 1457 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 03:32:03 A40-v23-rearr_pw_h100_wa20-e30-rearr-s4: DONE  rearrange_blocks/on n=57  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s5 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s5.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  70    11       1      47       11  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  70    42       4      16        8  0.012
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  70    43       9      15        3  0.307
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  70    54      12       4        0  0.077
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  70    57      11       1        1  0.006
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  70    55       9       3        3  0.146
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  70    50       8       8        4  1.000

[summary] 1470 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 03:48:35 A40-v23-rearr_pw_h100_wa20-e30-rearr-s5: DONE  rearrange_blocks/on n=70  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s6.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  77    12       2      51       12  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  77    47       5      16        9  0.027
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  77    48      11      15        3  0.557
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  77    59      14       4        0  0.031
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  77    62      12       1        2  0.003
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  77    60      11       3        3  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  77    54      10       9        4  1.000

[summary] 1477 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 04:01:26 A40-v23-rearr_pw_h100_wa20-e30-rearr-s6: DONE  rearrange_blocks/on n=77  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s7 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s7.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  81    12       2      53       14  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  81    48       5      17       11  0.017
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  81    49      12      16        4  0.572
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  81    60      16       5        0  0.027
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  81    63      14       2        2  0.004
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  81    62      11       3        5  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  81    56      11       9        5  0.824

[summary] 1481 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 04:10:56 A40-v23-rearr_pw_h100_wa20-e30-rearr-s7: DONE  rearrange_blocks/on n=81  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s8 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s8.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on  99    13       4      64       18  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on  99    54       5      23       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on  99    57      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on  99    70      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on  99    74      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on  99    71      16       6        6  0.052
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on  99    66      16      11        6  0.442

[summary] 1499 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 04:43:34 A40-v23-rearr_pw_h100_wa20-e30-rearr-s8: DONE  rearrange_blocks/on n=99  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-e30-rearr-s9 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-e30-rearr-s9.log):
```
  joint4_e10/on            vs rearr_pw_h100_wa19_e30/on 100    12       5      71       12  0.000
  joint4_e10/on            vs rearr_pw_h100_wa20_e30/on 100    13       4      65       18  0.000
  joint4_e20/on            vs joint4p_e10/on           100    49      10      26       15  0.011
  joint4_e20/on            vs joint4p_e20/on           100    56       3      37        4  0.000
  joint4_e20/on            vs joint4p_e30/on           100    56       3      39        2  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_avg10/on 100    51       8      36        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa19_e30/on 100    51       8      32        9  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442

[summary] 1500 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 04:46:12 A40-v23-rearr_pw_h100_wa20-e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-smoke (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-smoke.log):
```

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e10_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      292        -        -        -    0.6
joint4_e20_smoke/on     swap_T             1     1.00  [0.21,1.00]         -    1.00      289        -        -        -    0.6
joint4p_e10_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e20_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e30_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
rearr_pw_h100_wa19_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      391        -        -        -    0.6
rearr_pw_h100_wa19_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      382        -        -        -    0.6
rearr_pw_h100_wa20_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      387        -        -        -    0.6
rearr_pw_h100_wa20_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      388        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000

[summary] 9 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 04:44:30 A40-v23-rearr_pw_h100_wa20-avg10-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s0 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s0.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  34    22       2       8        2  0.109
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  34    24       4       6        0  0.754
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  34    29       4       1        0  0.375
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  34    30       4       0        0  0.125
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  34    28       3       2        1  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  34    29       0       1        4  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  34    26       4       2        2  0.688

[summary] 1534 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 05:22:59 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s0: DONE  rearrange_blocks/on n=34  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s1.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  32    21       1       8        2  0.039
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  32    23       3       6        0  0.508
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  32    28       3       1        0  0.625
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  32    29       3       0        0  0.250
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  32    27       3       2        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  32    28       0       1        3  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  32    25       4       1        2  0.375

[summary] 1532 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 05:20:45 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s1: DONE  rearrange_blocks/on n=32  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s2.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  41    27       2      10        2  0.039
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  41    26       4      11        0  0.118
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  41    35       4       2        0  0.688
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  41    37       4       0        0  0.125
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  41    34       3       3        1  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  41    34       0       3        4  0.250
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  41    31       6       2        2  0.289

[summary] 1541 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 05:30:45 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s2: DONE  rearrange_blocks/on n=41  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s3 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s3.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  40    26       2      10        2  0.039
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  40    26       4      10        0  0.180
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  40    34       4       2        0  0.688
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  40    36       4       0        0  0.125
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  40    33       3       3        1  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  40    33       0       3        4  0.250
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  40    30       6       2        2  0.289

[summary] 1540 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 05:30:20 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s3: DONE  rearrange_blocks/on n=40  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s4 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s4.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  58    39       2      15        2  0.002
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  58    39       4      15        0  0.019
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  58    51       4       3        0  1.000
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  58    52       4       2        0  0.688
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  58    50       3       4        1  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  58    50       0       4        4  0.125
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  58    46       8       2        2  0.109

[summary] 1558 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 05:56:48 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s4: DONE  rearrange_blocks/on n=58  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s5.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  63    40       2      18        3  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  63    43       5      15        0  0.041
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  63    55       5       3        0  0.727
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  63    56       5       2        0  0.453
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  63    54       3       4        2  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  63    53       0       5        5  0.062
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  63    49       9       2        3  0.065

[summary] 1563 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:03:53 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s5: DONE  rearrange_blocks/on n=63  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s6 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s6.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  86    51       4      28        3  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  86    60       7      19        0  0.029
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  86    74       7       5        0  0.774
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  86    77       6       2        1  0.289
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  86    72       5       7        2  0.774
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  86    69       2      10        5  0.039
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  86    66      13       3        4  0.021

[summary] 1586 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:28:10 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s6: DONE  rearrange_blocks/on n=86  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s7 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s7.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  95    54       4      32        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  95    63       8      23        1  0.011
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  95    79       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  95    82       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  95    78       5       8        4  0.581
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  95    75       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  95    72      14       3        6  0.013

[summary] 1595 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:38:09 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s7: DONE  rearrange_blocks/on n=95  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s8 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s8.log):
```
  joint4_e20/on            vs rearr_pw_h100_wa20_avg10/on  97    54       4      34        5  0.000
  joint4_e20/on            vs rearr_pw_h100_wa20_e30/on 100    54       5      24       17  0.001
  joint4p_e10/on           vs joint4p_e20/on           200    72       6      43       79  0.000
  joint4p_e10/on           vs joint4p_e30/on           200    73       5      33       89  0.000
  joint4p_e10/on           vs rearr_pw_h100_wa19_avg10/on 100    63      12      24        1  0.065
  joint4p_e10/on           vs rearr_pw_h100_wa19_e30/on 100    62      13      21        4  0.229
  joint4p_e10/on           vs rearr_pw_h100_wa20_avg10/on  97    64       8      24        1  0.007
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on  97    81       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on  97    84       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on  97    80       5       8        4  0.581
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on  97    77       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on  97    72      16       3        6  0.004

[summary] 1597 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:39:01 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s8: DONE  rearrange_blocks/on n=97  prog=0.00
```

## A40-v23-rearr_pw_h100_wa20-avg10-rearr-s9 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on   4     4       0       0        0  1.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on   4     4       0       0        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on   4     4       0       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on   4     4       0       0        0  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on   4     3       0       1        0  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on   4     3       0       1        0  1.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on   4     3       0       1        0  1.000

[summary] 1604 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa20-avg10-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:48:28 A40-v23-rearr_pw_h100_wa20-avg10-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-smoke (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-smoke.log):
```
joint4p_e20_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
joint4p_e30_smoke/on    press_button       1     0.00  [0.00,0.79]         -    0.00     1500        -        -        -    0.6
rearr_pw_h100_wa19_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      391        -        -        -    0.6
rearr_pw_h100_wa19_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      382        -        -        -    0.6
rearr_pw_h100_wa20_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      387        -        -        -    0.6
rearr_pw_h100_wa20_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      388        -        -        -    0.5
rearr_pw_h100_wa21_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      386        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000

[summary] 10 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 06:36:13 A40-v23-rearr_pw_h100_wa21-e30-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s0 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s0.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  29    24       0       4        1  0.125
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  29    27       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  29    28       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  29    26       1       2        0  1.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  29    23       1       5        0  0.219
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  29    24       1       4        0  0.375
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  29    22       1       6        0  0.125

[summary] 1629 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:13:10 A40-v23-rearr_pw_h100_wa21-e30-rearr-s0: DONE  rearrange_blocks/on n=29  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s1 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s1.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  32    25       0       6        1  0.031
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  32    30       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  32    31       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  32    28       1       3        0  0.625
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  32    26       1       5        0  0.219
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  32    27       1       4        0  0.375
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  32    24       1       7        0  0.070

[summary] 1632 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:14:57 A40-v23-rearr_pw_h100_wa21-e30-rearr-s1: DONE  rearrange_blocks/on n=32  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s2 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s2.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  33    25       0       7        1  0.016
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  33    31       1       1        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  33    32       1       0        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  33    29       1       3        0  0.625
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  33    27       1       5        0  0.219
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  33    28       1       4        0  0.375
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  33    25       1       7        0  0.070

[summary] 1633 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:16:57 A40-v23-rearr_pw_h100_wa21-e30-rearr-s2: DONE  rearrange_blocks/on n=33  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s3.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  56    40       1      14        1  0.001
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  56    51       2       3        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  56    53       2       1        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  56    48       2       6        0  0.289
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  56    44       2      10        0  0.039
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  56    48       2       6        0  0.289
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  56    43       2      11        0  0.022

[summary] 1656 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:37:32 A40-v23-rearr_pw_h100_wa21-e30-rearr-s3: DONE  rearrange_blocks/on n=56  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s4 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s4.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  67    49       1      16        1  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  67    62       2       3        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  67    63       2       2        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  67    59       2       6        0  0.289
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  67    53       2      12        0  0.013
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  67    59       2       6        0  0.289
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  67    54       2      11        0  0.022

[summary] 1667 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:47:55 A40-v23-rearr_pw_h100_wa21-e30-rearr-s4: DONE  rearrange_blocks/on n=67  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s5.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  74    54       2      17        1  0.001
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  74    67       3       4        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  74    69       3       2        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  74    65       3       6        0  0.508
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  74    58       3      13        0  0.021
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  74    65       3       6        0  0.508
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  74    58       3      13        0  0.021

[summary] 1674 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:55:01 A40-v23-rearr_pw_h100_wa21-e30-rearr-s5: DONE  rearrange_blocks/on n=74  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s6.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  72    53       2      16        1  0.001
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  72    66       3       3        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  72    67       3       2        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  72    63       3       6        0  0.508
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  72    57       3      12        0  0.035
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  72    63       3       6        0  0.508
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  72    57       3      12        0  0.035

[summary] 1672 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 07:52:50 A40-v23-rearr_pw_h100_wa21-e30-rearr-s6: DONE  rearrange_blocks/on n=72  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s7.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  91    66       3      20        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  91    80       5       6        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  91    81       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  91    76       4      10        1  0.180
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  91    70       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  91    78       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  91    68       4      18        1  0.004

[summary] 1694 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 08:14:29 A40-v23-rearr_pw_h100_wa21-e30-rearr-s7: DONE  rearrange_blocks/on n=91  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s8 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s8.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on  99    71       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on  99    87       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on  99    89       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on  99    83       4      11        1  0.118
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on  99    78       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on  99    86       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on  99    73       4      21        1  0.001

[summary] 1707 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 08:25:47 A40-v23-rearr_pw_h100_wa21-e30-rearr-s8: DONE  rearrange_blocks/on n=99  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-e30-rearr-s9 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-e30-rearr-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1710 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 08:28:30 A40-v23-rearr_pw_h100_wa21-e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-smoke (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-smoke.log):
```
  joint4_e10_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4_e20_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e30_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000

[summary] 13 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 18:29:08 A40-v23-rearr_pw_h100_wa21-avg10-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          22     2       2       8       10  0.109
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  19    18       1       0        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  19    17       1       1        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  19    16       0       2        1  0.500
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  19    16       0       2        1  0.500
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  19    15       0       3        1  0.250
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  19    18       0       1        0  1.000

[summary] 2141 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 19:08:02 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0: DONE  rearrange_blocks/on n=19  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          22     2       2       8       10  0.109
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  20    19       1       0        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  20    17       1       2        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  20    17       0       2        1  0.500
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  20    17       0       2        1  0.500
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  20    15       0       4        1  0.125
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  20    19       0       1        0  1.000

[summary] 2142 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 19:09:28 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1: DONE  rearrange_blocks/on n=20  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          47     2       4      17       24  0.007
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  38    36       2       0        0  0.500
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  38    33       2       3        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  38    31       1       5        1  0.219
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  38    33       1       3        1  0.625
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  38    30       1       6        1  0.125
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  38    35       1       2        0  1.000

[summary] 2185 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 19:42:08 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2: DONE  rearrange_blocks/on n=38  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          53     2       5      17       29  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  40    37       3       0        0  0.250
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  40    33       3       4        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  40    31       2       6        1  0.289
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  40    34       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  40    31       2       6        1  0.289
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  40    36       1       3        0  0.625

[summary] 2193 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 19:48:04 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3: DONE  rearrange_blocks/on n=40  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          60     3       6      18       33  0.023
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  82    72       6       4        0  0.754
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  82    68       5       8        1  0.581
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  82    64       4      12        2  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  82    71       4       5        2  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  82    65       3      11        3  0.057
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  82    73       3       6        0  0.508

[summary] 2242 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:18:03 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4: DONE  rearrange_blocks/on n=82  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          62     3       6      19       34  0.015
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  95    82       8       5        0  0.581
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  95    77       6      10        2  0.454
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  95    74       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  95    81       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  95    71       3      16        5  0.004
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  95    83       4       7        1  0.549

[summary] 2257 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:28:15 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5: DONE  rearrange_blocks/on n=95  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          61     3       6      18       34  0.023
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  90    79       7       4        0  0.549
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  90    74       5       9        2  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  90    70       4      13        3  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  90    77       4       6        3  0.754
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  90    69       3      14        4  0.013
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  90    79       4       6        1  0.754

[summary] 2251 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:23:54 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6: DONE  rearrange_blocks/on n=90  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          61     3       6      18       34  0.023
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  93    81       7       5        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  93    77       5       9        2  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  93    73       4      13        3  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  93    80       4       6        3  0.754
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  93    71       3      15        4  0.008
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  93    82       4       6        1  0.754

[summary] 2254 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:25:49 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7: DONE  rearrange_blocks/on n=93  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          62     3       6      19       34  0.015
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  99    86       8       5        0  0.581
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  99    81       6      10        2  0.454
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  99    78       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  99    85       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  99    74       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  99    87       4       7        1  0.549

[summary] 2261 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:32:58 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8: DONE  rearrange_blocks/on n=99  prog=0.00
```

## A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          62     3       6      19       34  0.015
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on 100    87       8       5        0  0.581
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549

[summary] 2262 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 20:35:08 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-fetch-rearr_pw_h100_wa22-e30 (done, attempt 1, GPU None)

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
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-e30.log):
```
[fetch] 2026-12-05 11:43:03 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 11:48:03 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 11:53:04 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 11:58:05 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:03:06 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:08:06 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:13:07 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:18:07 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:23:08 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:28:09 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:33:09 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:38:10 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:43:10 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:48:11 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] 2026-12-05 12:53:12 waiting for exports/rearr_pw_h100_wa22_e30 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-05 12:58:12 fetching rearr_pw_h100_wa22_e30 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/rearr_pw_h100_wa22_e30/export_e30.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/rearr_pw_h100_wa22_e30/export_e30.pt (12042506629 bytes)
[relay] get hhyfred/memwam-fullft/exports/rearr_pw_h100_wa22_e30/export_e30.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/rearr_pw_h100_wa22_e30/export_e30.pt.sha256 (80 bytes)
export_e30.pt: OK
total 11760280
drwxr-xr-x   2 root root        4096 Dec  5 13:06 .
drwxr-xr-x 155 root root        4096 Dec  5 12:58 ..
-rw-r--r--   1 root root 12042506629 Dec  5 13:06 export_e30.pt
-rw-r--r--   1 root root          80 Dec  5 13:06 export_e30.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_wa22-e30.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_wa22-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_wa22-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_wa22-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_wa22-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-e30.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rearr_pw_h100_wa22-e30.md
[queue5] 2026-12-05 21:06:31 A40-fetch-rearr_pw_h100_wa22-e30: PASS  rc=0
```

## A40-v23-rearr_pw_h100_wa22-e30-smoke (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-smoke.log):
```
  joint4p_e20_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e30_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000
  rearr_pw_h100_wa21_e30_smoke/on vs rearr_pw_h100_wa22_e30_smoke/on   1     0       1       0        0  1.000

[summary] 15 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 21:14:02 A40-v23-rearr_pw_h100_wa22-e30-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s0 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s0.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  15     5      10       0        0  0.002
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  15     5       9       0        1  0.004
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  15     3       9       2        1  0.065
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  15     3       9       2        1  0.065
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  15     2       9       3        1  0.146
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  15     4      10       1        0  0.012
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  15     5      10       0        0  0.002

[summary] 2305 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 21:58:52 A40-v23-rearr_pw_h100_wa22-e30-rearr-s0: DONE  rearrange_blocks/on n=15  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s1 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s1.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  23    11      12       0        0  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  23    10      11       1        1  0.006
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  23     8      11       3        1  0.057
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  23     8      11       3        1  0.057
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  23     7      11       4        1  0.118
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  23    10      12       1        0  0.003
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  23    11      12       0        0  0.000

[summary] 2318 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 22:14:41 A40-v23-rearr_pw_h100_wa22-e30-rearr-s1: DONE  rearrange_blocks/on n=23  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s2.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  34    15      19       0        0  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  34    14      17       1        2  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  34    12      17       3        2  0.003
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  34    12      18       3        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  34    10      17       5        2  0.017
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  34    14      18       1        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  34    15      18       0        1  0.000

[summary] 2334 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 22:38:46 A40-v23-rearr_pw_h100_wa22-e30-rearr-s2: DONE  rearrange_blocks/on n=34  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s3.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  46    22      24       0        0  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  46    20      21       2        3  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  46    18      20       4        4  0.002
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  46    19      23       3        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  46    16      22       6        2  0.004
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  46    20      23       2        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  46    22      23       0        1  0.000

[summary] 2352 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 22:59:25 A40-v23-rearr_pw_h100_wa22-e30-rearr-s3: DONE  rearrange_blocks/on n=46  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s4 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s4.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  71    35      34       0        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  71    31      33       4        3  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  71    30      30       5        6  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  71    30      35       5        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  71    26      32       9        4  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  71    32      34       3        2  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  71    33      35       2        1  0.000

[summary] 2380 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:27:34 A40-v23-rearr_pw_h100_wa22-e30-rearr-s4: DONE  rearrange_blocks/on n=71  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s5 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s5.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  92    43      46       1        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  92    37      43       7        5  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  92    38      38       6       10  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  92    37      46       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  92    32      39      12        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  92    41      43       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  92    41      46       3        2  0.000

[summary] 2402 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:50:06 A40-v23-rearr_pw_h100_wa22-e30-rearr-s5: DONE  rearrange_blocks/on n=92  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s6 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s6.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  88    41      44       1        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  88    37      41       5        5  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  88    37      37       5        9  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  88    36      44       6        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  88    31      39      11        7  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  88    39      42       3        4  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  88    39      44       3        2  0.000

[summary] 2398 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:44:36 A40-v23-rearr_pw_h100_wa22-e30-rearr-s6: DONE  rearrange_blocks/on n=88  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s7 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s7.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  93    43      46       1        3  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  93    37      44       7        5  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  93    38      39       6       10  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  93    37      47       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  93    32      40      12        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  93    41      44       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  93    41      47       3        2  0.000

[summary] 2403 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:50:54 A40-v23-rearr_pw_h100_wa22-e30-rearr-s7: DONE  rearrange_blocks/on n=93  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s8 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s8.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  91    43      45       1        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  91    37      42       7        5  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  91    38      38       6        9  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  91    37      45       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  91    32      39      12        8  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  91    41      43       3        4  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  91    41      45       3        2  0.000

[summary] 2401 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:48:53 A40-v23-rearr_pw_h100_wa22-e30-rearr-s8: DONE  rearrange_blocks/on n=91  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-e30-rearr-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-e30-rearr-s9.log):
```
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_avg10/on  25    11      13       0        1  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      47       7        6  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_avg10/on  25     8      13       3        1  0.021
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on 100    41      42       6       11  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_avg10/on  25     9      13       2        1  0.007
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on 100    40      51       7        2  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_avg10/on  25     9      12       2        2  0.013
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on 100    34      44      13        9  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_avg10/on  25     9      14       2        0  0.004
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on 100    44      48       3        5  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_avg10/on  25    11      13       0        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on 100    44      51       3        2  0.000
  rearr_pw_h100_wa22_avg10/on vs rearr_pw_h100_wa22_e30/on  25     5       6       7        7  1.000

[summary] 2435 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-06 00:18:32 A40-v23-rearr_pw_h100_wa22-e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-fetch-rearr_pw_h100_wa22-avg10 (done, attempt 1, GPU None)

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
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-avg10.log):
```
[fetch] 2026-12-05 11:53:04 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 11:58:05 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:03:05 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:08:06 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:13:06 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:18:07 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:23:07 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:28:08 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:33:08 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:38:09 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:43:10 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:48:10 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:53:11 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 12:58:11 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] 2026-12-05 13:03:12 waiting for exports/rearr_pw_h100_wa22_avg10 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-05 13:08:13 fetching rearr_pw_h100_wa22_avg10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/rearr_pw_h100_wa22_avg10/export_avg10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/rearr_pw_h100_wa22_avg10/export_avg10.pt (12042510141 bytes)
[relay] get hhyfred/memwam-fullft/exports/rearr_pw_h100_wa22_avg10/export_avg10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/rearr_pw_h100_wa22_avg10/export_avg10.pt.sha256 (82 bytes)
export_avg10.pt: OK
total 11760280
drwxr-xr-x   2 root root        4096 Dec  5 13:17 .
drwxr-xr-x 156 root root        4096 Dec  5 13:08 ..
-rw-r--r--   1 root root 12042510141 Dec  5 13:17 export_avg10.pt
-rw-r--r--   1 root root          82 Dec  5 13:17 export_avg10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_wa22-avg10.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_wa22-avg10 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_wa22-avg10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-avg10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_wa22-avg10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rearr_pw_h100_wa22-avg10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_wa22-avg10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rearr_pw_h100_wa22-avg10.md
[queue5] 2026-12-05 21:18:04 A40-fetch-rearr_pw_h100_wa22-avg10: PASS  rc=0
```

## A40-v23-rearr_pw_h100_wa22-avg10-smoke (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-smoke.log):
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

[summary] 16 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 23:47:34 A40-v23-rearr_pw_h100_wa22-avg10-smoke: PASS  rearrange_blocks/on n=1  prog=0.00
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0 (running, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0.log):
```
[decide] 2026-12-05 16:21:01 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300060 frame=288/700 hist=3 policy=0.6s elapsed=122s
[decide] 2026-12-05 16:21:11 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300060 frame=320/700 hist=3 policy=0.6s elapsed=131s
[decide] 2026-12-05 16:21:21 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300060 frame=352/700 hist=3 policy=0.6s elapsed=141s
[decide] 2026-12-05 16:21:39 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300060 frame=384/700 hist=3 policy=0.6s elapsed=160s
[closed-loop] 2026-12-05 16:21:49 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300060 success=True targets=391/700 reward=1.0 lift=0.12353694438934326  209s
[closed-loop] 2026-12-05 16:21:49 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300070
[decide] 2026-12-05 16:22:33 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=0/700 hist=0 policy=0.5s elapsed=5s
[decide] 2026-12-05 16:22:43 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=32/700 hist=2 policy=0.6s elapsed=15s
[decide] 2026-12-05 16:22:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=64/700 hist=3 policy=0.6s elapsed=25s
[decide] 2026-12-05 16:23:02 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=96/700 hist=3 policy=0.6s elapsed=34s
[decide] 2026-12-05 16:23:12 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=128/700 hist=3 policy=0.6s elapsed=44s
[decide] 2026-12-05 16:23:22 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=160/700 hist=3 policy=0.6s elapsed=54s
[decide] 2026-12-05 16:23:33 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=192/700 hist=3 policy=0.6s elapsed=66s
[decide] 2026-12-05 16:23:49 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=224/700 hist=3 policy=0.6s elapsed=81s
[decide] 2026-12-05 16:23:59 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=256/700 hist=3 policy=0.6s elapsed=91s
[decide] 2026-12-05 16:24:09 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=288/700 hist=3 policy=0.6s elapsed=101s
[decide] 2026-12-05 16:24:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=320/700 hist=3 policy=0.6s elapsed=111s
[decide] 2026-12-05 16:24:28 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=352/700 hist=3 policy=0.6s elapsed=121s
[decide] 2026-12-05 16:24:38 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 frame=384/700 hist=3 policy=0.6s elapsed=131s
[closed-loop] 2026-12-05 16:24:41 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300070 success=True targets=385/700 reward=1.0 lift=0.12171673774719238  172s
[closed-loop] 2026-12-05 16:24:41 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300080 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300080
[decide] 2026-12-05 16:25:34 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300080 frame=0/700 hist=0 policy=0.5s elapsed=11s
[decide] 2026-12-05 16:25:47 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300080 frame=32/700 hist=2 policy=0.6s elapsed=24s
[decide] 2026-12-05 16:26:03 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300080 frame=64/700 hist=3 policy=0.6s elapsed=40s
[decide] 2026-12-05 16:26:13 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300080 frame=96/700 hist=3 policy=0.6s elapsed=50s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0.log):
```

[pool] 2026-12-05 23:48:59 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0 GPU 4 
[pool] 2026-12-05 23:49:07 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1 (running, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1.log):
```
[closed-loop] 2026-12-05 16:20:29 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300071
[decide] 2026-12-05 16:21:18 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=0/700 hist=0 policy=0.5s elapsed=5s
[decide] 2026-12-05 16:21:32 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=32/700 hist=2 policy=0.6s elapsed=20s
[decide] 2026-12-05 16:21:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=64/700 hist=3 policy=0.6s elapsed=39s
[decide] 2026-12-05 16:22:09 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=96/700 hist=3 policy=0.6s elapsed=56s
[decide] 2026-12-05 16:22:18 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=128/700 hist=3 policy=0.6s elapsed=66s
[decide] 2026-12-05 16:22:28 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=160/700 hist=3 policy=0.5s elapsed=76s
[decide] 2026-12-05 16:22:37 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=192/700 hist=3 policy=0.6s elapsed=85s
[decide] 2026-12-05 16:22:47 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=224/700 hist=3 policy=0.6s elapsed=95s
[decide] 2026-12-05 16:22:57 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=256/700 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-05 16:23:06 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=288/700 hist=3 policy=0.6s elapsed=114s
[decide] 2026-12-05 16:23:16 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=320/700 hist=3 policy=0.6s elapsed=124s
[decide] 2026-12-05 16:23:26 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=352/700 hist=3 policy=0.6s elapsed=133s
[decide] 2026-12-05 16:23:44 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=384/700 hist=3 policy=0.6s elapsed=152s
[decide] 2026-12-05 16:23:54 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=416/700 hist=3 policy=0.6s elapsed=161s
[decide] 2026-12-05 16:24:03 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=448/700 hist=3 policy=0.6s elapsed=171s
[decide] 2026-12-05 16:24:13 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=480/700 hist=3 policy=0.6s elapsed=180s
[decide] 2026-12-05 16:24:22 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=512/700 hist=3 policy=0.6s elapsed=190s
[decide] 2026-12-05 16:24:32 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=544/700 hist=3 policy=0.6s elapsed=200s
[decide] 2026-12-05 16:24:42 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=576/700 hist=3 policy=0.6s elapsed=209s
[decide] 2026-12-05 16:24:54 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=608/700 hist=3 policy=0.6s elapsed=222s
[decide] 2026-12-05 16:25:10 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=640/700 hist=3 policy=0.6s elapsed=237s
[decide] 2026-12-05 16:25:22 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 frame=672/700 hist=3 policy=0.6s elapsed=250s
[closed-loop] 2026-12-05 16:25:39 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300071 success=False targets=700/700 reward=0.0 lift=0.1215943694114685  310s
[closed-loop] 2026-12-05 16:25:39 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300081 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300081
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1.log):
```

[pool] 2026-12-05 23:50:16 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1 GPU 6 
[pool] 2026-12-05 23:50:23 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2 (running, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2.log):
```
[closed-loop] 2026-12-05 16:20:24 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300062
[decide] 2026-12-05 16:21:16 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=0/700 hist=0 policy=0.5s elapsed=5s
[decide] 2026-12-05 16:21:30 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=32/700 hist=2 policy=0.6s elapsed=19s
[decide] 2026-12-05 16:21:49 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=64/700 hist=3 policy=0.6s elapsed=38s
[decide] 2026-12-05 16:22:01 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=96/700 hist=3 policy=0.5s elapsed=50s
[decide] 2026-12-05 16:22:15 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=128/700 hist=3 policy=0.5s elapsed=64s
[decide] 2026-12-05 16:22:25 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=160/700 hist=3 policy=0.5s elapsed=74s
[decide] 2026-12-05 16:22:34 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=192/700 hist=3 policy=0.5s elapsed=84s
[decide] 2026-12-05 16:22:44 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=224/700 hist=3 policy=0.6s elapsed=93s
[decide] 2026-12-05 16:22:53 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=256/700 hist=3 policy=0.5s elapsed=102s
[decide] 2026-12-05 16:23:02 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=288/700 hist=3 policy=0.5s elapsed=111s
[decide] 2026-12-05 16:23:14 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=320/700 hist=3 policy=0.7s elapsed=123s
[decide] 2026-12-05 16:23:26 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=352/700 hist=3 policy=0.7s elapsed=136s
[decide] 2026-12-05 16:23:46 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=384/700 hist=3 policy=0.7s elapsed=155s
[decide] 2026-12-05 16:23:58 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=416/700 hist=3 policy=0.7s elapsed=167s
[decide] 2026-12-05 16:24:10 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=448/700 hist=3 policy=0.7s elapsed=179s
[decide] 2026-12-05 16:24:22 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=480/700 hist=3 policy=0.7s elapsed=191s
[decide] 2026-12-05 16:24:34 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=512/700 hist=3 policy=0.7s elapsed=204s
[decide] 2026-12-05 16:24:50 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=544/700 hist=3 policy=0.7s elapsed=219s
[decide] 2026-12-05 16:25:08 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=576/700 hist=3 policy=0.7s elapsed=237s
[decide] 2026-12-05 16:25:23 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=608/700 hist=3 policy=0.7s elapsed=252s
[decide] 2026-12-05 16:25:41 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=640/700 hist=3 policy=0.7s elapsed=270s
[decide] 2026-12-05 16:26:01 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 frame=672/700 hist=3 policy=0.7s elapsed=290s
[closed-loop] 2026-12-05 16:26:14 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300062 success=False targets=700/700 reward=0.0 lift=0.12302714586257935  350s
[closed-loop] 2026-12-05 16:26:14 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300072 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300072
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2.log):
```

[pool] 2026-12-05 23:51:32 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2 GPU 0 
[pool] 2026-12-05 23:51:40 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3 (running, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3.log):
```
[decide] 2026-12-05 16:21:02 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=32/700 hist=2 policy=0.6s elapsed=29s
[decide] 2026-12-05 16:21:12 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=64/700 hist=3 policy=0.6s elapsed=39s
[decide] 2026-12-05 16:21:22 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=96/700 hist=3 policy=0.6s elapsed=49s
[decide] 2026-12-05 16:21:44 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=128/700 hist=3 policy=0.6s elapsed=71s
[decide] 2026-12-05 16:21:59 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=160/700 hist=3 policy=0.6s elapsed=86s
[decide] 2026-12-05 16:22:13 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=192/700 hist=3 policy=0.6s elapsed=100s
[decide] 2026-12-05 16:22:23 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=224/700 hist=3 policy=0.6s elapsed=110s
[decide] 2026-12-05 16:22:33 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=256/700 hist=3 policy=0.6s elapsed=120s
[decide] 2026-12-05 16:22:42 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=288/700 hist=3 policy=0.6s elapsed=130s
[decide] 2026-12-05 16:22:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=320/700 hist=3 policy=0.6s elapsed=140s
[decide] 2026-12-05 16:23:02 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=352/700 hist=3 policy=0.6s elapsed=150s
[decide] 2026-12-05 16:23:13 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=384/700 hist=3 policy=0.6s elapsed=160s
[decide] 2026-12-05 16:23:23 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=416/700 hist=3 policy=0.6s elapsed=170s
[decide] 2026-12-05 16:23:36 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=448/700 hist=3 policy=0.6s elapsed=183s
[decide] 2026-12-05 16:23:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=480/700 hist=3 policy=0.6s elapsed=199s
[decide] 2026-12-05 16:24:02 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=512/700 hist=3 policy=0.6s elapsed=209s
[decide] 2026-12-05 16:24:12 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=544/700 hist=3 policy=0.6s elapsed=219s
[decide] 2026-12-05 16:24:21 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=576/700 hist=3 policy=0.6s elapsed=229s
[decide] 2026-12-05 16:24:31 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=608/700 hist=3 policy=0.6s elapsed=239s
[decide] 2026-12-05 16:24:41 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=640/700 hist=3 policy=0.6s elapsed=249s
[decide] 2026-12-05 16:24:55 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 frame=672/700 hist=3 policy=0.6s elapsed=262s
[closed-loop] 2026-12-05 16:25:11 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300063 success=False targets=700/700 reward=0.0 lift=0.12177926301956177  329s
[closed-loop] 2026-12-05 16:25:11 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300073 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300073
[decide] 2026-12-05 16:26:06 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300073 frame=0/700 hist=0 policy=0.5s elapsed=5s
[decide] 2026-12-05 16:26:16 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300073 frame=32/700 hist=2 policy=0.6s elapsed=16s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3.log):
```

[pool] 2026-12-05 23:52:10 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3 GPU 5 
[pool] 2026-12-05 23:52:18 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4 (running, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4.log):
```
[decide] 2026-12-05 16:21:08 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=32/700 hist=2 policy=0.5s elapsed=17s
[decide] 2026-12-05 16:21:18 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=64/700 hist=3 policy=0.6s elapsed=27s
[decide] 2026-12-05 16:21:32 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=96/700 hist=3 policy=0.6s elapsed=42s
[decide] 2026-12-05 16:21:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=128/700 hist=3 policy=0.6s elapsed=61s
[decide] 2026-12-05 16:22:09 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=160/700 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-05 16:22:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=192/700 hist=3 policy=0.6s elapsed=88s
[decide] 2026-12-05 16:22:28 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=224/700 hist=3 policy=0.6s elapsed=98s
[decide] 2026-12-05 16:22:38 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=256/700 hist=3 policy=0.6s elapsed=108s
[decide] 2026-12-05 16:22:48 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=288/700 hist=3 policy=0.6s elapsed=118s
[decide] 2026-12-05 16:22:58 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=320/700 hist=3 policy=0.6s elapsed=127s
[decide] 2026-12-05 16:23:08 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=352/700 hist=3 policy=0.6s elapsed=137s
[decide] 2026-12-05 16:23:18 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 frame=384/700 hist=3 policy=0.6s elapsed=147s
[closed-loop] 2026-12-05 16:23:23 done  rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300054 success=True targets=391/700 reward=1.0 lift=0.12338888645172119  210s
[closed-loop] 2026-12-05 16:23:23 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300064
[decide] 2026-12-05 16:24:09 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=0/700 hist=0 policy=0.4s elapsed=5s
[decide] 2026-12-05 16:24:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=32/700 hist=2 policy=0.6s elapsed=15s
[decide] 2026-12-05 16:24:29 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=64/700 hist=3 policy=0.6s elapsed=25s
[decide] 2026-12-05 16:24:39 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=96/700 hist=3 policy=0.6s elapsed=35s
[decide] 2026-12-05 16:24:51 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=128/700 hist=3 policy=0.6s elapsed=48s
[decide] 2026-12-05 16:25:08 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=160/700 hist=3 policy=0.6s elapsed=64s
[decide] 2026-12-05 16:25:20 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=192/700 hist=3 policy=0.6s elapsed=76s
[decide] 2026-12-05 16:25:35 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=224/700 hist=3 policy=0.6s elapsed=92s
[decide] 2026-12-05 16:25:48 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=256/700 hist=3 policy=0.6s elapsed=104s
[decide] 2026-12-05 16:26:03 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=288/700 hist=3 policy=0.6s elapsed=120s
[decide] 2026-12-05 16:26:14 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300064 frame=320/700 hist=3 policy=0.6s elapsed=130s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4.log):
```

[pool] 2026-12-05 23:54:06 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4 GPU 2 
[pool] 2026-12-05 23:54:14 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5 (running, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5.log):
```
[fullft] text from the training cache (rearrange_blocks/episode_0000000, 50 episodes share it; fingerprint 73739a6aa417)
/restore-tmp/dense_joint_v1/data_path.py:16: UserWarning: The given NumPy array is not writable, and PyTorch does not support non-writable tensors. This means writing to this tensor will result in undefined behavior. You may want to copy the array to protect its data or make it writable before converting it to a tensor. This type of warning will be suppressed for the rest of this program. (Triggered internally at /opt/pytorch/pytorch/torch/csrc/utils/tensor_numpy.cpp:206.)
  return torch.stack([TF.resize(torch.from_numpy(np.ascontiguousarray(a)).permute(2,0,1).float()/255.,
[decide] 2026-12-05 16:22:16 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=0/700 hist=0 policy=0.7s elapsed=5s
[decide] 2026-12-05 16:22:26 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=32/700 hist=2 policy=0.6s elapsed=15s
[decide] 2026-12-05 16:22:36 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=64/700 hist=3 policy=0.5s elapsed=25s
[decide] 2026-12-05 16:22:45 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=96/700 hist=3 policy=0.5s elapsed=35s
[decide] 2026-12-05 16:22:55 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=128/700 hist=3 policy=0.5s elapsed=44s
[decide] 2026-12-05 16:23:05 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=160/700 hist=3 policy=0.5s elapsed=54s
[decide] 2026-12-05 16:23:14 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=192/700 hist=3 policy=0.5s elapsed=63s
[decide] 2026-12-05 16:23:24 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=224/700 hist=3 policy=0.6s elapsed=73s
[decide] 2026-12-05 16:23:36 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=256/700 hist=3 policy=0.5s elapsed=85s
[decide] 2026-12-05 16:23:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=288/700 hist=3 policy=0.5s elapsed=101s
[decide] 2026-12-05 16:24:01 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=320/700 hist=3 policy=0.5s elapsed=110s
[decide] 2026-12-05 16:24:11 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=352/700 hist=3 policy=0.5s elapsed=120s
[decide] 2026-12-05 16:24:20 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=384/700 hist=3 policy=0.6s elapsed=130s
[decide] 2026-12-05 16:24:30 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=416/700 hist=3 policy=0.6s elapsed=139s
[decide] 2026-12-05 16:24:40 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=448/700 hist=3 policy=0.6s elapsed=149s
[decide] 2026-12-05 16:24:52 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=480/700 hist=3 policy=0.6s elapsed=161s
[decide] 2026-12-05 16:25:07 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=512/700 hist=3 policy=0.6s elapsed=176s
[decide] 2026-12-05 16:25:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=544/700 hist=3 policy=0.5s elapsed=189s
[decide] 2026-12-05 16:25:35 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=576/700 hist=3 policy=0.5s elapsed=205s
[decide] 2026-12-05 16:25:48 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=608/700 hist=3 policy=0.6s elapsed=217s
[decide] 2026-12-05 16:26:03 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=640/700 hist=3 policy=0.6s elapsed=233s
[decide] 2026-12-05 16:26:13 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300005 frame=672/700 hist=3 policy=0.5s elapsed=242s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5.log):
```

[pool] 2026-12-06 00:19:53 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5 GPU 3 
[pool] 2026-12-06 00:20:03 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5.log
```

## A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6 (running, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6.log):
```
[closed-loop] 2026-12-05 16:21:19 start rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 target_limit=700 -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/rearr_pw_h100_wa22_avg10/on/rearrange_blocks/seed_4300006
[fullft] text from the training cache (rearrange_blocks/episode_0000000, 50 episodes share it; fingerprint 73739a6aa417)
/restore-tmp/dense_joint_v1/data_path.py:16: UserWarning: The given NumPy array is not writable, and PyTorch does not support non-writable tensors. This means writing to this tensor will result in undefined behavior. You may want to copy the array to protect its data or make it writable before converting it to a tensor. This type of warning will be suppressed for the rest of this program. (Triggered internally at /opt/pytorch/pytorch/torch/csrc/utils/tensor_numpy.cpp:206.)
  return torch.stack([TF.resize(torch.from_numpy(np.ascontiguousarray(a)).permute(2,0,1).float()/255.,
[decide] 2026-12-05 16:22:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=0/700 hist=0 policy=0.7s elapsed=5s
[decide] 2026-12-05 16:22:30 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=32/700 hist=2 policy=0.6s elapsed=16s
[decide] 2026-12-05 16:22:39 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=64/700 hist=3 policy=0.6s elapsed=26s
[decide] 2026-12-05 16:22:49 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=96/700 hist=3 policy=0.6s elapsed=36s
[decide] 2026-12-05 16:22:59 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=128/700 hist=3 policy=0.6s elapsed=45s
[decide] 2026-12-05 16:23:09 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=160/700 hist=3 policy=0.6s elapsed=56s
[decide] 2026-12-05 16:23:19 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=192/700 hist=3 policy=0.6s elapsed=65s
[decide] 2026-12-05 16:23:32 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=224/700 hist=3 policy=0.6s elapsed=78s
[decide] 2026-12-05 16:23:47 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=256/700 hist=3 policy=0.6s elapsed=93s
[decide] 2026-12-05 16:23:57 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=288/700 hist=3 policy=0.6s elapsed=103s
[decide] 2026-12-05 16:24:07 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=320/700 hist=3 policy=0.6s elapsed=113s
[decide] 2026-12-05 16:24:17 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=352/700 hist=3 policy=0.6s elapsed=123s
[decide] 2026-12-05 16:24:27 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=384/700 hist=3 policy=0.6s elapsed=134s
[decide] 2026-12-05 16:24:37 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=416/700 hist=3 policy=0.6s elapsed=143s
[decide] 2026-12-05 16:24:50 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=448/700 hist=3 policy=0.6s elapsed=156s
[decide] 2026-12-05 16:25:05 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=480/700 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-05 16:25:17 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=512/700 hist=3 policy=0.6s elapsed=183s
[decide] 2026-12-05 16:25:33 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=544/700 hist=3 policy=0.6s elapsed=199s
[decide] 2026-12-05 16:25:43 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=576/700 hist=3 policy=0.6s elapsed=209s
[decide] 2026-12-05 16:26:01 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=608/700 hist=3 policy=0.6s elapsed=227s
[decide] 2026-12-05 16:26:11 rearr_pw_h100_wa22_avg10/on rearrange_blocks seed=4300006 frame=640/700 hist=3 policy=0.6s elapsed=237s
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6.log):
```

[pool] 2026-12-06 00:19:53 exec A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6 GPU 7 
[pool] 2026-12-06 00:20:03 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6.log
```

## A40-fetch-joint4-e30 (done, attempt 1, GPU None)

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
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4-e30.log):
```
[fetch] 2026-12-04 17:46:13 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 17:51:13 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 17:56:14 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:01:14 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:06:15 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:11:15 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:16:16 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:21:16 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:26:17 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:31:17 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:36:18 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:41:18 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:46:19 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:51:19 waiting for exports/joint4_e30 on the relay
[fetch] 2026-12-04 18:56:20 waiting for exports/joint4_e30 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-04 19:01:20 fetching joint4_e30 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/joint4_e30/export_e30.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint4_e30/export_e30.pt (12042506949 bytes)
[relay] get hhyfred/memwam-fullft/exports/joint4_e30/export_e30.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint4_e30/export_e30.pt.sha256 (80 bytes)
export_e30.pt: OK
total 11760280
drwxr-xr-x   2 root root        4096 Dec  4 19:10 .
drwxr-xr-x 151 root root        4096 Dec  4 19:01 ..
-rw-r--r--   1 root root 12042506949 Dec  4 19:10 export_e30.pt
-rw-r--r--   1 root root          80 Dec  4 19:10 export_e30.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint4-e30.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-joint4-e30 GPU None 
[pool] 2026-12-03 08:56:44 A40-fetch-joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint4-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4-e30.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-joint4-e30.md
[queue5] 2026-12-05 03:10:19 A40-fetch-joint4-e30: PASS  rc=0
```

## A40-v23-joint4-e30-smoke (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-smoke.log):
```
rearr_pw_h100_wa19_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      391        -        -        -    0.6
rearr_pw_h100_wa19_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      382        -        -        -    0.6
rearr_pw_h100_wa20_avg10_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      387        -        -        -    0.6
rearr_pw_h100_wa20_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      388        -        -        -    0.5
rearr_pw_h100_wa21_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      386        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4_e10_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4_e20_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000

[summary] 11 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 08:01:21 A40-v23-joint4-e30-smoke: PASS  swap_T/on n=1  prog=0.00
```

## A40-v23-joint4-e30-swapT-s0 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s0.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1719 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 08:36:50 A40-v23-joint4-e30-swapT-s0: DONE  swap_T/on n=19  prog=0.00
```

## A40-v23-joint4-e30-swapT-s1 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s1.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1730 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 08:45:43 A40-v23-joint4-e30-swapT-s1: DONE  swap_T/on n=30  prog=0.00
```

## A40-v23-joint4-e30-swapT-s2 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s2.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1749 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:00:15 A40-v23-joint4-e30-swapT-s2: DONE  swap_T/on n=49  prog=0.00
```

## A40-v23-joint4-e30-swapT-s3 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s3.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1750 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:00:29 A40-v23-joint4-e30-swapT-s3: DONE  swap_T/on n=50  prog=0.00
```

## A40-v23-joint4-e30-swapT-s4 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s4.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1766 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:15:36 A40-v23-joint4-e30-swapT-s4: DONE  swap_T/on n=66  prog=0.00
```

## A40-v23-joint4-e30-swapT-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s5.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1770 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:19:06 A40-v23-joint4-e30-swapT-s5: DONE  swap_T/on n=70  prog=0.00
```

## A40-v23-joint4-e30-swapT-s6 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s6.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1789 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:34:47 A40-v23-joint4-e30-swapT-s6: DONE  swap_T/on n=89  prog=0.00
```

## A40-v23-joint4-e30-swapT-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s7.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1786 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:33:04 A40-v23-joint4-e30-swapT-s7: DONE  swap_T/on n=86  prog=0.00
```

## A40-v23-joint4-e30-swapT-s8 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s8.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1803 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:51:13 A40-v23-joint4-e30-swapT-s8: DONE  swap_T/on n=99  prog=0.00
```

## A40-v23-joint4-e30-swapT-s9 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swapT-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1805 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swapT-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-05 09:52:12 A40-v23-joint4-e30-swapT-s9: DONE  swap_T/on n=100  prog=0.00
```

## A40-v23-joint4-e30-rearr-s0 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s0.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1818 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:07:36 A40-v23-joint4-e30-rearr-s0: DONE  rearrange_blocks/on n=18  prog=0.00
```

## A40-v23-joint4-e30-rearr-s1 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s1.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1848 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:35:14 A40-v23-joint4-e30-rearr-s1: DONE  rearrange_blocks/on n=48  prog=0.00
```

## A40-v23-joint4-e30-rearr-s2 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s2.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1849 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:35:34 A40-v23-joint4-e30-rearr-s2: DONE  rearrange_blocks/on n=49  prog=0.00
```

## A40-v23-joint4-e30-rearr-s3 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s3.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1846 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:34:19 A40-v23-joint4-e30-rearr-s3: DONE  rearrange_blocks/on n=46  prog=0.00
```

## A40-v23-joint4-e30-rearr-s4 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s4.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1858 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:44:15 A40-v23-joint4-e30-rearr-s4: DONE  rearrange_blocks/on n=58  prog=0.00
```

## A40-v23-joint4-e30-rearr-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s5.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1880 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 10:59:40 A40-v23-joint4-e30-rearr-s5: DONE  rearrange_blocks/on n=79  prog=0.00
```

## A40-v23-joint4-e30-rearr-s6 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s6.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1898 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 11:11:07 A40-v23-joint4-e30-rearr-s6: DONE  rearrange_blocks/on n=92  prog=0.00
```

## A40-v23-joint4-e30-rearr-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s7.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1903 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 11:13:45 A40-v23-joint4-e30-rearr-s7: DONE  rearrange_blocks/on n=95  prog=0.00
```

## A40-v23-joint4-e30-rearr-s8 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s8.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1909 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 11:18:19 A40-v23-joint4-e30-rearr-s8: DONE  rearrange_blocks/on n=98  prog=0.00
```

## A40-v23-joint4-e30-rearr-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-rearr-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1916 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-rearr-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'rearrange_blocks'
[queue5] 2026-12-05 11:22:25 A40-v23-joint4-e30-rearr-s9: DONE  rearrange_blocks/on n=100  prog=0.00
```

## A40-v23-joint4-e30-put-s0 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s0.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1925 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s0.log):
```

[pool] 2026-12-05 10:54:19 exec A40-v23-joint4-e30-put-s0 GPU 5 
[pool] 2026-12-05 10:54:28 A40-v23-joint4-e30-put-s0: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s0.md
[queue5] 2026-12-05 11:27:42 A40-v23-joint4-e30-put-s0: DONE  put_back_block/on n=25 lifted=25 centre=25 pressed=25 stage1=25 regrasp=25 returned=25 success=25 prog=1.00
```

## A40-v23-joint4-e30-put-s1 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s1.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1938 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s1.log):
```

[pool] 2026-12-05 11:01:21 exec A40-v23-joint4-e30-put-s1 GPU 4 
[pool] 2026-12-05 11:01:31 A40-v23-joint4-e30-put-s1: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s1.md
[queue5] 2026-12-05 11:35:06 A40-v23-joint4-e30-put-s1: DONE  put_back_block/on n=38 lifted=38 centre=38 pressed=38 stage1=38 regrasp=38 returned=38 success=38 prog=1.00
```

## A40-v23-joint4-e30-put-s2 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s2.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1957 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s2.log):
```

[pool] 2026-12-05 11:12:54 exec A40-v23-joint4-e30-put-s2 GPU 3 
[pool] 2026-12-05 11:13:01 A40-v23-joint4-e30-put-s2: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s2.md
[queue5] 2026-12-05 11:46:02 A40-v23-joint4-e30-put-s2: DONE  put_back_block/on n=57 lifted=57 centre=57 pressed=57 stage1=57 regrasp=57 returned=57 success=57 prog=1.00
```

## A40-v23-joint4-e30-put-s3 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s3.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1963 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s3.log):
```

[pool] 2026-12-05 11:15:27 exec A40-v23-joint4-e30-put-s3 GPU 0 
[pool] 2026-12-05 11:15:34 A40-v23-joint4-e30-put-s3: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s3.md
[queue5] 2026-12-05 11:49:52 A40-v23-joint4-e30-put-s3: DONE  put_back_block/on n=63 lifted=63 centre=63 pressed=63 stage1=63 regrasp=63 returned=63 success=63 prog=1.00
```

## A40-v23-joint4-e30-put-s4 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s4.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1969 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s4.log):
```

[pool] 2026-12-05 11:19:57 exec A40-v23-joint4-e30-put-s4 GPU 2 
[pool] 2026-12-05 11:20:04 A40-v23-joint4-e30-put-s4: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s4.md
[queue5] 2026-12-05 11:53:05 A40-v23-joint4-e30-put-s4: DONE  put_back_block/on n=69 lifted=69 centre=69 pressed=69 stage1=69 regrasp=69 returned=69 success=69 prog=1.00
```

## A40-v23-joint4-e30-put-s5 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s5.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1976 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s5.log):
```

[pool] 2026-12-05 11:23:52 exec A40-v23-joint4-e30-put-s5 GPU 7 
[pool] 2026-12-05 11:23:59 A40-v23-joint4-e30-put-s5: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s5.md
[queue5] 2026-12-05 11:57:44 A40-v23-joint4-e30-put-s5: DONE  put_back_block/on n=76 lifted=76 centre=76 pressed=76 stage1=76 regrasp=76 returned=76 success=76 prog=1.00
```

## A40-v23-joint4-e30-put-s6 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s6.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1985 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s6.log):
```

[pool] 2026-12-05 11:28:58 exec A40-v23-joint4-e30-put-s6 GPU 5 
[pool] 2026-12-05 11:29:06 A40-v23-joint4-e30-put-s6: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s6.md
[queue5] 2026-12-05 12:02:58 A40-v23-joint4-e30-put-s6: DONE  put_back_block/on n=84 lifted=84 centre=84 pressed=84 stage1=84 regrasp=84 returned=84 success=84 prog=1.00
```

## A40-v23-joint4-e30-put-s7 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s7.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 1994 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s7.log):
```

[pool] 2026-12-05 11:36:41 exec A40-v23-joint4-e30-put-s7 GPU 4 
[pool] 2026-12-05 11:36:49 A40-v23-joint4-e30-put-s7: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s7.md
[queue5] 2026-12-05 12:09:58 A40-v23-joint4-e30-put-s7: DONE  put_back_block/on n=91 lifted=91 centre=91 pressed=91 stage1=91 regrasp=91 returned=91 success=91 prog=1.00
```

## A40-v23-joint4-e30-put-s8 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s8.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2008 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s8.log):
```

[pool] 2026-12-05 11:47:32 exec A40-v23-joint4-e30-put-s8 GPU 3 
[pool] 2026-12-05 11:47:39 A40-v23-joint4-e30-put-s8: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s8.md
[queue5] 2026-12-05 12:19:50 A40-v23-joint4-e30-put-s8: DONE  put_back_block/on n=98 lifted=98 centre=98 pressed=98 stage1=98 regrasp=98 returned=98 success=98 prog=1.00
```

## A40-v23-joint4-e30-put-s9 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2014 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-put-s9.log):
```

[pool] 2026-12-05 11:51:22 exec A40-v23-joint4-e30-put-s9 GPU 0 
[pool] 2026-12-05 11:51:30 A40-v23-joint4-e30-put-s9: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-put-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s9.md
[queue5] 2026-12-05 12:23:46 A40-v23-joint4-e30-put-s9: DONE  put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
```

## A40-v23-joint4-e30-swap-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s0.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2040 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s0.log):
```

[pool] 2026-12-05 11:54:34 exec A40-v23-joint4-e30-swap-s0 GPU 2 
[pool] 2026-12-05 11:54:41 A40-v23-joint4-e30-swap-s0: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s0.md
[queue5] 2026-12-05 12:43:29 A40-v23-joint4-e30-swap-s0: DONE  swap_blocks/on n=40 lifted=40 s1=40 s2=40 s3=40 pressed=40 success=40 prog=1.00
```

## A40-v23-joint4-e30-swap-s1 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s1.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2045 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s1.log):
```

[pool] 2026-12-05 11:59:03 exec A40-v23-joint4-e30-swap-s1 GPU 7 
[pool] 2026-12-05 11:59:13 A40-v23-joint4-e30-swap-s1: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s1.md
[queue5] 2026-12-05 12:47:45 A40-v23-joint4-e30-swap-s1: DONE  swap_blocks/on n=45 lifted=45 s1=45 s2=45 s3=45 pressed=45 success=45 prog=1.00
```

## A40-v23-joint4-e30-swap-s2 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s2.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2049 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s2.log):
```

[pool] 2026-12-05 12:04:15 exec A40-v23-joint4-e30-swap-s2 GPU 5 
[pool] 2026-12-05 12:04:23 A40-v23-joint4-e30-swap-s2: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s2.md
[queue5] 2026-12-05 12:52:28 A40-v23-joint4-e30-swap-s2: DONE  swap_blocks/on n=49 lifted=49 s1=49 s2=49 s3=49 pressed=49 success=49 prog=1.00
```

## A40-v23-joint4-e30-swap-s3 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s3.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2057 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s3.log):
```

[pool] 2026-12-05 12:11:19 exec A40-v23-joint4-e30-swap-s3 GPU 4 
[pool] 2026-12-05 12:11:27 A40-v23-joint4-e30-swap-s3: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s3.md
[queue5] 2026-12-05 12:59:21 A40-v23-joint4-e30-swap-s3: DONE  swap_blocks/on n=57 lifted=57 s1=57 s2=57 s3=57 pressed=57 success=57 prog=1.00
```

## A40-v23-joint4-e30-swap-s4 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s4.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2070 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s4.log):
```

[pool] 2026-12-05 12:21:00 exec A40-v23-joint4-e30-swap-s4 GPU 3 
[pool] 2026-12-05 12:21:08 A40-v23-joint4-e30-swap-s4: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s4.md
[queue5] 2026-12-05 13:10:13 A40-v23-joint4-e30-swap-s4: DONE  swap_blocks/on n=70 lifted=70 s1=70 s2=70 s3=69 pressed=70 success=69 prog=0.99
```

## A40-v23-joint4-e30-swap-s5 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s5.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2073 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s5.log):
```

[pool] 2026-12-05 12:24:49 exec A40-v23-joint4-e30-swap-s5 GPU 0 
[pool] 2026-12-05 12:24:58 A40-v23-joint4-e30-swap-s5: start (attempt 1/3) on GPU 0; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s5.md
[queue5] 2026-12-05 13:13:02 A40-v23-joint4-e30-swap-s5: DONE  swap_blocks/on n=73 lifted=73 s1=73 s2=73 s3=72 pressed=73 success=72 prog=0.99
```

## A40-v23-joint4-e30-swap-s6 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s6.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2093 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s6.log):
```

[pool] 2026-12-05 12:46:09 exec A40-v23-joint4-e30-swap-s6 GPU 6 
[pool] 2026-12-05 12:46:17 A40-v23-joint4-e30-swap-s6: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s6.md
[queue5] 2026-12-05 13:34:00 A40-v23-joint4-e30-swap-s6: DONE  swap_blocks/on n=93 lifted=93 s1=93 s2=93 s3=92 pressed=93 success=92 prog=0.99
```

## A40-v23-joint4-e30-swap-s7 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s7.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2094 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s7.log):
```

[pool] 2026-12-05 12:48:41 exec A40-v23-joint4-e30-swap-s7 GPU 7 
[pool] 2026-12-05 12:48:48 A40-v23-joint4-e30-swap-s7: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s7.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s7.md
[queue5] 2026-12-05 13:36:17 A40-v23-joint4-e30-swap-s7: DONE  swap_blocks/on n=94 lifted=94 s1=94 s2=94 s3=93 pressed=94 success=93 prog=0.99
```

## A40-v23-joint4-e30-swap-s8 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s8.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2098 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s8.log):
```

[pool] 2026-12-05 12:53:47 exec A40-v23-joint4-e30-swap-s8 GPU 5 
[pool] 2026-12-05 12:53:55 A40-v23-joint4-e30-swap-s8: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s8.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s8.md
[queue5] 2026-12-05 13:42:41 A40-v23-joint4-e30-swap-s8: DONE  swap_blocks/on n=98 lifted=98 s1=98 s2=98 s3=97 pressed=98 success=97 prog=0.99
```

## A40-v23-joint4-e30-swap-s9 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s9.log):
```
  joint4p_e10/on           vs rearr_pw_h100_wa20_e30/on 100    58      17      20        5  0.743
  joint4p_e10/on           vs rearr_pw_h100_wa21_e30/on 100    72       3      23        2  0.000
  joint4p_e20/on           vs joint4p_e30/on           200    94      21      12       73  0.163
  joint4p_e20/on           vs rearr_pw_h100_wa19_avg10/on 100    82      11       5        2  0.210
  joint4p_e20/on           vs rearr_pw_h100_wa19_e30/on 100    77      16       6        1  0.052
  joint4p_e20/on           vs rearr_pw_h100_wa20_avg10/on 100    84       9       7        0  0.804
  joint4p_e20/on           vs rearr_pw_h100_wa20_e30/on 100    71      22       7        0  0.008
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001

[summary] 2100 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-joint4-e30-swap-s9.log):
```

[pool] 2026-12-05 13:00:11 exec A40-v23-joint4-e30-swap-s9 GPU 4 
[pool] 2026-12-05 13:00:22 A40-v23-joint4-e30-swap-s9: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-joint4-e30-swap-s9.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s9.md
[queue5] 2026-12-05 13:49:55 A40-v23-joint4-e30-swap-s9: DONE  swap_blocks/on n=100 lifted=100 s1=100 s2=100 s3=99 pressed=100 success=99 prog=0.99
```

## A40-V23-C41-verdict (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-verdict.log):
```

[queue5] 2026-12-05 13:49:53 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c41
{"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models", "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 89, "ref": 85, "D": 0.04, "ci95": [-0.02, 0.11], "only_new": 8, "only_ref": 4}, "verdict": "HOLDS"}, "rearrange": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 96, "D": 0.04, "ci95": [0.01, 0.08], "only_new": 4, "only_ref": 0}, "verdict": "HOLDS"}, "put_back": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "NO HARM"}, "swap": {"margin": -0.05, "main": {"scenes": 100, "new": 99, "ref": 99, "D": 0.0, "ci95": [-0.03, 0.03], "only_new": 1, "only_ref": 1}, "verdict": "NO HARM"}, "card_verdict": "ONE MODEL HOLDS BOTH", "verdict": "ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)", "back_to_fable_condition_1": false, "notify_user": false, "fablequeue_swap_T_loses": false, "described": {"rearrange_classes": {"success": 100}, "swap_T_by_number_of_cotrained_tasks": {"1": "39-49", "3": 85, "4": 89}, "e10_swap_T": {"success": 53, "finished": 100}, "e10_rearrange_blocks": {"success": 17, "finished": 100}, "e20_swap_T": {"success": 82, "finished": 100}, "e20_rearrange_blocks": {"success": 59, "finished": 100}}, "expectation_written_before": {"swap_T >= 80 and rearrange >= 90": true}, "seed_extension": {"swap_T": "DUE (both arms seed 18; pooled interval when they exist)", "rearrange": "DUE (both arms seed 18; pooled interval when they exist)"}}
V23 C41: ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-verdict.log):
```

[pool] 2026-12-05 13:49:43 exec A40-V23-C41-verdict GPU None 
[pool] 2026-12-05 13:49:53 A40-V23-C41-verdict: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-verdict.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-verdict.md
[queue5] 2026-12-05 13:50:41 A40-V23-C41-verdict: PASS  rc=0
```

## A40-V23-C41-gate-r2-swapT (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-05 13:51:07",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-05 14:01:19",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-05 14:11:31",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swapT.log):
```

[queue5] 2026-12-05 13:51:07 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap_T UNCERTAIN
V23 GATE c41 swap_T UNCERTAIN: verdict 'HOLDS' -> hold

[queue5] 2026-12-05 14:01:19 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap_T UNCERTAIN
V23 GATE c41 swap_T UNCERTAIN: verdict 'HOLDS' -> hold

[queue5] 2026-12-05 14:11:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap_T UNCERTAIN
V23 GATE c41 swap_T UNCERTAIN: verdict 'HOLDS' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-gate-r2-swapT.log):
```
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-swapT: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swapT.log
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-swapT: attempt 2 failed (rc=3: non-zero exit); retry after 14:11 on any empty GPU

[pool] 2026-12-05 14:11:22 exec A40-V23-C41-gate-r2-swapT GPU None 
[pool] 2026-12-05 14:11:30 A40-V23-C41-gate-r2-swapT: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swapT.log
[pool] 2026-12-05 14:11:31 A40-V23-C41-gate-r2-swapT: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-swapT.md
[queue5] 2026-12-05 14:11:38 A40-V23-C41-gate-r2-swapT: ERROR  rc=3
```

## A40-V23-C41-ext-verdict-swapT (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-swapT.log):
```

[queue5] 2026-12-05 14:12:10 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c41
{"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models", "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 89, "ref": 85, "D": 0.04, "ci95": [-0.02, 0.11], "only_new": 8, "only_ref": 4}, "verdict": "HOLDS"}, "rearrange": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 96, "D": 0.04, "ci95": [0.01, 0.08], "only_new": 4, "only_ref": 0}, "verdict": "HOLDS"}, "put_back": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "NO HARM"}, "swap": {"margin": -0.05, "main": {"scenes": 100, "new": 99, "ref": 99, "D": 0.0, "ci95": [-0.03, 0.03], "only_new": 1, "only_ref": 1}, "verdict": "NO HARM"}, "card_verdict": "ONE MODEL HOLDS BOTH", "verdict": "ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)", "back_to_fable_condition_1": false, "notify_user": false, "fablequeue_swap_T_loses": false, "described": {"rearrange_classes": {"success": 100}, "swap_T_by_number_of_cotrained_tasks": {"1": "39-49", "3": 85, "4": 89}, "e10_swap_T": {"success": 53, "finished": 100}, "e10_rearrange_blocks": {"success": 17, "finished": 100}, "e20_swap_T": {"success": 82, "finished": 100}, "e20_rearrange_blocks": {"success": 59, "finished": 100}}, "expectation_written_before": {"swap_T >= 80 and rearrange >= 90": true}, "seed_extension": {"swap_T": "DUE (both arms seed 18; pooled interval when they exist)", "rearrange": "DUE (both arms seed 18; pooled interval when they exist)"}}
V23 C41: ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-ext-verdict-swapT.log):
```

[pool] 2026-12-05 14:12:02 exec A40-V23-C41-ext-verdict-swapT GPU None 
[pool] 2026-12-05 14:12:10 A40-V23-C41-ext-verdict-swapT: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-swapT.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-swapT.md
[queue5] 2026-12-05 14:12:54 A40-V23-C41-ext-verdict-swapT: PASS  rc=0
```

## A40-V23-C41-gate-r2-rearr (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-05 13:51:07",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-05 14:01:19",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-05 14:11:31",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-rearr.log):
```

[queue5] 2026-12-05 13:51:07 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 rearrange UNCERTAIN
V23 GATE c41 rearrange UNCERTAIN: verdict 'HOLDS' -> hold

[queue5] 2026-12-05 14:01:18 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 rearrange UNCERTAIN
V23 GATE c41 rearrange UNCERTAIN: verdict 'HOLDS' -> hold

[queue5] 2026-12-05 14:11:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 rearrange UNCERTAIN
V23 GATE c41 rearrange UNCERTAIN: verdict 'HOLDS' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-gate-r2-rearr.log):
```
[pool] 2026-12-05 14:01:18 A40-V23-C41-gate-r2-rearr: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-rearr.log
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-rearr: attempt 2 failed (rc=3: non-zero exit); retry after 14:11 on any empty GPU

[pool] 2026-12-05 14:11:22 exec A40-V23-C41-gate-r2-rearr GPU None 
[pool] 2026-12-05 14:11:30 A40-V23-C41-gate-r2-rearr: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-rearr.log
[pool] 2026-12-05 14:11:31 A40-V23-C41-gate-r2-rearr: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-rearr.md
[queue5] 2026-12-05 14:11:39 A40-V23-C41-gate-r2-rearr: ERROR  rc=3
```

## A40-V23-C41-ext-verdict-rearr (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-rearr.log):
```

[queue5] 2026-12-05 14:12:12 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c41
{"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models", "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 89, "ref": 85, "D": 0.04, "ci95": [-0.02, 0.11], "only_new": 8, "only_ref": 4}, "verdict": "HOLDS"}, "rearrange": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 96, "D": 0.04, "ci95": [0.01, 0.08], "only_new": 4, "only_ref": 0}, "verdict": "HOLDS"}, "put_back": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "NO HARM"}, "swap": {"margin": -0.05, "main": {"scenes": 100, "new": 99, "ref": 99, "D": 0.0, "ci95": [-0.03, 0.03], "only_new": 1, "only_ref": 1}, "verdict": "NO HARM"}, "card_verdict": "ONE MODEL HOLDS BOTH", "verdict": "ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)", "back_to_fable_condition_1": false, "notify_user": false, "fablequeue_swap_T_loses": false, "described": {"rearrange_classes": {"success": 100}, "swap_T_by_number_of_cotrained_tasks": {"1": "39-49", "3": 85, "4": 89}, "e10_swap_T": {"success": 53, "finished": 100}, "e10_rearrange_blocks": {"success": 17, "finished": 100}, "e20_swap_T": {"success": 82, "finished": 100}, "e20_rearrange_blocks": {"success": 59, "finished": 100}}, "expectation_written_before": {"swap_T >= 80 and rearrange >= 90": true}, "seed_extension": {"swap_T": "DUE (both arms seed 18; pooled interval when they exist)", "rearrange": "DUE (both arms seed 18; pooled interval when they exist)"}}
V23 C41: ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-ext-verdict-rearr.log):
```

[pool] 2026-12-05 14:12:04 exec A40-V23-C41-ext-verdict-rearr GPU None 
[pool] 2026-12-05 14:12:12 A40-V23-C41-ext-verdict-rearr: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-rearr.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-rearr.md
[queue5] 2026-12-05 14:12:57 A40-V23-C41-ext-verdict-rearr: PASS  rc=0
```

## A40-V23-C41-gate-r2-put (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-05 13:51:07",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-05 14:01:19",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-05 14:11:31",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-put.log):
```

[queue5] 2026-12-05 13:51:07 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 put_back UNCERTAIN
V23 GATE c41 put_back UNCERTAIN: verdict 'NO HARM' -> hold

[queue5] 2026-12-05 14:01:19 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 put_back UNCERTAIN
V23 GATE c41 put_back UNCERTAIN: verdict 'NO HARM' -> hold

[queue5] 2026-12-05 14:11:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 put_back UNCERTAIN
V23 GATE c41 put_back UNCERTAIN: verdict 'NO HARM' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-gate-r2-put.log):
```
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-put: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-put.log
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-put: attempt 2 failed (rc=3: non-zero exit); retry after 14:11 on any empty GPU

[pool] 2026-12-05 14:11:22 exec A40-V23-C41-gate-r2-put GPU None 
[pool] 2026-12-05 14:11:30 A40-V23-C41-gate-r2-put: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-put.log
[pool] 2026-12-05 14:11:31 A40-V23-C41-gate-r2-put: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-put.md
[queue5] 2026-12-05 14:11:38 A40-V23-C41-gate-r2-put: ERROR  rc=3
```

## A40-V23-C41-ext-verdict-put (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-put.log):
```

[queue5] 2026-12-05 14:12:14 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c41
{"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models", "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 89, "ref": 85, "D": 0.04, "ci95": [-0.02, 0.11], "only_new": 8, "only_ref": 4}, "verdict": "HOLDS"}, "rearrange": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 96, "D": 0.04, "ci95": [0.01, 0.08], "only_new": 4, "only_ref": 0}, "verdict": "HOLDS"}, "put_back": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "NO HARM"}, "swap": {"margin": -0.05, "main": {"scenes": 100, "new": 99, "ref": 99, "D": 0.0, "ci95": [-0.03, 0.03], "only_new": 1, "only_ref": 1}, "verdict": "NO HARM"}, "card_verdict": "ONE MODEL HOLDS BOTH", "verdict": "ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)", "back_to_fable_condition_1": false, "notify_user": false, "fablequeue_swap_T_loses": false, "described": {"rearrange_classes": {"success": 100}, "swap_T_by_number_of_cotrained_tasks": {"1": "39-49", "3": 85, "4": 89}, "e10_swap_T": {"success": 53, "finished": 100}, "e10_rearrange_blocks": {"success": 17, "finished": 100}, "e20_swap_T": {"success": 82, "finished": 100}, "e20_rearrange_blocks": {"success": 59, "finished": 100}}, "expectation_written_before": {"swap_T >= 80 and rearrange >= 90": true}, "seed_extension": {"swap_T": "DUE (both arms seed 18; pooled interval when they exist)", "rearrange": "DUE (both arms seed 18; pooled interval when they exist)"}}
V23 C41: ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-ext-verdict-put.log):
```

[pool] 2026-12-05 14:12:06 exec A40-V23-C41-ext-verdict-put GPU None 
[pool] 2026-12-05 14:12:14 A40-V23-C41-ext-verdict-put: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-put.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-put.md
[queue5] 2026-12-05 14:12:58 A40-V23-C41-ext-verdict-put: PASS  rc=0
```

## A40-V23-C41-gate-r2-swap (done, attempt 3, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-05 13:51:07",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 2,
  "gpu": null,
  "time": "2026-12-05 14:01:19",
  "why": "rc=3: non-zero exit"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-05 14:11:31",
  "why": "rc=3: non-zero exit"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swap.log):
```

[queue5] 2026-12-05 13:51:07 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap UNCERTAIN
V23 GATE c41 swap UNCERTAIN: verdict 'NO HARM' -> hold

[queue5] 2026-12-05 14:01:19 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap UNCERTAIN
V23 GATE c41 swap UNCERTAIN: verdict 'NO HARM' -> hold

[queue5] 2026-12-05 14:11:30 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py gate c41 swap UNCERTAIN
V23 GATE c41 swap UNCERTAIN: verdict 'NO HARM' -> hold
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-gate-r2-swap.log):
```
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-swap: start (attempt 2/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swap.log
[pool] 2026-12-05 14:01:19 A40-V23-C41-gate-r2-swap: attempt 2 failed (rc=3: non-zero exit); retry after 14:11 on any empty GPU

[pool] 2026-12-05 14:11:22 exec A40-V23-C41-gate-r2-swap GPU None 
[pool] 2026-12-05 14:11:30 A40-V23-C41-gate-r2-swap: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-gate-r2-swap.log
[pool] 2026-12-05 14:11:31 A40-V23-C41-gate-r2-swap: attempt 3 failed (rc=3: non-zero exit); attempts used up: judging what exists
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-swap.md
[queue5] 2026-12-05 14:11:38 A40-V23-C41-gate-r2-swap: ERROR  rc=3
```

## A40-V23-C41-ext-verdict-swap (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-swap.log):
```

[queue5] 2026-12-05 14:12:16 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v23_verdict.py c41
{"run": "card 41 joint4 (put_back + swap + rearrange + swap_T, one model) against the three-task models", "swap_T": {"margin": -0.1, "main": {"scenes": 100, "new": 89, "ref": 85, "D": 0.04, "ci95": [-0.02, 0.11], "only_new": 8, "only_ref": 4}, "verdict": "HOLDS"}, "rearrange": {"margin": -0.1, "main": {"scenes": 100, "new": 100, "ref": 96, "D": 0.04, "ci95": [0.01, 0.08], "only_new": 4, "only_ref": 0}, "verdict": "HOLDS"}, "put_back": {"margin": -0.05, "main": {"scenes": 100, "new": 100, "ref": 100, "D": 0.0, "ci95": [0.0, 0.0], "only_new": 0, "only_ref": 0}, "verdict": "NO HARM"}, "swap": {"margin": -0.05, "main": {"scenes": 100, "new": 99, "ref": 99, "D": 0.0, "ci95": [-0.03, 0.03], "only_new": 1, "only_ref": 1}, "verdict": "NO HARM"}, "card_verdict": "ONE MODEL HOLDS BOTH", "verdict": "ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)", "back_to_fable_condition_1": false, "notify_user": false, "fablequeue_swap_T_loses": false, "described": {"rearrange_classes": {"success": 100}, "swap_T_by_number_of_cotrained_tasks": {"1": "39-49", "3": 85, "4": 89}, "e10_swap_T": {"success": 53, "finished": 100}, "e10_rearrange_blocks": {"success": 17, "finished": 100}, "e20_swap_T": {"success": 82, "finished": 100}, "e20_rearrange_blocks": {"success": 59, "finished": 100}}, "expectation_written_before": {"swap_T >= 80 and rearrange >= 90": true}, "seed_extension": {"swap_T": "DUE (both arms seed 18; pooled interval when they exist)", "rearrange": "DUE (both arms seed 18; pooled interval when they exist)"}}
V23 C41: ONE MODEL HOLDS BOTH (swap_T: HOLDS; rearrange: HOLDS; put_back: NO HARM; swap: NO HARM)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V23-C41-ext-verdict-swap.log):
```

[pool] 2026-12-05 14:12:08 exec A40-V23-C41-ext-verdict-swap GPU None 
[pool] 2026-12-05 14:12:16 A40-V23-C41-ext-verdict-swap: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V23-C41-ext-verdict-swap.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-swap.md
[queue5] 2026-12-05 14:13:01 A40-V23-C41-ext-verdict-swap: PASS  rc=0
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/joint9_e30 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/joint9_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9-e30.log):
```
[pool] 2026-12-01 17:01:46 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-01 17:01:53 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint9-e30 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-joint9-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:53:24 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/joint9_e20 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/joint9_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9-e20.log):
```
[pool] 2026-12-01 17:01:46 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-01 17:01:53 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint9-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-joint9-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e20.log
```

## A40-fetch-joint9-e10 (done, attempt 1, GPU None)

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
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e10.log):
```
[fetch] 2026-12-05 10:37:56 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:42:56 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:47:57 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:52:57 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 10:57:58 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:02:58 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:07:59 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:12:59 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:18:00 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:23:01 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:28:01 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:33:02 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:38:02 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:43:03 waiting for exports/joint9_e10 on the relay
[fetch] 2026-12-05 11:48:03 waiting for exports/joint9_e10 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-05 11:53:04 fetching joint9_e10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/joint9_e10/export_e10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt (12042811141 bytes)
[relay] get hhyfred/memwam-fullft/exports/joint9_e10/export_e10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/joint9_e10/export_e10.pt.sha256 (80 bytes)
export_e10.pt: OK
total 11760576
drwxr-xr-x   2 root root        4096 Dec  5 12:01 .
drwxr-xr-x 154 root root        4096 Dec  5 11:53 ..
-rw-r--r--   1 root root 12042811141 Dec  5 12:01 export_e10.pt
-rw-r--r--   1 root root          80 Dec  5 12:01 export_e10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9-e10.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-joint9-e10 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-joint9-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-joint9-e10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-joint9-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-joint9-e10.md
[queue5] 2026-12-05 20:02:07 A40-fetch-joint9-e10: PASS  rc=0
```

## A40-fetch-press_g400-e10 (running, attempt 1, GPU None)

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
[fetch] 2026-12-05 14:23:21 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:48:30 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/press_g400_e10 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/press_g400_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_g400-e10.log):
```
[pool] 2026-12-01 17:11:48 exec A40-fetch-press_g400-e10 GPU None 
[pool] 2026-12-01 17:11:55 A40-fetch-press_g400-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-press_g400-e10 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-press_g400-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-press_g400-e10 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-press_g400-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e10.log
```

## A40-fetch-press_g400-e5 (done, attempt 1, GPU None)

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
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e5.log):
```
[fetch] 2026-12-04 15:55:53 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:00:54 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:05:54 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:10:55 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:15:55 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:20:56 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:25:56 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:30:57 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:35:57 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:40:58 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:45:59 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:50:59 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 16:56:00 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 17:01:00 waiting for exports/press_g400_e5 on the relay
[fetch] 2026-12-04 17:06:01 waiting for exports/press_g400_e5 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-04 17:11:01 fetching press_g400_e5 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/press_g400_e5/export_e5.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt (12042504969 bytes)
[relay] get hhyfred/memwam-fullft/exports/press_g400_e5/export_e5.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/press_g400_e5/export_e5.pt.sha256 (79 bytes)
export_e5.pt: OK
total 11760276
drwxr-xr-x   2 root root        4096 Dec  4 17:19 .
drwxr-xr-x 150 root root        4096 Dec  4 17:11 ..
-rw-r--r--   1 root root 12042504969 Dec  4 17:19 export_e5.pt
-rw-r--r--   1 root root          79 Dec  4 17:19 export_e5.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-press_g400-e5.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-press_g400-e5 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-press_g400-e5: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e5.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-press_g400-e5 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-press_g400-e5: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-press_g400-e5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-press_g400-e5.md
[queue5] 2026-12-05 01:20:01 A40-fetch-press_g400-e5: PASS  rc=0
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log):
```
[fetch] 2026-12-05 14:23:23 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:28:23 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:33:24 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:38:25 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:43:25 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:48:26 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:53:26 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 14:58:27 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:03:27 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:08:28 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:13:28 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:18:29 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:23:29 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:28:30 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:33:30 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:38:31 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:43:32 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:48:32 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:53:33 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 15:58:33 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 16:03:34 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 16:08:34 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 16:13:35 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 16:18:35 waiting for exports/rank_joint4_e30 on the relay
[fetch] 2026-12-05 16:23:36 waiting for exports/rank_joint4_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rank_joint4-e30.log):
```

[pool] 2026-12-03 09:25:35 exec A40-fetch-rank_joint4-e30 GPU None 
[pool] 2026-12-03 09:25:45 A40-fetch-rank_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rank_joint4-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rank_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e30.log
```

## A40-fetch-rank_joint4-e10 (done, attempt 1, GPU None)

failures:
```
[
 {
  "attempt": 1,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e10.log):
```
[fetch] 2026-12-05 09:32:48 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 09:37:49 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 09:42:49 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 09:47:50 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 09:52:50 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 09:57:51 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:02:52 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:07:52 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:12:53 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:17:53 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:22:54 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:27:54 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:32:55 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:37:55 waiting for exports/rank_joint4_e10 on the relay
[fetch] 2026-12-05 10:42:56 waiting for exports/rank_joint4_e10 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-05 10:47:56 fetching rank_joint4_e10 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/rank_joint4_e10/export_e10.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/rank_joint4_e10/export_e10.pt (12042810117 bytes)
[relay] get hhyfred/memwam-fullft/exports/rank_joint4_e10/export_e10.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/rank_joint4_e10/export_e10.pt.sha256 (80 bytes)
export_e10.pt: OK
total 11760576
drwxr-xr-x   2 root root        4096 Dec  5 10:56 .
drwxr-xr-x 153 root root        4096 Dec  5 10:47 ..
-rw-r--r--   1 root root 12042810117 Dec  5 10:56 export_e10.pt
-rw-r--r--   1 root root          80 Dec  5 10:56 export_e10.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rank_joint4-e10.log):
```

[pool] 2026-12-03 09:25:35 exec A40-fetch-rank_joint4-e10 GPU None 
[pool] 2026-12-03 09:25:45 A40-fetch-rank_joint4-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rank_joint4-e10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rank_joint4-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e10.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rank_joint4-e10.md
[queue5] 2026-12-05 18:57:01 A40-fetch-rank_joint4-e10: PASS  rc=0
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log):
```
[fetch] 2026-12-05 14:23:24 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:28:24 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:33:25 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:38:26 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:43:26 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:48:27 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:53:27 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 14:58:28 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:03:28 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:08:29 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:13:29 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:18:30 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:23:30 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:28:31 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:33:31 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:38:32 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:43:32 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:48:33 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:53:33 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 15:58:34 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 16:03:35 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 16:08:35 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 16:13:36 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 16:18:36 waiting for exports/rank_joint4_e20 on the relay
[fetch] 2026-12-05 16:23:37 waiting for exports/rank_joint4_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rank_joint4-e20.log):
```

[pool] 2026-12-03 09:25:35 exec A40-fetch-rank_joint4-e20 GPU None 
[pool] 2026-12-03 09:25:45 A40-fetch-rank_joint4-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rank_joint4-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-rank_joint4-e20: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rank_joint4-e20.log
```

## A40-fetch-ar_joint4-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4-e30.log):
```
[fetch] 2026-12-05 14:21:12 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:26:13 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:31:13 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:36:14 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:41:14 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:46:15 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:51:15 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 14:56:16 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:01:16 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:06:17 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:11:17 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:16:18 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:21:18 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:26:19 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:31:20 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:36:20 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:41:21 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:46:21 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:51:22 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 15:56:22 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 16:01:23 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 16:06:23 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 16:11:24 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 16:16:24 waiting for exports/ar_joint4_e30 on the relay
[fetch] 2026-12-05 16:21:25 waiting for exports/ar_joint4_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-ar_joint4-e30.log):
```

[pool] 2026-12-05 14:40:11 exec A40-fetch-ar_joint4-e30 GPU None 
[pool] 2026-12-05 14:40:19 A40-fetch-ar_joint4-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ar_joint4-e30.log
```

## A40-fetch-joint4_s18-e30 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s18-e30.log):
```
[fetch] 2026-12-05 14:21:11 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:26:12 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:31:12 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:36:13 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:41:13 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:46:14 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:51:14 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 14:56:15 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:01:15 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:06:16 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:11:16 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:16:17 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:21:17 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:26:18 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:31:19 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:36:19 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:41:20 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:46:20 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:51:21 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 15:56:22 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 16:01:22 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 16:06:23 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 16:11:23 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 16:16:24 waiting for exports/joint4_s18_e30 on the relay
[fetch] 2026-12-05 16:21:24 waiting for exports/joint4_s18_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint4_s18-e30.log):
```

[pool] 2026-12-05 14:40:11 exec A40-fetch-joint4_s18-e30 GPU None 
[pool] 2026-12-05 14:40:19 A40-fetch-joint4_s18-e30: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint4_s18-e30.log
```

## A40-c41desc-joint4-swapT-s0 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c41desc-joint4-swapT-s0.log):
```
[decide] 2026-12-05 16:14:27 joint4_e30/on swap_T seed=4300049 frame=0/600 hist=0 policy=0.5s elapsed=6s
[decide] 2026-12-05 16:14:38 joint4_e30/on swap_T seed=4300049 frame=32/600 hist=2 policy=0.6s elapsed=17s
[decide] 2026-12-05 16:14:49 joint4_e30/on swap_T seed=4300049 frame=64/600 hist=3 policy=0.6s elapsed=28s
[decide] 2026-12-05 16:15:08 joint4_e30/on swap_T seed=4300049 frame=96/600 hist=3 policy=0.5s elapsed=47s
[decide] 2026-12-05 16:15:18 joint4_e30/on swap_T seed=4300049 frame=128/600 hist=3 policy=0.5s elapsed=57s
[decide] 2026-12-05 16:15:29 joint4_e30/on swap_T seed=4300049 frame=160/600 hist=3 policy=0.6s elapsed=68s
[decide] 2026-12-05 16:15:45 joint4_e30/on swap_T seed=4300049 frame=192/600 hist=3 policy=0.6s elapsed=84s
[decide] 2026-12-05 16:16:05 joint4_e30/on swap_T seed=4300049 frame=224/600 hist=3 policy=0.5s elapsed=104s
[decide] 2026-12-05 16:16:15 joint4_e30/on swap_T seed=4300049 frame=256/600 hist=3 policy=0.5s elapsed=114s
[decide] 2026-12-05 16:16:26 joint4_e30/on swap_T seed=4300049 frame=288/600 hist=3 policy=0.5s elapsed=125s
[decide] 2026-12-05 16:16:36 joint4_e30/on swap_T seed=4300049 frame=320/600 hist=3 policy=0.6s elapsed=135s
[decide] 2026-12-05 16:16:46 joint4_e30/on swap_T seed=4300049 frame=352/600 hist=3 policy=0.5s elapsed=145s
[decide] 2026-12-05 16:16:56 joint4_e30/on swap_T seed=4300049 frame=384/600 hist=3 policy=0.6s elapsed=155s
[decide] 2026-12-05 16:17:13 joint4_e30/on swap_T seed=4300049 frame=416/600 hist=3 policy=0.6s elapsed=172s
[decide] 2026-12-05 16:17:23 joint4_e30/on swap_T seed=4300049 frame=448/600 hist=3 policy=0.6s elapsed=182s
[decide] 2026-12-05 16:17:33 joint4_e30/on swap_T seed=4300049 frame=480/600 hist=3 policy=0.6s elapsed=192s
[decide] 2026-12-05 16:17:43 joint4_e30/on swap_T seed=4300049 frame=512/600 hist=3 policy=0.5s elapsed=202s
[decide] 2026-12-05 16:17:53 joint4_e30/on swap_T seed=4300049 frame=544/600 hist=3 policy=0.6s elapsed=212s
[decide] 2026-12-05 16:18:03 joint4_e30/on swap_T seed=4300049 frame=576/600 hist=3 policy=0.5s elapsed=222s
[closed-loop] 2026-12-05 16:18:11 done  joint4_e30/on swap_T seed=4300049 success=False targets=600/600 reward=0.0 lift=None  269s

label/mode              task               n  success  95% CI        lift5cm  reward  targets dep_null  dep_off   dep_on  pol_s
joint4_e30/on           swap_T            10     0.90  [0.60,0.98]         -    0.90      322        -        -        -    0.6

[summary] 10 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/swaptdiag/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c41desc-joint4-swapT-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'swap_T'
[queue5] 2026-12-06 00:18:22 A40-c41desc-joint4-swapT-s0: DONE  swap_T/on n=10  prog=0.00
```

## A40-c47-rank-official-fetch (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-rank-official-fetch.log):
```
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/404

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/workspace/FastWAM-memory2/scripts/memory_v2/migrate/relay.py", line 81, in <module>
    main()
  File "/workspace/FastWAM-memory2/scripts/memory_v2/migrate/relay.py", line 49, in main
    names = [x.path for x in api.list_repo_tree(args.repo, path_in_repo=prefix, repo_type="model", recursive=True)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hf-tools/lib/python3.12/site-packages/huggingface_hub/hf_api.py", line 3922, in list_repo_tree
    for path_info in paginate(path=tree_url, headers=headers, params={"recursive": recursive, "expand": expand}):
  File "/opt/hf-tools/lib/python3.12/site-packages/huggingface_hub/utils/_pagination.py", line 36, in paginate
    hf_raise_for_status(r)
  File "/opt/hf-tools/lib/python3.12/site-packages/huggingface_hub/utils/_http.py", line 781, in hf_raise_for_status
    raise _format(RemoteEntryNotFoundError, message, response, repo_type=repo_type, repo_id=repo_id) from e
huggingface_hub.errors.RemoteEntryNotFoundError: 404 Client Error. (Request ID: Root=1-6b13f13d-67d2c8ae5a2d92a90bef549c;478726b0-6891-451c-addb-90d6379327db)

Entry Not Found for url: https://huggingface.co/api/models/hhyfred/memwam-diag-v1/tree/main/diag%2Frmbench_demo_blocks_ranking_try?recursive=true&expand=false.
diag/rmbench_demo_blocks_ranking_try does not exist on "main"
waiting for diag/rmbench_demo_blocks_ranking_try 2026-12-05 11:10:53
[relay] get hhyfred/memwam-diag-v1/diag/rmbench_demo_blocks_ranking_try/rmbench_demo_blocks_ranking_try.tgz -> outputs/fullft/rmbench_demo_blocks_ranking_try/rmbench_demo_blocks_ranking_try.tgz (3381748687 bytes)
[relay] get hhyfred/memwam-diag-v1/diag/rmbench_demo_blocks_ranking_try/rmbench_demo_blocks_ranking_try.tgz.sha256 -> outputs/fullft/rmbench_demo_blocks_ranking_try/rmbench_demo_blocks_ranking_try.tgz.sha256 (102 bytes)
rmbench_demo_blocks_ranking_try.tgz: OK
official ranking demos: 50 hdf5, 50 seeds
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-c47-rank-official-fetch.log):
```

[pool] 2026-12-05 19:00:43 exec A40-c47-rank-official-fetch GPU None 
[pool] 2026-12-05 19:00:51 A40-c47-rank-official-fetch: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-c47-rank-official-fetch.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c47-rank-official-fetch.md
[queue5] 2026-12-05 19:19:26 A40-c47-rank-official-fetch: PASS  rc=0
```

## A40-v23-rank_joint4-e10-smoke (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-smoke.log):
```
  joint4_e10_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4_e20_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e30_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa21_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000

[summary] 14 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 20:23:33 A40-v23-rank_joint4-e10-smoke: PASS  blocks_ranking_try/on n=1  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s0 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s0.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  49    23      25       0        1  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  49    21      23       2        3  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  49    19      22       4        4  0.001
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  49    20      25       3        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  49    17      23       6        3  0.002
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  49    21      25       2        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  49    23      25       0        1  0.000

[summary] 2357 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 23:07:53 A40-v23-rank_joint4-e10-rank-s0: DONE  blocks_ranking_try/on n=38  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s1 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s1.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  47    23      24       0        0  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  47    21      21       2        3  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  47    19      20       4        4  0.002
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  47    20      23       3        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  47    17      22       6        2  0.004
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  47    21      23       2        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  47    23      23       0        1  0.000

[summary] 2354 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 23:02:33 A40-v23-rank_joint4-e10-rank-s1: DONE  blocks_ranking_try/on n=37  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s2 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s2.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  39    17      22       0        0  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  39    16      20       1        2  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  39    14      20       3        2  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  39    14      21       3        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  39    11      20       6        2  0.009
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  39    16      21       1        1  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  39    17      21       0        1  0.000

[summary] 2345 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 22:49:57 A40-v23-rank_joint4-e10-rank-s2: DONE  blocks_ranking_try/on n=36  prog=0.00
```

## A40-v23-rank_joint4-e10-rank-s3 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-rank_joint4-e10-rank-s3.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on  73    36      35       0        2  0.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on  73    32      34       4        3  0.000
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on  73    31      30       5        7  0.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on  73    31      36       5        1  0.000
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on  73    27      33       9        4  0.000
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on  73    33      35       3        2  0.000
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on  73    34      36       2        1  0.000

[summary] 2383 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-rank_joint4-e10-rank-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 23:31:51 A40-v23-rank_joint4-e10-rank-s3: DONE  blocks_ranking_try/on n=40  prog=0.00
```

## A40-v23-press_g400-e5-smoke (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-smoke.log):
```
rearr_pw_h100_wa20_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      388        -        -        -    0.5
rearr_pw_h100_wa21_e30_smoke/onrearrange_blocks   1     1.00  [0.21,1.00]      1.00    1.00      386        -        -        -    0.5

paired on common scenes (A vs B):                         n  both  only A  only B  neither  McNemar p
  joint4_e10_smoke/on      vs joint4_e20_smoke/on        1     1       0       0        0  1.000
  joint4_e10_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4_e20_smoke/on      vs joint4_e30_smoke/on        1     1       0       0        0  1.000
  joint4p_e10_smoke/on     vs joint4p_e20_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e10_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e20_smoke/on     vs joint4p_e30_smoke/on       1     0       0       0        1  1.000
  joint4p_e20_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  joint4p_e30_smoke/on     vs press_g400_e5_smoke/on     1     0       0       1        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa19_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_avg10_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa19_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa20_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_avg10_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_wa20_e30_smoke/on vs rearr_pw_h100_wa21_e30_smoke/on   1     1       0       0        0  1.000

[summary] 12 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-smoke.log):
```

[pool] 2026-12-05 18:21:35 exec A40-v23-press_g400-e5-smoke GPU 1 
[pool] 2026-12-05 18:21:43 A40-v23-press_g400-e5-smoke: start (attempt 1/3) on GPU 1; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-smoke.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-smoke.md
[queue5] 2026-12-05 18:28:45 A40-v23-press_g400-e5-smoke: PASS  press_button/on n=1 pressed=1 n1_correct=1 n2_correct=1 confirmed=1 count_correct=1 success=1 prog=1.00
```

## A40-v23-press_g400-e5-press-s0 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s0.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          52     2       5      17       28  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  39    36       3       0        0  0.250
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  39    33       3       3        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  39    31       2       5        1  0.453
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  39    33       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  39    30       2       6        1  0.289
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  39    35       1       3        0  0.625

[summary] 2191 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s0.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s0 GPU 2 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s0: start (attempt 1/3) on GPU 2; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s0.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s0.md
[queue5] 2026-12-05 19:48:09 A40-v23-press_g400-e5-press-s0: DONE  press_button/on n=52 pressed=52 n1_correct=31 n2_correct=25 confirmed=52 count_correct=19 success=19 prog=0.54
```

## A40-v23-press_g400-e5-press-s1 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s1.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          60     3       6      18       33  0.023
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  60    54       5       1        0  0.219
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  60    49       4       6        1  0.754
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  60    46       3       9        2  0.146
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  60    52       3       3        2  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  60    47       2       8        3  0.109
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  60    52       3       5        0  0.727

[summary] 2220 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s1.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s1 GPU 3 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s1: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s1.md
[queue5] 2026-12-05 20:09:07 A40-v23-press_g400-e5-press-s1: DONE  press_button/on n=60 pressed=60 n1_correct=36 n2_correct=29 confirmed=60 count_correct=21 success=21 prog=0.53
```

## A40-v23-press_g400-e5-press-s2 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s2.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          59     3       5      18       33  0.011
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  48    44       3       1        0  0.625
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  48    40       3       5        0  0.727
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  48    37       2       8        1  0.109
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  48    42       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  48    37       2       8        1  0.109
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  48    44       1       3        0  0.625

[summary] 2207 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s2.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s2 GPU 4 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s2: start (attempt 1/3) on GPU 4; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s2.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s2.md
[queue5] 2026-12-05 19:59:50 A40-v23-press_g400-e5-press-s2: DONE  press_button/on n=59 pressed=59 n1_correct=35 n2_correct=29 confirmed=59 count_correct=21 success=21 prog=0.53
```

## A40-v23-press_g400-e5-press-s3 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s3.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          58     3       5      18       32  0.011
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  47    43       3       1        0  0.625
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  47    39       3       5        0  0.727
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  47    37       2       7        1  0.180
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  47    41       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  47    36       2       8        1  0.109
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  47    43       1       3        0  0.625

[summary] 2205 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s3.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s3 GPU 5 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s3: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s3.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s3.md
[queue5] 2026-12-05 19:59:26 A40-v23-press_g400-e5-press-s3: DONE  press_button/on n=58 pressed=58 n1_correct=35 n2_correct=28 confirmed=58 count_correct=21 success=21 prog=0.54
```

## A40-v23-press_g400-e5-press-s4 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s4.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          50     2       4      17       27  0.007
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  39    36       3       0        0  0.250
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  39    33       3       3        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  39    31       2       5        1  0.453
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  39    33       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  39    30       2       6        1  0.289
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  39    35       1       3        0  0.625

[summary] 2189 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s4.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s4 GPU 6 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s4: start (attempt 1/3) on GPU 6; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s4.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s4.md
[queue5] 2026-12-05 19:47:43 A40-v23-press_g400-e5-press-s4: DONE  press_button/on n=50 pressed=50 n1_correct=30 n2_correct=25 confirmed=50 count_correct=19 success=19 prog=0.55
```

## A40-v23-press_g400-e5-press-s5 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s5.log):
```
  joint4p_e20/on           vs rearr_pw_h100_wa21_e30/on 100    88       5       7        0  0.774
  joint4p_e30/on           vs press_g400_e5/on          57     2       5      18       32  0.011
  joint4p_e30/on           vs rearr_pw_h100_wa19_avg10/on 100    82      13       5        0  0.096
  joint4p_e30/on           vs rearr_pw_h100_wa19_e30/on 100    78      17       5        0  0.017
  joint4p_e30/on           vs rearr_pw_h100_wa20_avg10/on 100    87       8       4        1  0.388
  joint4p_e30/on           vs rearr_pw_h100_wa20_e30/on 100    75      20       3        2  0.000
  joint4p_e30/on           vs rearr_pw_h100_wa21_avg10/on  47    43       3       1        0  0.625
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on  47    39       3       5        0  0.727
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on  47    37       2       7        1  0.180
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on  47    41       2       3        1  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on  47    36       2       8        1  0.109
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on  47    43       1       3        0  0.625

[summary] 2204 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s5.log):
```

[pool] 2026-12-05 18:28:48 exec A40-v23-press_g400-e5-press-s5 GPU 7 
[pool] 2026-12-05 18:28:56 A40-v23-press_g400-e5-press-s5: start (attempt 1/3) on GPU 7; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s5.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s5.md
[queue5] 2026-12-05 19:59:22 A40-v23-press_g400-e5-press-s5: DONE  press_button/on n=57 pressed=57 n1_correct=34 n2_correct=27 confirmed=57 count_correct=20 success=20 prog=0.53
```

## A40-v23-press_g400-e5-press-s6 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s6.log):
```
  joint4p_e30/on           vs rearr_pw_h100_wa21_e30/on 100    90       5       5        0  1.000
  joint4p_e30/on           vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa19_e30/on 100    75      12       8        5  0.503
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_avg10/on 100    82       5       9        4  0.424
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa20_e30/on 100    71      16       7        6  0.093
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    81       6      11        2  0.332
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa21_e30/on 100    83       4      12        1  0.077
  rearr_pw_h100_wa19_avg10/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_avg10/on 100    80       3      11        6  0.057
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa20_e30/on 100    67      16      11        6  0.442
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_avg10/on 100    79       4      13        4  0.049
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa21_e30/on 100    79       4      16        1  0.012
  rearr_pw_h100_wa19_e30/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa20_e30/on 100    75      16       3        6  0.004
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_avg10/on 100    86       5       6        3  1.000
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa21_e30/on 100    87       4       8        1  0.388
  rearr_pw_h100_wa20_avg10/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_avg10/on 100    75       3      17        5  0.003
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa21_e30/on 100    74       4      21        1  0.001
  rearr_pw_h100_wa20_e30/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa21_e30/on 100    88       4       7        1  0.549
  rearr_pw_h100_wa21_avg10/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250
  rearr_pw_h100_wa21_e30/on vs rearr_pw_h100_wa22_e30/on   3     0       3       0        0  0.250

[summary] 2285 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v23/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v23-press_g400-e5-press-s6.log):
```

[pool] 2026-12-05 20:08:52 exec A40-v23-press_g400-e5-press-s6 GPU 3 
[pool] 2026-12-05 20:09:00 A40-v23-press_g400-e5-press-s6: start (attempt 1/3) on GPU 3; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v23-press_g400-e5-press-s6.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s6.md
[queue5] 2026-12-05 21:35:41 A40-v23-press_g400-e5-press-s6: DONE  press_button/on n=70 pressed=70 n1_correct=39 n2_correct=36 confirmed=70 count_correct=23 success=23 prog=0.51
```

## A40-fetch-ranking_v3a_s18-e30 (done, attempt 3, GPU None)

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
  "time": "2026-12-03 08:55:19",
  "why": "ended with the previous dispatcher (container restart); not counted"
 },
 {
  "attempt": 3,
  "gpu": null,
  "time": "2026-12-04 17:28:41",
  "why": "ended with the previous dispatcher (container restart); not counted"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ranking_v3a_s18-e30.log):
```
[fetch] 2026-12-04 18:01:07 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:06:07 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:11:08 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:16:08 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:21:09 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:26:09 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:31:10 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:36:10 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:41:11 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:46:12 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:51:12 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 18:56:13 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 19:01:13 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 19:06:14 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] 2026-12-04 19:11:14 waiting for exports/ranking_v3a_s18_e30 on the relay
[fetch] disk before: /dev/sdb         19T   12T  5.8T  67% /workspace/FastWAM-memory2
[fetch] 2026-12-04 19:16:15 fetching ranking_v3a_s18_e30 (attempt 1)
[relay] get hhyfred/memwam-fullft/exports/ranking_v3a_s18_e30/export_e30.pt -> /workspace/FastWAM-memory2/outputs/fullft/exports/ranking_v3a_s18_e30/export_e30.pt (12042809541 bytes)
[relay] get hhyfred/memwam-fullft/exports/ranking_v3a_s18_e30/export_e30.pt.sha256 -> /workspace/FastWAM-memory2/outputs/fullft/exports/ranking_v3a_s18_e30/export_e30.pt.sha256 (80 bytes)
export_e30.pt: OK
total 11760576
drwxr-xr-x   2 root root        4096 Dec  4 19:25 .
drwxr-xr-x 152 root root        4096 Dec  4 19:16 ..
-rw-r--r--   1 root root 12042809541 Dec  4 19:25 export_e30.pt
-rw-r--r--   1 root root          80 Dec  4 19:25 export_e30.pt.sha256
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-ranking_v3a_s18-e30.log):
```

[pool] 2026-12-03 08:56:34 exec A40-fetch-ranking_v3a_s18-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-ranking_v3a_s18-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ranking_v3a_s18-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-ranking_v3a_s18-e30 GPU None 
[pool] 2026-12-04 17:30:06 A40-fetch-ranking_v3a_s18-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-ranking_v3a_s18-e30.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-ranking_v3a_s18-e30.md
[queue5] 2026-12-05 03:25:20 A40-fetch-ranking_v3a_s18-e30: PASS  rc=0
```

## A40-v22-ranking_v3a_s18-e30-smoke (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-smoke.log):
```
  rearr_pw_h100_s18_e30_smoke/on vs rearr_pw_long_s18_e60_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_s18_e30_smoke/on vs rearr_pw_rp_e30_smoke/on   1     1       0       0        0  1.000
  rearr_pw_h100_s18_e30_smoke/on vs rearr_pw_s18_rp_e30_smoke/on   1     1       0       0        0  1.000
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
  swapT_ar_ow_e30_smoke/on vs swapT_joint3_s18_e30_smoke/on   1     0       0       1        0  1.000
  swapT_ar_ow_e30_smoke/on vs swapT_ow_e30_smoke/on      1     0       0       0        1  1.000
  swapT_joint3_s18_e30_smoke/on vs swapT_ow_e30_smoke/on      1     0       1       0        0  1.000

[summary] 24 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22smoke/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-smoke.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 13:27:54 A40-v22-ranking_v3a_s18-e30-smoke: PASS  blocks_ranking_try/on n=1  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s0 (done, attempt 1, GPU 3)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s0.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3147 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s0.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 16:04:27 A40-v22-ranking_v3a_s18-e30-rank-s0: DONE  blocks_ranking_try/on n=67  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s1 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s1.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3128 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s1.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 15:25:06 A40-v22-ranking_v3a_s18-e30-rank-s1: DONE  blocks_ranking_try/on n=48  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s2 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s2.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3131 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s2.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 15:30:38 A40-v22-ranking_v3a_s18-e30-rank-s2: DONE  blocks_ranking_try/on n=51  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s3 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s3.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3145 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s3.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 16:02:33 A40-v22-ranking_v3a_s18-e30-rank-s3: DONE  blocks_ranking_try/on n=65  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s4 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s4.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3132 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s4.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 15:31:05 A40-v22-ranking_v3a_s18-e30-rank-s4: DONE  blocks_ranking_try/on n=52  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s5 (done, attempt 1, GPU 4)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s5.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3161 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s5.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 16:35:22 A40-v22-ranking_v3a_s18-e30-rank-s5: DONE  blocks_ranking_try/on n=77  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s6 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s6.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3190 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s6.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 17:27:28 A40-v22-ranking_v3a_s18-e30-rank-s6: DONE  blocks_ranking_try/on n=95  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s7 (done, attempt 1, GPU 1)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s7.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3188 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 17:25:31 A40-v22-ranking_v3a_s18-e30-rank-s7: DONE  blocks_ranking_try/on n=94  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s8 (done, attempt 1, GPU 6)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s8.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3195 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 17:53:14 A40-v22-ranking_v3a_s18-e30-rank-s8: DONE  blocks_ranking_try/on n=98  prog=0.00
```

## A40-v22-ranking_v3a_s18-e30-rank-s9 (done, attempt 1, GPU 5)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e30-rank-s9.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3199 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e30-rank-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 18:20:28 A40-v22-ranking_v3a_s18-e30-rank-s9: DONE  blocks_ranking_try/on n=100  prog=0.00
```

## A40-v22-ranking_v3a_s18-e20-rank-s7 (done, attempt 1, GPU 0)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e20-rank-s7.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3123 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e20-rank-s7.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 15:17:16 A40-v22-ranking_v3a_s18-e20-rank-s7: DONE  blocks_ranking_try/on n=80  prog=0.00
```

## A40-v22-ranking_v3a_s18-e20-rank-s8 (done, attempt 1, GPU 2)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e20-rank-s8.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3193 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e20-rank-s8.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 17:39:55 A40-v22-ranking_v3a_s18-e20-rank-s8: DONE  blocks_ranking_try/on n=97  prog=0.00
```

## A40-v22-ranking_v3a_s18-e20-rank-s9 (done, attempt 1, GPU 7)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-v22-ranking_v3a_s18-e20-rank-s9.log):
```
  rearr_pw_long_s18_e45/on vs rearr_pw_s18_rp_e30/on   100    76      11      10        3  1.000
  rearr_pw_long_s18_e45/on vs rearrange_ar_s18_e30/on  100    69      18      12        1  0.362
  rearr_pw_long_s18_e45/on vs rearrange_arprop_s18_e30/on 100    29      58       4        9  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_rp_e30/on       100    56      29       7        8  0.000
  rearr_pw_long_s18_e60/on vs rearr_pw_s18_rp_e30/on   100    74      11      12        3  1.000
  rearr_pw_long_s18_e60/on vs rearrange_ar_s18_e30/on  100    68      17      13        2  0.585
  rearr_pw_long_s18_e60/on vs rearrange_arprop_s18_e30/on 100    26      59       7        8  0.000
  rearr_pw_rp_e30/on       vs rearr_pw_s18_rp_e30/on   100    58       5      28        9  0.000
  rearr_pw_rp_e30/on       vs rearrange_ar_s18_e30/on  100    53      10      28        9  0.005
  rearr_pw_rp_e30/on       vs rearrange_arprop_s18_e30/on 100    20      43      13       24  0.000
  rearr_pw_s18_rp_e30/on   vs rearrange_ar_s18_e30/on  100    70      16      11        3  0.442
  rearr_pw_s18_rp_e30/on   vs rearrange_arprop_s18_e30/on 100    28      58       5        9  0.000
  rearrange_ar_s18_e30/on  vs rearrange_arprop_s18_e30/on 100    29      52       4       15  0.000
  swapT_ar_ow_e30/on       vs swapT_ar_ow_s18_e30/on   100    26       4      21       49  0.001
  swapT_ar_ow_e30/on       vs swapT_joint3_s18_e30/on  100    29       1      59       11  0.000
  swapT_ar_ow_e30/on       vs swapT_ow_e30/on          100    26       4      19       51  0.003
  swapT_ar_ow_e30/on       vs swapT_ow_s18_e30/on      100    24       6      16       54  0.052
  swapT_ar_ow_s18_e30/on   vs swapT_joint3_s18_e30/on  100    43       4      45        8  0.000
  swapT_ar_ow_s18_e30/on   vs swapT_ow_e30/on          100    32      15      13       40  0.851
  swapT_ar_ow_s18_e30/on   vs swapT_ow_s18_e30/on      100    28      19      12       41  0.281
  swapT_joint3_s18_e30/on  vs swapT_ow_e30/on          100    41      47       4        8  0.000
  swapT_joint3_s18_e30/on  vs swapT_ow_s18_e30/on      100    35      53       5        7  0.000
  swapT_ow_e30/on          vs swapT_ow_s18_e30/on      100    32      13       8       47  0.383

[summary] 3200 episodes, 0 open errors -> /workspace/FastWAM-memory2/outputs/memory_v2/closed_loop/v22/SUMMARY.json
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-v22-ranking_v3a_s18-e20-rank-s9.log):
```
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 386, in main
    lines += section_result(task, s)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/FastWAM-memory2/scripts/memory_v2/autopsy.py", line 154, in section_result
    out += ["", "| condition | n | " + " | ".join(ORDER[cells[0][0].split('/')[0]]) + " | progress | decision correct | reference (same scenes) |",
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'blocks_ranking_try'
[queue5] 2026-12-05 18:21:01 A40-v22-ranking_v3a_s18-e20-rank-s9: DONE  blocks_ranking_try/on n=100  prog=0.00
```

## A40-V22-DESC-c29 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V22-DESC-c29.log):
```

[queue5] 2026-12-05 18:21:05 $ bash -c cd /workspace/FastWAM-memory2 && PYTHONPATH=src /opt/mwam/bin/python scripts/fullft/v22_verdict.py desc blocks_ranking_try v20:ranking_v3a_e30 v22:ranking_v3a_s18_e30 v22:ranking_v3a_s18_e20 --name=c29
{"run": "plan v22 described: v22:ranking_v3a_s18_e30 / v22:ranking_v3a_s18_e20 beside v20:ranking_v3a_e30 (blocks_ranking_try)", "reference": "v20:ranking_v3a_e30", "reference_success": 91, "items": {"v22:ranking_v3a_s18_e30": {"finished": 100, "success": 59, "against_reference": {"scenes": 100, "new": 59, "ref": 91, "D": -0.32, "ci95": [-0.42, -0.22], "only_new": 3, "only_ref": 35}}, "v22:ranking_v3a_s18_e20": {"finished": 100, "success": 81, "against_reference": {"scenes": 100, "new": 81, "ref": 91, "D": -0.1, "ci95": [-0.19, -0.01], "only_new": 6, "only_ref": 16}}}, "verdict": "DESCRIBED"}
V22 DESC c29: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-V22-DESC-c29.log):
```

[pool] 2026-12-05 18:20:57 exec A40-V22-DESC-c29 GPU None 
[pool] 2026-12-05 18:21:05 A40-V22-DESC-c29: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-V22-DESC-c29.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V22-DESC-c29.md
[queue5] 2026-12-05 18:21:15 A40-V22-DESC-c29: PASS  rc=0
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log):
```
[fetch] 2026-12-05 14:23:22 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:33:23 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:38:24 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:48:25 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 14:58:26 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:08:27 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:18:28 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:28:29 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:38:30 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:43:31 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:53:32 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 16:03:33 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 16:13:34 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/swapT_joint3_ow_e10 on the relay
[fetch] 2026-12-05 16:23:35 waiting for exports/swapT_joint3_ow_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e10.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-03 08:56:45 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e10 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e10.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log):
```
[fetch] 2026-12-05 14:23:25 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:28:26 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:33:27 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:38:27 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:43:28 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:48:28 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:53:29 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 14:58:29 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:03:30 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:08:30 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:13:31 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:18:31 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:23:32 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:28:32 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:33:33 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:38:34 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:43:34 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:48:35 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:53:35 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 15:58:36 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 16:03:36 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 16:08:37 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 16:13:37 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 16:18:38 waiting for exports/swapT_joint3_ow_e20 on the relay
[fetch] 2026-12-05 16:23:38 waiting for exports/swapT_joint3_ow_e20 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_joint3_ow-e20.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_joint3_ow-e20 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_joint3_ow-e20: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_joint3_ow-e20.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_s19_e30 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/rearr_pw_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_s19-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_s19-e30 GPU None 
[pool] 2026-12-04 17:30:07 A40-fetch-rearr_pw_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_s19-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[fetch] 2026-12-05 14:23:22 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:33:23 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:43:24 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:48:25 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 14:58:26 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:08:27 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:18:28 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:28:29 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:38:30 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:43:31 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:53:32 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 16:03:33 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 16:13:34 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_h100_s19_e30 on the relay
[fetch] 2026-12-05 16:23:35 waiting for exports/rearr_pw_h100_s19_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s19-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s19-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s19-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s19-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:48:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 15:58:32 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/rearr_pw_h100_s20_e30 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/rearr_pw_h100_s20_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-rearr_pw_h100_s20-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-rearr_pw_h100_s20-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-rearr_pw_h100_s20-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-rearr_pw_h100_s20-e30.log
```

## A40-fetch-swapT_ar_s18-e30 (running, attempt 3, GPU None)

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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_ar_s18-e30.log):
```
[fetch] 2026-12-05 14:23:24 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:28:24 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:33:25 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:38:25 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:43:26 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:48:26 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:53:27 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 14:58:27 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:03:28 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:08:28 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:13:29 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:18:30 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:23:30 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:28:31 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:33:31 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:38:32 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:43:32 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:48:33 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:53:33 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 15:58:34 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 16:03:34 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 16:08:35 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 16:13:35 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 16:18:36 waiting for exports/swapT_ar_s18_e30 on the relay
[fetch] 2026-12-05 16:23:36 waiting for exports/swapT_ar_s18_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-swapT_ar_s18-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-swapT_ar_s18-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-swapT_ar_s18-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_ar_s18-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-swapT_ar_s18-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-swapT_ar_s18-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_ar_s18-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-swapT_ar_s18-e30 GPU None 
[pool] 2026-12-04 17:30:08 A40-fetch-swapT_ar_s18-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-swapT_ar_s18-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log):
```
[fetch] 2026-12-05 14:23:21 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:28:22 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:33:22 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:38:23 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:43:23 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:48:24 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:53:25 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 14:58:25 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:03:26 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:08:26 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:13:27 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:18:27 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:23:28 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:28:28 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:33:29 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:38:29 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:43:30 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:48:30 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:53:31 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 15:58:31 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 16:03:32 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 16:08:33 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 16:13:33 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 16:18:34 waiting for exports/cover_none_e30 on the relay
[fetch] 2026-12-05 16:23:34 waiting for exports/cover_none_e30 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-cover_none-e30.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log

[pool] 2026-12-03 08:56:34 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-cover_none-e30 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-cover_none-e30: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-cover_none-e30.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log):
```
[fetch] 2026-12-05 14:23:27 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:28:28 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:33:28 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:38:29 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:43:29 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:48:30 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:53:30 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 14:58:31 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:03:31 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:08:32 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:13:33 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:18:33 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:23:34 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:28:34 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:33:35 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:38:35 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:43:36 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:48:36 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:53:37 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 15:58:37 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 16:03:38 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 16:08:38 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 16:13:39 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 16:18:39 waiting for exports/obs_s800_s18_e10 on the relay
[fetch] 2026-12-05 16:23:40 waiting for exports/obs_s800_s18_e10 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-obs_s800_s18-e10.log):
```
[pool] 2026-11-30 14:10:53 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-11-30 14:11:02 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log

[pool] 2026-12-03 08:56:35 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-03 08:56:46 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log

[pool] 2026-12-04 17:29:58 exec A40-fetch-obs_s800_s18-e10 GPU None 
[pool] 2026-12-04 17:30:09 A40-fetch-obs_s800_s18-e10: start (attempt 3/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s800_s18-e10.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log):
```
[autoprune-loop] 2026-12-05 17:32:57 next check in 60 min
[autoprune-loop] 2026-12-05 18:32:57 usage refresh + check
[autoprune-loop] 2026-12-05 18:33:04 usage refreshed; prune check
HF PRUNE AUTO: 82.5% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 18:33:04 next check in 60 min
[autoprune-loop] 2026-12-05 19:33:04 usage refresh + check
[autoprune-loop] 2026-12-05 19:33:11 usage refreshed; prune check
HF PRUNE AUTO: 84.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 19:33:11 next check in 60 min
[autoprune-loop] 2026-12-05 20:33:11 usage refresh + check
[autoprune-loop] 2026-12-05 20:33:18 usage refreshed; prune check
HF PRUNE AUTO: 79.2% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 20:33:18 next check in 60 min
[autoprune-loop] 2026-12-05 21:33:18 usage refresh + check
[autoprune-loop] 2026-12-05 21:33:24 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 21:33:25 next check in 60 min
[autoprune-loop] 2026-12-05 22:33:25 usage refresh + check
[autoprune-loop] 2026-12-05 22:33:31 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 22:33:31 next check in 60 min
[autoprune-loop] 2026-12-05 23:33:31 usage refresh + check
[autoprune-loop] 2026-12-05 23:33:38 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 23:33:38 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop3.log):
```
[pool] 2026-12-02 14:52:49 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-02 14:52:56 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-03 08:56:35 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-03 08:56:46 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log

[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop3 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop3: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop3.log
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
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log):
```
[autoprune-loop] 2026-12-05 17:41:42 next check in 60 min
[autoprune-loop] 2026-12-05 18:41:42 usage refresh + check
[autoprune-loop] 2026-12-05 18:41:49 usage refreshed; prune check
HF PRUNE AUTO: 82.5% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 18:41:49 next check in 60 min
[autoprune-loop] 2026-12-05 19:41:49 usage refresh + check
[autoprune-loop] 2026-12-05 19:41:56 usage refreshed; prune check
HF PRUNE AUTO: 84.0% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 19:41:56 next check in 60 min
[autoprune-loop] 2026-12-05 20:41:56 usage refresh + check
[autoprune-loop] 2026-12-05 20:42:03 usage refreshed; prune check
HF PRUNE AUTO: 79.2% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 20:42:03 next check in 60 min
[autoprune-loop] 2026-12-05 21:42:03 usage refresh + check
[autoprune-loop] 2026-12-05 21:42:09 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 21:42:09 next check in 60 min
[autoprune-loop] 2026-12-05 22:42:09 usage refresh + check
[autoprune-loop] 2026-12-05 22:42:16 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 22:42:16 next check in 60 min
[autoprune-loop] 2026-12-05 23:42:16 usage refresh + check
[autoprune-loop] 2026-12-05 23:42:22 usage refreshed; prune check
HF PRUNE AUTO: 82.8% <= 85 %, nothing to do
[autoprune-loop] 2026-12-05 23:42:23 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop4.log):
```
[pool] 2026-12-03 08:34:04 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-03 08:34:11 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-03 08:56:35 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-03 08:56:46 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log

[pool] 2026-12-04 17:29:58 exec A40-HF-autoprune-loop4 GPU None 
[pool] 2026-12-04 17:30:09 A40-HF-autoprune-loop4: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop4.log
```

## A40-C29-split-diag1 (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-C29-split-diag1.log):
```
== v22:ranking_v3a_s18_e30: 100 episodes
  first_repeat: {'success': {'no repeat': 34, 'A same order pressed again, no swap between': 24, 'B swapped away and straight back': 1}, 'failure': {'C back to an earlier order': 8, 'B swapped away and straight back': 7, 'no repeat': 4, 'A same order pressed again, no swap between': 22}}
  first_repeat_record: {'A / prev press in record True / last swap in record None': 37, 'C / prev press in record True / last swap in record True': 8, 'B / prev press in record True / last swap in record True': 8, 'A / prev press in record True / last swap in record True': 9}
  first_repeat_record_entries: {'median': 3.0, 'max': 69, 'n': 62}
  first_repeat_after_first_swap: {'success': {'no repeat': 53, 'A same order pressed again, no swap between': 4, 'C back to an earlier order': 1, 'B swapped away and straight back': 1}, 'failure': {'C back to an earlier order': 12, 'B swapped away and straight back': 12, 'no repeat': 4, 'A same order pressed again, no swap between': 13}}
  first_repeat_after_first_swap_record: {'C / prev press in record True / last swap in record True': 13, 'B / prev press in record True / last swap in record True': 13, 'A / prev press in record True / last swap in record True': 17}
  first_repeat_after_first_swap_record_entries: {'median': 48, 'max': 69, 'n': 43}
  success_by_expert_position: {'1': '18/19', '2': '16/26', '3': '7/14', '4': '9/17', '5': '9/24'}
  success_by_model_position: {'1': '20/20', '2': '18/18', '3': '11/11', '4': '9/9', 'never': '1/42'}
  first_swap_is_experts: {'True': 100}
  start_presses_before_first_swap: {1: 63, 2: 19, 3: 12, 4: 3, 6: 2, 12: 1}

== v22:ranking_v3a_s18_e20: 100 episodes
  first_repeat: {'success': {'A same order pressed again, no swap between': 18, 'no repeat': 63}, 'failure': {'B swapped away and straight back': 6, 'A same order pressed again, no swap between': 12, 'no repeat': 1}}
  first_repeat_record: {'A / prev press in record True / last swap in record True': 15, 'A / prev press in record True / last swap in record None': 15, 'B / prev press in record True / last swap in record True': 6}
  first_repeat_record_entries: {'median': 27.0, 'max': 69, 'n': 36}
  first_repeat_after_first_swap: {'success': {'A same order pressed again, no swap between': 6, 'no repeat': 75}, 'failure': {'B swapped away and straight back': 6, 'A same order pressed again, no swap between': 12, 'no repeat': 1}}
  first_repeat_after_first_swap_record: {'A / prev press in record True / last swap in record True': 18, 'B / prev press in record True / last swap in record True': 6}
  first_repeat_after_first_swap_record_entries: {'median': 49.0, 'max': 69, 'n': 24}
  success_by_expert_position: {'1': '19/19', '2': '26/26', '3': '2/14', '4': '15/17', '5': '19/24'}
  success_by_model_position: {'1': '24/24', '2': '22/22', '3': '15/15', '4': '18/18', '5': '2/2', 'never': '0/19'}
  first_swap_is_experts: {'True': 100}
  start_presses_before_first_swap: {0: 4, 1: 81, 4: 1, 2: 12, 3: 2}

DIAG V21 DIAG1: DESCRIBED
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-C29-split-diag1.log):
```

[pool] 2026-12-05 19:10:20 exec A40-C29-split-diag1 GPU None 
[pool] 2026-12-05 19:10:28 A40-C29-split-diag1: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-C29-split-diag1.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-C29-split-diag1.md
[queue5] 2026-12-05 19:48:26 A40-C29-split-diag1: PASS  rc=0
```

## verdicts in the last 24.0 h

- A40-v23-rearr_pw_h100_wa19-e30-rearr-s5: **DONE** (2026-12-05 00:36:02) rearrange_blocks/on n=77  prog=0.00
- A40-v23-rearr_pw_h100_wa19-e30-rearr-s6: **DONE** (2026-12-05 00:46:08) rearrange_blocks/on n=87  prog=0.00
- A40-v23-rearr_pw_h100_wa19-e30-rearr-s7: **DONE** (2026-12-05 00:48:18) rearrange_blocks/on n=88  prog=0.00
- A40-v23-rearr_pw_h100_wa19-e30-rearr-s8: **DONE** (2026-12-05 00:51:42) rearrange_blocks/on n=90  prog=0.00
- A40-v23-rearr_pw_h100_wa19-e30-rearr-s9: **DONE** (2026-12-05 01:23:39) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-smoke: **PASS** (2026-12-05 00:56:02) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s0: **DONE** (2026-12-05 01:33:16) rearrange_blocks/on n=24  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s1: **DONE** (2026-12-05 01:35:05) rearrange_blocks/on n=26  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s2: **DONE** (2026-12-05 01:55:43) rearrange_blocks/on n=49  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s3: **DONE** (2026-12-05 02:01:06) rearrange_blocks/on n=54  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s4: **DONE** (2026-12-05 02:11:57) rearrange_blocks/on n=68  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s5: **DONE** (2026-12-05 02:12:00) rearrange_blocks/on n=69  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s6: **DONE** (2026-12-05 02:35:53) rearrange_blocks/on n=91  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s7: **DONE** (2026-12-05 02:37:02) rearrange_blocks/on n=93  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s8: **DONE** (2026-12-05 02:41:46) rearrange_blocks/on n=96  prog=0.00
- A40-v23-rearr_pw_h100_wa19-avg10-rearr-s9: **DONE** (2026-12-05 02:54:03) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-smoke: **PASS** (2026-12-05 00:58:57) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s0: **DONE** (2026-12-05 02:52:22) rearrange_blocks/on n=14  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s1: **DONE** (2026-12-05 03:19:22) rearrange_blocks/on n=46  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s2: **DONE** (2026-12-05 03:21:53) rearrange_blocks/on n=49  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s3: **DONE** (2026-12-05 03:23:16) rearrange_blocks/on n=51  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s4: **DONE** (2026-12-05 03:31:55) rearrange_blocks/on n=57  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s5: **DONE** (2026-12-05 03:48:27) rearrange_blocks/on n=70  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s6: **DONE** (2026-12-05 04:01:18) rearrange_blocks/on n=77  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s7: **DONE** (2026-12-05 04:10:48) rearrange_blocks/on n=81  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s8: **DONE** (2026-12-05 04:43:26) rearrange_blocks/on n=99  prog=0.00
- A40-v23-rearr_pw_h100_wa20-e30-rearr-s9: **DONE** (2026-12-05 04:46:04) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-smoke: **PASS** (2026-12-05 04:44:22) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s0: **DONE** (2026-12-05 05:22:51) rearrange_blocks/on n=34  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s1: **DONE** (2026-12-05 05:20:37) rearrange_blocks/on n=32  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s2: **DONE** (2026-12-05 05:30:38) rearrange_blocks/on n=41  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s3: **DONE** (2026-12-05 05:30:13) rearrange_blocks/on n=40  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s4: **DONE** (2026-12-05 05:56:40) rearrange_blocks/on n=58  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s5: **DONE** (2026-12-05 06:03:46) rearrange_blocks/on n=63  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s6: **DONE** (2026-12-05 06:28:03) rearrange_blocks/on n=86  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s7: **DONE** (2026-12-05 06:38:02) rearrange_blocks/on n=95  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s8: **DONE** (2026-12-05 06:38:53) rearrange_blocks/on n=97  prog=0.00
- A40-v23-rearr_pw_h100_wa20-avg10-rearr-s9: **DONE** (2026-12-05 06:48:21) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-smoke: **PASS** (2026-12-05 06:36:04) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s0: **DONE** (2026-12-05 07:13:03) rearrange_blocks/on n=29  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s1: **DONE** (2026-12-05 07:14:50) rearrange_blocks/on n=32  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s2: **DONE** (2026-12-05 07:16:49) rearrange_blocks/on n=33  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s3: **DONE** (2026-12-05 07:37:25) rearrange_blocks/on n=56  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s4: **DONE** (2026-12-05 07:47:47) rearrange_blocks/on n=67  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s5: **DONE** (2026-12-05 07:54:54) rearrange_blocks/on n=74  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s6: **DONE** (2026-12-05 07:52:43) rearrange_blocks/on n=72  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s7: **DONE** (2026-12-05 08:14:22) rearrange_blocks/on n=91  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s8: **DONE** (2026-12-05 08:25:40) rearrange_blocks/on n=99  prog=0.00
- A40-v23-rearr_pw_h100_wa21-e30-rearr-s9: **DONE** (2026-12-05 08:28:23) rearrange_blocks/on n=100  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-smoke: **PASS** (2026-12-05 18:29:00) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0: **DONE** (2026-12-05 19:07:54) rearrange_blocks/on n=19  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1: **DONE** (2026-12-05 19:09:21) rearrange_blocks/on n=20  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2: **DONE** (2026-12-05 19:42:00) rearrange_blocks/on n=38  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3: **DONE** (2026-12-05 19:47:56) rearrange_blocks/on n=40  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4: **DONE** (2026-12-05 20:17:56) rearrange_blocks/on n=82  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5: **DONE** (2026-12-05 20:28:06) rearrange_blocks/on n=95  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6: **DONE** (2026-12-05 20:23:47) rearrange_blocks/on n=90  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7: **DONE** (2026-12-05 20:25:41) rearrange_blocks/on n=93  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8: **DONE** (2026-12-05 20:32:50) rearrange_blocks/on n=99  prog=0.00
- A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9: **DONE** (2026-12-05 20:35:01) rearrange_blocks/on n=100  prog=0.00
- A40-fetch-rearr_pw_h100_wa22-e30: **PASS** (2026-12-05 21:06:22) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rearr_pw_h100_wa22-e30.md
- A40-v23-rearr_pw_h100_wa22-e30-smoke: **PASS** (2026-12-05 21:13:54) rearrange_blocks/on n=1  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s0: **DONE** (2026-12-05 21:58:45) rearrange_blocks/on n=15  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s1: **DONE** (2026-12-05 22:14:33) rearrange_blocks/on n=23  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s2: **DONE** (2026-12-05 22:38:39) rearrange_blocks/on n=34  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s3: **DONE** (2026-12-05 22:59:18) rearrange_blocks/on n=46  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s4: **DONE** (2026-12-05 23:27:26) rearrange_blocks/on n=71  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s5: **DONE** (2026-12-05 23:49:58) rearrange_blocks/on n=92  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s6: **DONE** (2026-12-05 23:44:29) rearrange_blocks/on n=88  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s7: **DONE** (2026-12-05 23:50:46) rearrange_blocks/on n=93  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s8: **DONE** (2026-12-05 23:48:46) rearrange_blocks/on n=91  prog=0.00
- A40-v23-rearr_pw_h100_wa22-e30-rearr-s9: **DONE** (2026-12-06 00:18:25) rearrange_blocks/on n=100  prog=0.00
- A40-fetch-rearr_pw_h100_wa22-avg10: **PASS** (2026-12-05 21:17:55) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rearr_pw_h100_wa22-avg10.md
- A40-v23-rearr_pw_h100_wa22-avg10-smoke: **PASS** (2026-12-05 23:47:26) rearrange_blocks/on n=1  prog=0.00
- A40-fetch-joint4-e30: **PASS** (2026-12-05 03:10:11) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-joint4-e30.md
- A40-v23-joint4-e30-smoke: **PASS** (2026-12-05 08:01:12) swap_T/on n=1  prog=0.00
- A40-v23-joint4-e30-swapT-s0: **DONE** (2026-12-05 08:36:43) swap_T/on n=19  prog=0.00
- A40-v23-joint4-e30-swapT-s1: **DONE** (2026-12-05 08:45:36) swap_T/on n=30  prog=0.00
- A40-v23-joint4-e30-swapT-s2: **DONE** (2026-12-05 09:00:07) swap_T/on n=49  prog=0.00
- A40-v23-joint4-e30-swapT-s3: **DONE** (2026-12-05 09:00:21) swap_T/on n=50  prog=0.00
- A40-v23-joint4-e30-swapT-s4: **DONE** (2026-12-05 09:15:28) swap_T/on n=66  prog=0.00
- A40-v23-joint4-e30-swapT-s5: **DONE** (2026-12-05 09:18:59) swap_T/on n=70  prog=0.00
- A40-v23-joint4-e30-swapT-s6: **DONE** (2026-12-05 09:34:40) swap_T/on n=89  prog=0.00
- A40-v23-joint4-e30-swapT-s7: **DONE** (2026-12-05 09:32:57) swap_T/on n=86  prog=0.00
- A40-v23-joint4-e30-swapT-s8: **DONE** (2026-12-05 09:51:05) swap_T/on n=99  prog=0.00
- A40-v23-joint4-e30-swapT-s9: **DONE** (2026-12-05 09:52:05) swap_T/on n=100  prog=0.00
- A40-v23-joint4-e30-rearr-s0: **DONE** (2026-12-05 10:07:29) rearrange_blocks/on n=18  prog=0.00
- A40-v23-joint4-e30-rearr-s1: **DONE** (2026-12-05 10:35:07) rearrange_blocks/on n=48  prog=0.00
- A40-v23-joint4-e30-rearr-s2: **DONE** (2026-12-05 10:35:27) rearrange_blocks/on n=49  prog=0.00
- A40-v23-joint4-e30-rearr-s3: **DONE** (2026-12-05 10:34:11) rearrange_blocks/on n=46  prog=0.00
- A40-v23-joint4-e30-rearr-s4: **DONE** (2026-12-05 10:44:07) rearrange_blocks/on n=58  prog=0.00
- A40-v23-joint4-e30-rearr-s5: **DONE** (2026-12-05 10:59:33) rearrange_blocks/on n=79  prog=0.00
- A40-v23-joint4-e30-rearr-s6: **DONE** (2026-12-05 11:11:00) rearrange_blocks/on n=92  prog=0.00
- A40-v23-joint4-e30-rearr-s7: **DONE** (2026-12-05 11:13:37) rearrange_blocks/on n=95  prog=0.00
- A40-v23-joint4-e30-rearr-s8: **DONE** (2026-12-05 11:18:12) rearrange_blocks/on n=98  prog=0.00
- A40-v23-joint4-e30-rearr-s9: **DONE** (2026-12-05 11:22:18) rearrange_blocks/on n=100  prog=0.00
- A40-v23-joint4-e30-put-s0: **DONE** (2026-12-05 11:27:30) put_back_block/on n=25 lifted=25 centre=25 pressed=25 stage1=25 regrasp=25 returned=25 success=25 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s0.md
- A40-v23-joint4-e30-put-s1: **DONE** (2026-12-05 11:34:52) put_back_block/on n=38 lifted=38 centre=38 pressed=38 stage1=38 regrasp=38 returned=38 success=38 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s1.md
- A40-v23-joint4-e30-put-s2: **DONE** (2026-12-05 11:45:45) put_back_block/on n=57 lifted=57 centre=57 pressed=57 stage1=57 regrasp=57 returned=57 success=57 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s2.md
- A40-v23-joint4-e30-put-s3: **DONE** (2026-12-05 11:49:34) put_back_block/on n=63 lifted=63 centre=63 pressed=63 stage1=63 regrasp=63 returned=63 success=63 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s3.md
- A40-v23-joint4-e30-put-s4: **DONE** (2026-12-05 11:52:46) put_back_block/on n=69 lifted=69 centre=69 pressed=69 stage1=69 regrasp=69 returned=69 success=69 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s4.md
- A40-v23-joint4-e30-put-s5: **DONE** (2026-12-05 11:57:24) put_back_block/on n=76 lifted=76 centre=76 pressed=76 stage1=76 regrasp=76 returned=76 success=76 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s5.md
- A40-v23-joint4-e30-put-s6: **DONE** (2026-12-05 12:02:38) put_back_block/on n=84 lifted=84 centre=84 pressed=84 stage1=84 regrasp=84 returned=84 success=84 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s6.md
- A40-v23-joint4-e30-put-s7: **DONE** (2026-12-05 12:09:36) put_back_block/on n=91 lifted=91 centre=91 pressed=91 stage1=91 regrasp=91 returned=91 success=91 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s7.md
- A40-v23-joint4-e30-put-s8: **DONE** (2026-12-05 12:19:27) put_back_block/on n=98 lifted=98 centre=98 pressed=98 stage1=98 regrasp=98 returned=98 success=98 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s8.md
- A40-v23-joint4-e30-put-s9: **DONE** (2026-12-05 12:23:23) put_back_block/on n=100 lifted=100 centre=100 pressed=100 stage1=100 regrasp=100 returned=100 success=100 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-put-s9.md
- A40-v23-joint4-e30-swap-s0: **DONE** (2026-12-05 12:43:07) swap_blocks/on n=40 lifted=40 s1=40 s2=40 s3=40 pressed=40 success=40 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s0.md
- A40-v23-joint4-e30-swap-s1: **DONE** (2026-12-05 12:47:21) swap_blocks/on n=45 lifted=45 s1=45 s2=45 s3=45 pressed=45 success=45 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s1.md
- A40-v23-joint4-e30-swap-s2: **DONE** (2026-12-05 12:52:02) swap_blocks/on n=49 lifted=49 s1=49 s2=49 s3=49 pressed=49 success=49 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s2.md
- A40-v23-joint4-e30-swap-s3: **DONE** (2026-12-05 12:58:53) swap_blocks/on n=57 lifted=57 s1=57 s2=57 s3=57 pressed=57 success=57 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s3.md
- A40-v23-joint4-e30-swap-s4: **DONE** (2026-12-05 13:09:39) swap_blocks/on n=70 lifted=70 s1=70 s2=70 s3=69 pressed=70 success=69 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s4.md
- A40-v23-joint4-e30-swap-s5: **DONE** (2026-12-05 13:12:27) swap_blocks/on n=73 lifted=73 s1=73 s2=73 s3=72 pressed=73 success=72 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s5.md
- A40-v23-joint4-e30-swap-s6: **DONE** (2026-12-05 13:33:17) swap_blocks/on n=93 lifted=93 s1=93 s2=93 s3=92 pressed=93 success=92 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s6.md
- A40-v23-joint4-e30-swap-s7: **DONE** (2026-12-05 13:35:35) swap_blocks/on n=94 lifted=94 s1=94 s2=94 s3=93 pressed=94 success=93 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s7.md
- A40-v23-joint4-e30-swap-s8: **DONE** (2026-12-05 13:41:57) swap_blocks/on n=98 lifted=98 s1=98 s2=98 s3=97 pressed=98 success=97 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s8.md
- A40-v23-joint4-e30-swap-s9: **DONE** (2026-12-05 13:49:10) swap_blocks/on n=100 lifted=100 s1=100 s2=100 s3=99 pressed=100 success=99 prog=0.99
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-joint4-e30-swap-s9.md
- A40-V23-C41-verdict: **PASS** (2026-12-05 13:50:34) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-verdict.md
- A40-V23-C41-gate-r2-swapT: **ERROR** (2026-12-05 14:11:31) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-swapT.md
- A40-v23r2-joint4-e30-swapT-s0: **SKIPPED** (2026-12-05 14:12:00) 
- A40-v23r2-joint4-e30-swapT-s1: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s2: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s3: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s4: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s5: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s6: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s7: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s8: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-joint4-e30-swapT-s9: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s0: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s1: **SKIPPED** (2026-12-05 14:12:01) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s2: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s3: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s4: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s5: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s6: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s7: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s8: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-c41ref-swapT_joint3_e30-swapT-s9: **SKIPPED** (2026-12-05 14:12:02) 
- A40-V23-C41-ext-verdict-swapT: **PASS** (2026-12-05 14:12:47) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-swapT.md
- A40-V23-C41-gate-r2-rearr: **ERROR** (2026-12-05 14:11:31) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-rearr.md
- A40-v23r2-joint4-e30-rearr-s0: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-joint4-e30-rearr-s1: **SKIPPED** (2026-12-05 14:12:02) 
- A40-v23r2-joint4-e30-rearr-s2: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s3: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s4: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s5: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s6: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s7: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s8: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-joint4-e30-rearr-s9: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s0: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s1: **SKIPPED** (2026-12-05 14:12:03) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s2: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s3: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s4: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s5: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s6: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s7: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s8: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-c41ref-rearr_joint3_e30-rearr-s9: **SKIPPED** (2026-12-05 14:12:04) 
- A40-V23-C41-ext-verdict-rearr: **PASS** (2026-12-05 14:12:49) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-rearr.md
- A40-V23-C41-gate-r2-put: **ERROR** (2026-12-05 14:11:31) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-put.md
- A40-v23r2-joint4-e30-put-s0: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-joint4-e30-put-s1: **SKIPPED** (2026-12-05 14:12:04) 
- A40-v23r2-joint4-e30-put-s2: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s3: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s4: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s5: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s6: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s7: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s8: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-joint4-e30-put-s9: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s0: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s1: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s2: **SKIPPED** (2026-12-05 14:12:05) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s3: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s4: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s5: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s6: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s7: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s8: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-c41ref-rearr_joint3_e30-put-s9: **SKIPPED** (2026-12-05 14:12:06) 
- A40-V23-C41-ext-verdict-put: **PASS** (2026-12-05 14:12:50) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-put.md
- A40-V23-C41-gate-r2-swap: **ERROR** (2026-12-05 14:11:31) rc=3
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-gate-r2-swap.md
- A40-v23r2-joint4-e30-swap-s0: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-joint4-e30-swap-s1: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-joint4-e30-swap-s2: **SKIPPED** (2026-12-05 14:12:06) 
- A40-v23r2-joint4-e30-swap-s3: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s4: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s5: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s6: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s7: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s8: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-joint4-e30-swap-s9: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s0: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s1: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s2: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s3: **SKIPPED** (2026-12-05 14:12:07) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s4: **SKIPPED** (2026-12-05 14:12:08) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s5: **SKIPPED** (2026-12-05 14:12:08) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s6: **SKIPPED** (2026-12-05 14:12:08) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s7: **SKIPPED** (2026-12-05 14:12:08) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s8: **SKIPPED** (2026-12-05 14:12:08) 
- A40-v23r2-c41ref-rearr_joint3_e30-swap-s9: **SKIPPED** (2026-12-05 14:12:08) 
- A40-V23-C41-ext-verdict-swap: **PASS** (2026-12-05 14:12:53) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V23-C41-ext-verdict-swap.md
- A40-fetch-joint9-e10: **PASS** (2026-12-05 20:01:58) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-joint9-e10.md
- A40-fetch-press_g400-e5: **PASS** (2026-12-05 01:19:54) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-press_g400-e5.md
- A40-fetch-rank_joint4-e10: **PASS** (2026-12-05 18:56:52) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-rank_joint4-e10.md
- A40-c41desc-joint4-swapT-s0: **DONE** (2026-12-06 00:18:14) swap_T/on n=10  prog=0.00
- A40-c47-rank-official-fetch: **PASS** (2026-12-05 19:19:17) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-c47-rank-official-fetch.md
- A40-v23-rank_joint4-e10-smoke: **PASS** (2026-12-05 20:23:25) blocks_ranking_try/on n=1  prog=0.00
- A40-v23-rank_joint4-e10-rank-s0: **DONE** (2026-12-05 23:07:45) blocks_ranking_try/on n=38  prog=0.00
- A40-v23-rank_joint4-e10-rank-s1: **DONE** (2026-12-05 23:02:26) blocks_ranking_try/on n=37  prog=0.00
- A40-v23-rank_joint4-e10-rank-s2: **DONE** (2026-12-05 22:49:50) blocks_ranking_try/on n=36  prog=0.00
- A40-v23-rank_joint4-e10-rank-s3: **DONE** (2026-12-05 23:31:44) blocks_ranking_try/on n=40  prog=0.00
- A40-v23-press_g400-e5-smoke: **PASS** (2026-12-05 18:28:37) press_button/on n=1 pressed=1 n1_correct=1 n2_correct=1 confirmed=1 count_correct=1 success=1 prog=1.00
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-smoke.md
- A40-v23-press_g400-e5-press-s0: **DONE** (2026-12-05 19:46:33) press_button/on n=52 pressed=52 n1_correct=31 n2_correct=25 confirmed=52 count_correct=19 success=19 prog=0.54
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s0.md
- A40-v23-press_g400-e5-press-s1: **DONE** (2026-12-05 20:07:16) press_button/on n=60 pressed=60 n1_correct=36 n2_correct=29 confirmed=60 count_correct=21 success=21 prog=0.53
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s1.md
- A40-v23-press_g400-e5-press-s2: **DONE** (2026-12-05 19:58:00) press_button/on n=59 pressed=59 n1_correct=35 n2_correct=29 confirmed=59 count_correct=21 success=21 prog=0.53
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s2.md
- A40-v23-press_g400-e5-press-s3: **DONE** (2026-12-05 19:57:36) press_button/on n=58 pressed=58 n1_correct=35 n2_correct=28 confirmed=58 count_correct=21 success=21 prog=0.54
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s3.md
- A40-v23-press_g400-e5-press-s4: **DONE** (2026-12-05 19:46:08) press_button/on n=50 pressed=50 n1_correct=30 n2_correct=25 confirmed=50 count_correct=19 success=19 prog=0.55
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s4.md
- A40-v23-press_g400-e5-press-s5: **DONE** (2026-12-05 19:57:33) press_button/on n=57 pressed=57 n1_correct=34 n2_correct=27 confirmed=57 count_correct=20 success=20 prog=0.53
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s5.md
- A40-v23-press_g400-e5-press-s6: **DONE** (2026-12-05 21:33:27) press_button/on n=70 pressed=70 n1_correct=39 n2_correct=36 confirmed=70 count_correct=23 success=23 prog=0.51
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-v23-press_g400-e5-press-s6.md
- A40-fetch-ranking_v3a_s18-e30: **PASS** (2026-12-05 03:25:11) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-fetch-ranking_v3a_s18-e30.md
- A40-v22-ranking_v3a_s18-e30-smoke: **PASS** (2026-12-05 13:27:47) blocks_ranking_try/on n=1  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s0: **DONE** (2026-12-05 16:04:20) blocks_ranking_try/on n=67  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s1: **DONE** (2026-12-05 15:24:58) blocks_ranking_try/on n=48  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s2: **DONE** (2026-12-05 15:30:30) blocks_ranking_try/on n=51  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s3: **DONE** (2026-12-05 16:02:25) blocks_ranking_try/on n=65  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s4: **DONE** (2026-12-05 15:30:58) blocks_ranking_try/on n=52  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s5: **DONE** (2026-12-05 16:35:14) blocks_ranking_try/on n=77  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s6: **DONE** (2026-12-05 17:27:20) blocks_ranking_try/on n=95  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s7: **DONE** (2026-12-05 17:25:23) blocks_ranking_try/on n=94  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s8: **DONE** (2026-12-05 17:53:06) blocks_ranking_try/on n=98  prog=0.00
- A40-v22-ranking_v3a_s18-e30-rank-s9: **DONE** (2026-12-05 18:20:20) blocks_ranking_try/on n=100  prog=0.00
- A40-v22-ranking_v3a_s18-e20-rank-s7: **DONE** (2026-12-05 15:17:08) blocks_ranking_try/on n=80  prog=0.00
- A40-v22-ranking_v3a_s18-e20-rank-s8: **DONE** (2026-12-05 17:39:47) blocks_ranking_try/on n=97  prog=0.00
- A40-v22-ranking_v3a_s18-e20-rank-s9: **DONE** (2026-12-05 18:20:54) blocks_ranking_try/on n=100  prog=0.00
- A40-V22-DESC-c29: **PASS** (2026-12-05 18:21:07) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-V22-DESC-c29.md
- A40-C29-split-diag1: **PASS** (2026-12-05 19:48:18) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-C29-split-diag1.md

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-05 18:28:48 A40-v23-press_g400-e5-press-s2: started on GPU 4 (attempt 1, exec pid 519948)
[pool] 2026-12-05 18:28:48 A40-v23-press_g400-e5-press-s3: started on GPU 5 (attempt 1, exec pid 519949)
[pool] 2026-12-05 18:28:48 A40-v23-press_g400-e5-press-s4: started on GPU 6 (attempt 1, exec pid 519950)
[pool] 2026-12-05 18:28:48 A40-v23-press_g400-e5-press-s5: started on GPU 7 (attempt 1, exec pid 519951)
[pool] 2026-12-05 18:30:12 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s0: started on GPU 1 (attempt 1, exec pid 520716)
[pool] 2026-12-05 18:30:50 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s1: started on GPU 0 (attempt 1, exec pid 520837)
[pool] 2026-12-05 19:09:42 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s2: started on GPU 1 (attempt 1, exec pid 536991)
[pool] 2026-12-05 19:10:59 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s3: started on GPU 0 (attempt 1, exec pid 537741)
[pool] 2026-12-05 19:43:45 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s4: started on GPU 1 (attempt 1, exec pid 552264)
[pool] 2026-12-05 19:47:35 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s5: started on GPU 6 (attempt 1, exec pid 554945)
[pool] 2026-12-05 19:48:15 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s6: started on GPU 2 (attempt 1, exec pid 555345)
[pool] 2026-12-05 19:49:32 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s7: started on GPU 0 (attempt 1, exec pid 555997)
[pool] 2026-12-05 19:59:08 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s8: started on GPU 5 (attempt 1, exec pid 560565)
[pool] 2026-12-05 19:59:08 A40-v23-rearr_pw_h100_wa21-avg10-rearr-s9: started on GPU 7 (attempt 1, exec pid 560566)
[pool] 2026-12-05 19:59:46 A40-v23-rank_joint4-e10-smoke: started on GPU 4 (attempt 1, exec pid 560795)
[pool] 2026-12-05 20:08:52 A40-v23-press_g400-e5-press-s6: started on GPU 3 (attempt 1, exec pid 566629)
[pool] 2026-12-05 20:29:33 A40-v23-rank_joint4-e10-rank-s0: started on GPU 6 (attempt 1, exec pid 576801)
[pool] 2026-12-05 20:34:38 A40-v23-rank_joint4-e10-rank-s1: started on GPU 5 (attempt 1, exec pid 577968)
[pool] 2026-12-05 20:41:38 A40-v23-rank_joint4-e10-rank-s2: started on GPU 1 (attempt 1, exec pid 579144)
[pool] 2026-12-05 20:41:38 A40-v23-rank_joint4-e10-rank-s3: started on GPU 7 (attempt 1, exec pid 579145)
[pool] 2026-12-05 21:07:46 A40-v23-rearr_pw_h100_wa22-e30-smoke: started on GPU 0 (attempt 1, exec pid 584211)
[pool] 2026-12-05 21:15:27 A40-v23-rearr_pw_h100_wa22-e30-rearr-s0: started on GPU 0 (attempt 1, exec pid 586196)
[pool] 2026-12-05 21:35:23 A40-v23-rearr_pw_h100_wa22-e30-rearr-s1: started on GPU 3 (attempt 1, exec pid 591345)
[pool] 2026-12-05 22:00:19 A40-v23-rearr_pw_h100_wa22-e30-rearr-s2: started on GPU 0 (attempt 1, exec pid 598348)
[pool] 2026-12-05 22:16:16 A40-v23-rearr_pw_h100_wa22-e30-rearr-s3: started on GPU 3 (attempt 1, exec pid 602506)
[pool] 2026-12-05 22:40:36 A40-v23-rearr_pw_h100_wa22-e30-rearr-s4: started on GPU 0 (attempt 1, exec pid 609610)
[pool] 2026-12-05 22:51:29 A40-v23-rearr_pw_h100_wa22-e30-rearr-s5: started on GPU 1 (attempt 1, exec pid 612373)
[pool] 2026-12-05 23:01:06 A40-v23-rearr_pw_h100_wa22-e30-rearr-s6: started on GPU 3 (attempt 1, exec pid 615840)
[pool] 2026-12-05 23:04:19 A40-v23-rearr_pw_h100_wa22-e30-rearr-s7: started on GPU 5 (attempt 1, exec pid 616662)
[pool] 2026-12-05 23:09:30 A40-v23-rearr_pw_h100_wa22-e30-rearr-s8: started on GPU 6 (attempt 1, exec pid 618324)
[pool] 2026-12-05 23:33:22 A40-v23-rearr_pw_h100_wa22-e30-rearr-s9: started on GPU 7 (attempt 1, exec pid 627006)
[pool] 2026-12-05 23:40:33 A40-v23-rearr_pw_h100_wa22-avg10-smoke: started on GPU 4 (attempt 1, exec pid 629561)
[pool] 2026-12-05 23:46:24 A40-c41desc-joint4-swapT-s0: started on GPU 3 (attempt 1, exec pid 631861)
[pool] 2026-12-05 23:48:59 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s0: started on GPU 4 (attempt 1, exec pid 632772)
[pool] 2026-12-05 23:50:16 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s1: started on GPU 6 (attempt 1, exec pid 632968)
[pool] 2026-12-05 23:51:32 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s2: started on GPU 0 (attempt 1, exec pid 633755)
[pool] 2026-12-05 23:52:10 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s3: started on GPU 5 (attempt 1, exec pid 634270)
[pool] 2026-12-05 23:54:06 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s4: started on GPU 2 (attempt 1, exec pid 635367)
[pool] 2026-12-06 00:19:53 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s5: started on GPU 3 (attempt 1, exec pid 648449)
[pool] 2026-12-06 00:19:53 A40-v23-rearr_pw_h100_wa22-avg10-rearr-s6: started on GPU 7 (attempt 1, exec pid 648450)
```
## lane cpu log (last 10 lines)
```
```

disk free: 5820G
