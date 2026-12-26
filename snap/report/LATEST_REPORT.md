# pool5 report 2026-12-27 01:07:26 (GPU18)

```
== pool5 2026-12-27 01:07:26 on GPU18: dispatcher pid 1533 ALIVE (last beat 2026-12-27 01:07:24); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:  25620/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 1:  25870/46068 MiB,  99% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 2:  25608/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 3:  26318/46068 MiB,  99% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 4:  25938/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 5:  26414/46068 MiB,  99% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 6:  39860/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 7:  26066/46068 MiB,  99% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   queue5 lane processes: 
   tasks: 6592 done, 1 running, 756 pending, 292 on hold

RUNNING
  A40-HF-autoprune-loop5 shell       GPU None  attempt 1  since 12-17 01:22  [pool]    last write 41 min ago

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
  A40-H33-robomme16_dagger-e3-BinFill-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-PickXtimes-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-SwingXtimes-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-StopCube-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-VideoUnmask-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-VideoUnmaskSwap-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-ButtonUnmask-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-ButtonUnmaskSwap-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-PickHighlight-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-VideoRepick-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-VideoPlaceButton-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-VideoPlaceOrder-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-MoveCube-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-InsertPeg-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-PatternLock-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e3-RouteStick-val-s7 shell       on hold
  A40-H33-digest-robomme16_dagger-e3 shell       on hold
  A40-H33-robomme16_dagger-e4-BinFill-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-PickXtimes-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-SwingXtimes-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-StopCube-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-VideoUnmask-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-VideoUnmaskSwap-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-ButtonUnmask-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-ButtonUnmaskSwap-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-PickHighlight-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-VideoRepick-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-VideoPlaceButton-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-VideoPlaceOrder-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-MoveCube-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-InsertPeg-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-PatternLock-val-s7 shell       on hold
  A40-H33-robomme16_dagger-e4-RouteStick-val-s7 shell       on hold
  A40-H33-digest-robomme16_dagger-e4 shell       on hold
  A40-H33-select-robomme16_dagger shell       on hold
  A40-H24-robomme16_dagger-chosen-VideoRepick-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-VideoPlaceButton-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-VideoPlaceOrder-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-MoveCube-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-InsertPeg-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-PatternLock-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-robomme16_dagger-chosen-RouteStick-test-s0 shell       no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-H24-digest-robomme16_dagger-chosen-s0 shell       after A40-H24-robomme16_dagger-chosen-VideoRepick-test-s0, A40-H24-robomme16_dagger-chosen-VideoPlaceButton-test-s0, A40-H24-robomme16_dagger-chosen-VideoPlaceOrder-test-s0, A40-H24-robomme16_dagger-chosen-MoveCube-test-s0, A40-H24-robomme16_dagger-chosen-InsertPeg-test-s0, A40-H24-robomme16_dagger-chosen-PatternLock-test-s0, A40-H24-robomme16_dagger-chosen-RouteStick-test-s0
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
  A40-B1-cf1600-x8-s0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s5 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s6 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s7 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s8 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x8-s9 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x16-a0 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x16-a1 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x16-a2 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x16-a3 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-x16-a4 closed_loop no empty allowed GPU (allowed [0, 1, 2, 3, 4, 5, 6, 7])
  A40-B1-cf1600-gate16 shell       after A40-B1-cf1600-x8-s0, A40-B1-cf1600-x8-s1, A40-B1-cf1600-x8-s2, A40-B1-cf1600-x8-s3, A40-B1-cf1600-x8-s4, A40-B1-cf1600-x8-s5, A40-B1-cf1600-x8-s6, A40-B1-cf1600-x8-s7, A40-B1-cf1600-x8-s8, A40-B1-cf1600-x8-s9, A40-B1-cf1600-x16-a0, A40-B1-cf1600-x16-a1, A40-B1-cf1600-x16-a2, A40-B1-cf1600-x16-a3, A40-B1-cf1600-x16-a4
  A40-B1-cf1600-gate-below16 shell       after A40-B1-cf1600-x8-s0, A40-B1-cf1600-x8-s1, A40-B1-cf1600-x8-s2, A40-B1-cf1600-x8-s3, A40-B1-cf1600-x8-s4, A40-B1-cf1600-x8-s5, A40-B1-cf1600-x8-s6, A40-B1-cf1600-x8-s7, A40-B1-cf1600-x8-s8, A40-B1-cf1600-x8-s9, A40-B1-cf1600-x16-a0, A40-B1-cf1600-x16-a1, A40-B1-cf1600-x16-a2, A40-B1-cf1600-x16-a3, A40-B1-cf1600-x16-a4
  A40-B1-cf1600-x16-b0 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-x16-b1 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-x16-b2 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-x16-b3 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-x16-b4 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x8-s0 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s1 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s2 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s3 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s4 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s5 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s6 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s7 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s8 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x8-s9 closed_loop after A40-B1-cf1600-gate-below16
  A40-B1-cf1600-s0-x16-s0 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s1 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s2 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s3 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s4 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s5 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s6 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s7 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s8 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-s0-x16-s9 closed_loop after A40-B1-cf1600-gate16
  A40-B1-cf1600-gate-extend shell       after A40-B1-cf1600-x8-s0, A40-B1-cf1600-x8-s1, A40-B1-cf1600-x8-s2, A40-B1-cf1600-x8-s3, A40-B1-cf1600-x8-s4, A40-B1-cf1600-x8-s5, A40-B1-cf1600-x8-s6, A40-B1-cf1600-x8-s7, A40-B1-cf1600-x8-s8, A40-B1-cf1600-x8-s9
  A40-B1-cf1600-r2-s0 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s1 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s2 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s3 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s4 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s5 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s6 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s7 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s8 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-cf1600-r2-s9 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s0 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s1 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s2 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s3 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s4 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s5 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s6 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s7 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s8 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-s1600-r2-s9 closed_loop after A40-B1-cf1600-gate-extend
  A40-B1-report      shell       after A40-B1-cf1600-x8-s0, A40-B1-cf1600-x8-s1, A40-B1-cf1600-x8-s2, A40-B1-cf1600-x8-s3, A40-B1-cf1600-x8-s4, A40-B1-cf1600-x8-s5, A40-B1-cf1600-x8-s6, A40-B1-cf1600-x8-s7, A40-B1-cf1600-x8-s8, A40-B1-cf1600-x8-s9, A40-B1-cf1600-x16-a0, A40-B1-cf1600-x16-a1, A40-B1-cf1600-x16-a2, A40-B1-cf1600-x16-a3, A40-B1-cf1600-x16-a4, A40-B1-cf1600-x16-b0, A40-B1-cf1600-x16-b1, A40-B1-cf1600-x16-b2, A40-B1-cf1600-x16-b3, A40-B1-cf1600-x16-b4, A40-B1-cf1600-s0-x8-s0, A40-B1-cf1600-s0-x8-s1, A40-B1-cf1600-s0-x8-s2, A40-B1-cf1600-s0-x8-s3, A40-B1-cf1600-s0-x8-s4, A40-B1-cf1600-s0-x8-s5, A40-B1-cf1600-s0-x8-s6, A40-B1-cf1600-s0-x8-s7, A40-B1-cf1600-s0-x8-s8, A40-B1-cf1600-s0-x8-s9, A40-B1-cf1600-s0-x16-s0, A40-B1-cf1600-s0-x16-s1, A40-B1-cf1600-s0-x16-s2, A40-B1-cf1600-s0-x16-s3, A40-B1-cf1600-s0-x16-s4, A40-B1-cf1600-s0-x16-s5, A40-B1-cf1600-s0-x16-s6, A40-B1-cf1600-s0-x16-s7, A40-B1-cf1600-s0-x16-s8, A40-B1-cf1600-s0-x16-s9, A40-B1-cf1600-r2-s0, A40-B1-cf1600-r2-s1, A40-B1-cf1600-r2-s2, A40-B1-cf1600-r2-s3, A40-B1-cf1600-r2-s4, A40-B1-cf1600-r2-s5, A40-B1-cf1600-r2-s6, A40-B1-cf1600-r2-s7, A40-B1-cf1600-r2-s8, A40-B1-cf1600-r2-s9, A40-B1-s1600-r2-s0, A40-B1-s1600-r2-s1, A40-B1-s1600-r2-s2, A40-B1-s1600-r2-s3, A40-B1-s1600-r2-s4, A40-B1-s1600-r2-s5, A40-B1-s1600-r2-s6, A40-B1-s1600-r2-s7, A40-B1-s1600-r2-s8, A40-B1-s1600-r2-s9, A40-B1-cf1600-gate16, A40-B1-cf1600-gate-below16, A40-B1-cf1600-gate-extend
  A40-pool-share-on  shell       on hold
  A40-pool-share-off shell       on hold

FAILURES SEEN (latest per task)
  A40-V21-C23-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-HF-autoprune-loop attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-fetch-ranking_drop-e30 attempt 1: exec process died without a verdict (killed / crash / container restart)  -> now pending
  A40-v20joint3-put-s0 attempt 2: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-fetch-rearr_pw_s18_rp-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_rp-e30 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_long_s18-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_long-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-V22-C27-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-fetch-rearr_pw_h100_s18-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_h100-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_h100_long_s18-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-rearr_pw_h100_long-e60 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-obs_cf800-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_joint3-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-V22-C32-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-fetch-swapT_joint3_ow-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-V22-C37-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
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
  A40-fetch-rearr_pw_long-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-rearr_pw_h100_long_s18-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-rearr_pw_h100_long-e45 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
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
  A40-V25-C51-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V25-C52-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-V25-C53-gate-r2 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-v25-robomme-gen-encode-PickXtimes attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-v25-robomme-gen-encode-BinFill attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-v25-robomme_g400_arprop-e5-PickXtimes attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-v25-robomme_g400_arprop-e5-PickXtimes-r2 attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-v25-robomme_g400_arprop-e5-BinFill attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-v25-robomme_g400_arprop-e5-BinFill-r2 attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-v25-robomme_g400_arprop-e3-PickXtimes attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-v25-robomme_g400_arprop-e3-BinFill attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-H17-gate-dev   attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-H17-gate-rule  attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E2fix-smoke-none attempt 3: rc=1: non-zero exit  -> now done PASS
  A40-E2fix-smoke-pause attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-H33-robomme16_dagger-e2-SwingXtimes-val-s7 attempt 2: rc=1: GPU out of memory  -> now done PASS
  A40-H33-robomme16_dagger-e2-StopCube-val-s7 attempt 2: rc=1: missing file  -> now done PASS
  A40-H33-robomme16_dagger-e2-VideoUnmaskSwap-val-s7 attempt 2: rc=1: missing file  -> now done PASS
  A40-H33-robomme16_dagger-e2-RouteStick-val-s7 attempt 2: rc=1: GPU out of memory  -> now done PASS
  A40-H33-robomme16_dagger-e3-BinFill-val-s7 attempt 2: rc=1: GPU out of memory  -> now pending
  A40-H24-robomme16_dagger-chosen-StopCube-test-s7 attempt 2: rc=1: GPU out of memory  -> now done PASS
  A40-E2b-clock-PickXtimes-pauseV attempt 2: rc=1: GPU out of memory  -> now done PASS
  A40-E2b-clock-PickXtimes-pauseV-r2 attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-E2b-arprop-PickXtimes-pauseV-r2 attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E2b-arprop-PickXtimes-pauseH attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E2b-arprop-PickXtimes-pauseH-r2 attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E2b-ar-PickXtimes-pauseV attempt 3: rc=1: non-zero exit  -> now done PASS
  A40-E2b-ar-PickXtimes-pauseH-r2 attempt 3: rc=1: non-zero exit  -> now done ERROR
  A40-E2b-clock-PickXtimes-fidgetV attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-E2b-clock-PickXtimes-fidgetH attempt 3: rc=1: non-zero exit  -> now done PASS
  A40-E2b-clock-PickXtimes-fidgetH-r2 attempt 2: rc=1: non-zero exit  -> now done PASS
  A40-H39b-obs_s1600_e10_s0-observe_and_pickup attempt 3: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-H39b-obs_arprop_e30_s0-observe_and_pickup attempt 3: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-H39b-joint9_e30_s0-observe_and_pickup attempt 3: 4 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-obs_s1600_s18-e10-s3 attempt 3: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-obs_s1600_s18-e10-s7 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-obs_s1600_s18-e10-s8 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-joint9g_s17-e5-observe_and_pickup-s2 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-joint9g_s17-e5-observe_and_pickup-s3 attempt 3: 3 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-W05-gate-press_g1600-e3 attempt 3: rc=3: non-zero exit  -> now done ERROR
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
  A40-fetch-swapT_joint3_ow-e10 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-swapT_joint3_ow-e20 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-obs_cf800-e5 attempt 2: exec process died without a verdict (killed / crash / container restart)  -> now done PASS
  A40-fetch-rearr_pw_s19-e30 attempt 3: stalled: nothing written for 120 min  -> now done ERROR
  A40-fetch-rearr_pw_h100_s19-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
  A40-fetch-rearr_pw_h100_s20-e30 attempt 3: exec process died without a verdict (killed / crash / container restart)  -> now done INCONCLUSIVE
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
  12-25 04:12  A40-H24-robomme16_dagger-chosen-ButtonUnmask-test-s0 PASS          rc=0
  12-25 05:12  A40-H24-robomme16_dagger-chosen-PickHighlight-test-s0 PASS          rc=0
  12-25 05:16  A40-H24-robomme16_dagger-chosen-ButtonUnmaskSwap-test-s0 PASS          rc=0
  12-25 08:33  A40-fetch-obs_cf1600-e10 PASS          rc=0
  12-26 14:04  A40-x8kit-check    PASS          rc=0
  12-26 14:14  A40-x8kit-pack     PASS          rc=0
  12-26 14:56  A40-x8kit-summary-check PASS          rc=0
  12-26 17:47  A40-x8kit2-pack-check PASS          rc=0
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

## A40-H33-robomme16_dagger-e3-BinFill-val-s7 (pending, attempt 2, GPU 5)

failures:
```
[
 {
  "attempt": 1,
  "gpu": 5,
  "time": "2026-12-23 17:02:09",
  "why": "rc=1: GPU out of memory"
 },
 {
  "attempt": 2,
  "gpu": 5,
  "time": "2026-12-23 17:34:35",
  "why": "rc=1: GPU out of memory"
 }
]
```
job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-H33-robomme16_dagger-e3-BinFill-val-s7.log):
```
[robomme-eval] 2026-12-23 17:00:35 resident client is up
[robomme-policy] no goal map from the conversion (FileNotFoundError: [Errno 2] No such file or directory: 'RECORDS.json'); T5 for every goal
[robomme-policy] /workspace/FastWAM-memory2/outputs/fullft/exports/robomme16_dagger_e3/export_e3.pt: history arprop, action dim 7, steps 10, execute 8, norm 672dd83b214d71d9, inference seed 7, noise salt 'seed7'
[robomme-policy] 2026-12-23 09:02:03 listening on 127.0.0.1:47613
[robomme-policy] 2026-12-23 09:02:05 client connected
[robomme-policy] 2026-12-23 09:02:08 BinFill episode -1: error after 0 steps (0.0 s)
[robomme-policy] SUMMARY {"task": "BinFill", "dataset": "val", "episodes": 1, "success": 0, "errors": 1, "status": {"error": 1}, "max_steps": 1300, "label": "robomme16_dagger_e3_BinFill_val_s7"}
[robomme-policy] 2026-12-23 09:02:08 close
[robomme-eval] 2026-12-23 17:02:09 CLIENT FAILURE in robomme16_dagger_e3_BinFill_val_s7 (): moved to /workspace/FastWAM-memory2/outputs/robomme/closed_loop/robomme16_dagger_e3_BinFill_val_s7_void1798016529
[robomme-eval] 2026-12-23 17:02:09 CUDA out of memory on GPU 5 (another process holds its memory): leave this GPU; the pool retries on an empty one

[queue5] 2026-12-23 17:25:46 $ bash -c cd /workspace/FastWAM-memory2 && GPU=$CUDA_VISIBLE_DEVICES MWAM_INFER_SEED=7 RUN=robomme16_dagger TAG=e3 TASK=BinFill DATASET=val ROOT=scripts/robomme/eval_roots/robomme16_lite LABEL=robomme16_dagger_e3_BinFill_val_s7 bash scripts/robomme/robomme_eval_5090.sh
[robomme-eval] 2026-12-23 17:25:47 checkout 733910c A40: GPU-sharing on/off tasks (a40cpu), both HELD un; GPU 5
[fetch] 2026-12-23 09:25:57 robomme16_dagger_e3 already here and checked
[robomme-eval] 2026-12-23 17:25:57 job {"task": "BinFill", "dataset": "val", "episodes": null, "max_steps": 1300, "label": "robomme16_dagger_e3_BinFill_val_s7"}; export /workspace/FastWAM-memory2/outputs/fullft/exports/robomme16_dagger_e3/export_e3.pt
[robomme-eval] 2026-12-23 17:25:58 resident client is up
[robomme-policy] no goal map from the conversion (FileNotFoundError: [Errno 2] No such file or directory: 'RECORDS.json'); T5 for every goal
[robomme-policy] /workspace/FastWAM-memory2/outputs/fullft/exports/robomme16_dagger_e3/export_e3.pt: history arprop, action dim 7, steps 10, execute 8, norm 672dd83b214d71d9, inference seed 7, noise salt 'seed7'
[robomme-policy] 2026-12-23 09:34:03 listening on 127.0.0.1:47613
[robomme-policy] 2026-12-23 09:34:09 client connected
[robomme-policy] 2026-12-23 09:34:23 BinFill episode -1: error after 0 steps (0.0 s)
[robomme-policy] SUMMARY {"task": "BinFill", "dataset": "val", "episodes": 1, "success": 0, "errors": 1, "status": {"error": 1}, "max_steps": 1300, "label": "robomme16_dagger_e3_BinFill_val_s7"}
[robomme-policy] 2026-12-23 09:34:23 close
[robomme-eval] 2026-12-23 17:34:35 CLIENT FAILURE in robomme16_dagger_e3_BinFill_val_s7 (): moved to /workspace/FastWAM-memory2/outputs/robomme/closed_loop/robomme16_dagger_e3_BinFill_val_s7_void1798018475
[robomme-eval] 2026-12-23 17:34:35 CUDA out of memory on GPU 5 (another process holds its memory): leave this GPU; the pool retries on an empty one
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-H33-robomme16_dagger-e3-BinFill-val-s7.log):
```

[pool] 2026-12-23 17:00:06 exec A40-H33-robomme16_dagger-e3-BinFill-val-s7 GPU 5 
[pool] 2026-12-23 17:00:17 A40-H33-robomme16_dagger-e3-BinFill-val-s7: start (attempt 1/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-H33-robomme16_dagger-e3-BinFill-val-s7.log
[pool] 2026-12-23 17:02:09 A40-H33-robomme16_dagger-e3-BinFill-val-s7: attempt 1 failed (rc=1: GPU out of memory); retry after 17:12 on any empty GPU

[pool] 2026-12-23 17:25:31 exec A40-H33-robomme16_dagger-e3-BinFill-val-s7 GPU 5 
[pool] 2026-12-23 17:25:46 A40-H33-robomme16_dagger-e3-BinFill-val-s7: start (attempt 2/3) on GPU 5; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-H33-robomme16_dagger-e3-BinFill-val-s7.log
[pool] 2026-12-23 17:34:35 A40-H33-robomme16_dagger-e3-BinFill-val-s7: attempt 2 failed (rc=1: GPU out of memory); retry after 17:44 on any empty GPU
```

## A40-HF-autoprune-loop5 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop5.log):
```
[autoprune-loop] 2026-12-26 18:11:13 next check in 60 min
[autoprune-loop] 2026-12-26 19:11:13 usage refresh + check
[autoprune-loop] 2026-12-26 19:11:26 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-26 19:13:47 next check in 60 min
[autoprune-loop] 2026-12-26 20:13:47 usage refresh + check
[autoprune-loop] 2026-12-26 20:14:01 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-26 20:16:21 next check in 60 min
[autoprune-loop] 2026-12-26 21:16:21 usage refresh + check
[autoprune-loop] 2026-12-26 21:16:35 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-26 21:18:55 next check in 60 min
[autoprune-loop] 2026-12-26 22:18:55 usage refresh + check
[autoprune-loop] 2026-12-26 22:19:08 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-26 22:21:29 next check in 60 min
[autoprune-loop] 2026-12-26 23:21:29 usage refresh + check
[autoprune-loop] 2026-12-26 23:21:41 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-26 23:24:02 next check in 60 min
[autoprune-loop] 2026-12-27 00:24:02 usage refresh + check
[autoprune-loop] 2026-12-27 00:24:15 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 81.3%
[autoprune-loop] 2026-12-27 00:26:40 next check in 60 min
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-HF-autoprune-loop5.log):
```

[pool] 2026-12-17 01:22:08 exec A40-HF-autoprune-loop5 GPU None 
[pool] 2026-12-17 01:22:17 A40-HF-autoprune-loop5: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop5.log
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

## A40-x8kit-check (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-check.log):
```
New Data Upload               : 100%|██████████|  202kB /  202kB, 3.94kB/s  

  ...TestRenderer_test_cam.png: 100%|██████████|  113kB /  113kB            

  ...tests/data/real_boxes.pkl: 100%|██████████| 1.43kB / 1.43kB            

  ...es/assets/batch_intro.png: 100%|██████████|  278kB /  278kB            

  ...s/transforms_overview.jpg: 100%|██████████|  181kB /  181kB            

  ...architecture_renderer.jpg: 100%|██████████|  135kB /  135kB            

  ...cs/notes/assets/iou3d.gif: 100%|██████████|  227kB /  227kB            

  ...s/p3d_naive_vs_coarse.png: 100%|██████████|  321kB /  321kB            

  ...notes/assets/meshrcnn.png: 100%|██████████| 1.17MB / 1.17MB            

  ...assets/p3d_vs_softras.png: 100%|██████████|  314kB /  314kB            

  [+ 8 files]                 : 100%|██████████| 8.56MB / 8.56MB            
[cache] rmb_x8_simkit_v1: uploaded in 50 s (attempt 1)
[cache] PUT DONE rmb_x8_simkit_v1 -> hhyfred/memwam-caches/rmb_x8_simkit_v1
[x8kit] 2026-12-26 06:04:00 rmb_x8_simkit_v1 on the relay (manifest present)
[x8kit] 2026-12-26 06:04:00 mode inv finished, exit code 0
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8kit-check.log):
```

[pool] 2026-12-26 13:46:28 exec A40-x8kit-check GPU None 
[pool] 2026-12-26 13:46:39 A40-x8kit-check: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-check.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-check.md
[queue5] 2026-12-26 14:04:10 A40-x8kit-check: PASS  rc=0
```

## A40-x8kit-pack (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-pack.log):
```
  ...kit/rmb_x8_kit_v1/fw.list: 100%|██████████| 21.6MB / 21.6MB            [A[A[A[A[A






  ...8_kit_v1/code.tar.part000: 100%|██████████|  174kB /  174kB            [A[A[A[A[A[A
Processing Files (4 / 5)      : 100%|█████████▉| 13.9GB / 13.9GB,  138MB/s  

New Data Upload               : 100%|██████████|  668MB /  668MB, 9.25MB/s  

  ..._x8_kit_v1/m2.tar.part000: 100%|██████████| 29.3MB / 29.3MB            

  ..._x8_kit_v1/fw.tar.part000: 100%|█████████▉| 1.83GB / 1.84GB            

  ...s_s1600_e10/export_e10.pt: 100%|██████████| 12.0GB / 12.0GB            

  ...kit/rmb_x8_kit_v1/fw.list: 100%|██████████| 21.6MB / 21.6MB            

  ...8_kit_v1/code.tar.part000: 100%|██████████|  174kB /  174kB            
[cache] rmb_x8_kit_v1: uploaded in 53 s (attempt 1)
[cache] PUT DONE rmb_x8_kit_v1 -> hhyfred/memwam-caches/rmb_x8_kit_v1
[x8kit] 2026-12-26 06:14:50 rmb_x8_kit_v1 on the relay (manifest present)
[x8kit] 2026-12-26 06:14:50 mode pack finished, exit code 0
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8kit-pack.log):
```

[pool] 2026-12-26 13:46:28 exec A40-x8kit-pack GPU None 
[pool] 2026-12-26 13:46:39 A40-x8kit-pack: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-pack.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-pack.md
[queue5] 2026-12-26 14:15:00 A40-x8kit-pack: PASS  rc=0
```

## A40-x8kit-summary-check (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-summary-check.log):
```

[queue5] 2026-12-26 14:56:36 $ bash -c bash /workspace/FastWAM-memory2/scripts/rmbench_x8/a40_x8kit.sh summary
[x8kit] 2026-12-26 06:56:36 mode summary; code 3c029df A40 x8 kit: summary mode (inventory / pack lines without uploa; disk 3.8T free
[x8kit] 2026-12-26 06:56:36 X8KIT_SUMMARY_inv.txt: 276 lines
[x8kit] 2026-12-26 06:56:36 X8KIT_SUMMARY_pack.txt: 47 lines
[x8kit] 2026-12-26 06:56:36 mode summary finished, exit code 0
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8kit-summary-check.log):
```

[pool] 2026-12-26 14:56:26 exec A40-x8kit-summary-check GPU None 
[pool] 2026-12-26 14:56:36 A40-x8kit-summary-check: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit-summary-check.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-summary-check.md
[queue5] 2026-12-26 14:56:46 A40-x8kit-summary-check: PASS  rc=0
```

## A40-x8kit2-pack-check (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit2-pack-check.log):
```





















[cache] rmb_x8_kit2_v1: uploaded in 19 s (attempt 1)
[cache] PUT DONE rmb_x8_kit2_v1 -> hhyfred/memwam-caches/rmb_x8_kit2_v1
[x8kit] 2026-12-26 09:47:27 rmb_x8_kit2_v1 on the relay (manifest present)
[x8kit] 2026-12-26 09:47:27 mode kit2 finished, exit code 0
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8kit2-pack-check.log):
```

[pool] 2026-12-26 17:46:25 exec A40-x8kit2-pack-check GPU None 
[pool] 2026-12-26 17:46:35 A40-x8kit2-pack-check: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8kit2-pack-check.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit2-pack-check.md
[queue5] 2026-12-26 17:47:37 A40-x8kit2-pack-check: PASS  rc=0
```

## verdicts in the last 24.0 h

- A40-x8kit-check: **PASS** (2026-12-26 14:04:00) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-check.md
- A40-x8kit-pack: **PASS** (2026-12-26 14:14:50) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-pack.md
- A40-x8kit-summary-check: **PASS** (2026-12-26 14:56:36) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit-summary-check.md
- A40-x8kit2-pack-check: **PASS** (2026-12-26 17:47:27) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8kit2-pack-check.md

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-24 13:50:37 A40-H24-robomme16_dagger-chosen-SwingXtimes-test-s7: started on GPU 6 (attempt 1, exec pid 1983468)
[pool] 2026-12-24 14:17:21 A40-H24-robomme16_dagger-chosen-StopCube-test-s7: started on GPU 2 (attempt 1, exec pid 1986316)
[pool] 2026-12-24 14:25:36 A40-H24-robomme16_dagger-chosen-VideoUnmask-test-s7: started on GPU 7 (attempt 1, exec pid 1986703)
[pool] 2026-12-24 14:31:05 A40-H24-robomme16_dagger-chosen-StopCube-test-s7: started on GPU 1 (attempt 2, exec pid 1989224)
[pool] 2026-12-24 14:42:44 A40-H24-robomme16_dagger-chosen-VideoUnmaskSwap-test-s7: started on GPU 7 (attempt 1, exec pid 1989685)
[pool] 2026-12-24 14:52:19 A40-H24-robomme16_dagger-chosen-ButtonUnmask-test-s7: started on GPU 1 (attempt 1, exec pid 1990127)
[pool] 2026-12-24 15:18:19 A40-H24-robomme16_dagger-chosen-ButtonUnmaskSwap-test-s7: started on GPU 1 (attempt 1, exec pid 1993037)
[pool] 2026-12-24 15:51:51 A40-H24-robomme16_dagger-chosen-PickHighlight-test-s7: started on GPU 1 (attempt 1, exec pid 1995863)
[pool] 2026-12-24 15:55:17 A40-H24-robomme16_dagger-chosen-VideoRepick-test-s7: started on GPU 3 (attempt 1, exec pid 1996192)
[pool] 2026-12-24 16:19:57 A40-H24-robomme16_dagger-chosen-VideoPlaceButton-test-s7: started on GPU 3 (attempt 1, exec pid 1998951)
[pool] 2026-12-24 16:24:44 A40-H24-robomme16_dagger-chosen-VideoPlaceOrder-test-s7: started on GPU 1 (attempt 1, exec pid 1999376)
[pool] 2026-12-24 16:52:09 A40-H24-robomme16_dagger-chosen-MoveCube-test-s7: started on GPU 3 (attempt 1, exec pid 2002142)
[pool] 2026-12-24 16:58:19 A40-H24-robomme16_dagger-chosen-InsertPeg-test-s7: started on GPU 1 (attempt 1, exec pid 2002569)
[pool] 2026-12-24 17:11:20 A40-H24-robomme16_dagger-chosen-PatternLock-test-s7: started on GPU 7 (attempt 1, exec pid 2005150)
[pool] 2026-12-24 17:25:41 A40-H24-robomme16_dagger-chosen-RouteStick-test-s7: started on GPU 7 (attempt 1, exec pid 2005743)
[pool] 2026-12-24 17:29:06 A40-H24-robomme16_dagger-chosen-BinFill-test-s42: started on GPU 6 (attempt 1, exec pid 2006049)
[pool] 2026-12-24 18:14:21 A40-H24-robomme16_dagger-chosen-PickXtimes-test-s42: started on GPU 2 (attempt 1, exec pid 2011445)
[pool] 2026-12-24 18:29:26 A40-H24-robomme16_dagger-chosen-SwingXtimes-test-s42: started on GPU 1 (attempt 1, exec pid 2011967)
[pool] 2026-12-24 18:56:53 A40-H24-robomme16_dagger-chosen-StopCube-test-s42: started on GPU 2 (attempt 1, exec pid 2014827)
[pool] 2026-12-24 19:03:04 A40-H24-robomme16_dagger-chosen-VideoUnmask-test-s42: started on GPU 6 (attempt 1, exec pid 2017391)
[pool] 2026-12-24 19:14:05 A40-H24-robomme16_dagger-chosen-VideoUnmaskSwap-test-s42: started on GPU 1 (attempt 1, exec pid 2017855)
[pool] 2026-12-24 19:20:57 A40-H24-robomme16_dagger-chosen-ButtonUnmask-test-s42: started on GPU 2 (attempt 1, exec pid 2018348)
[pool] 2026-12-24 19:36:44 A40-H24-robomme16_dagger-chosen-ButtonUnmaskSwap-test-s42: started on GPU 1 (attempt 1, exec pid 2021153)
[pool] 2026-12-24 19:40:09 A40-H24-robomme16_dagger-chosen-PickHighlight-test-s42: started on GPU 7 (attempt 1, exec pid 2021448)
[pool] 2026-12-24 19:49:04 A40-H24-robomme16_dagger-chosen-VideoRepick-test-s42: started on GPU 2 (attempt 1, exec pid 2021896)
[pool] 2026-12-24 20:15:48 A40-H24-robomme16_dagger-chosen-VideoPlaceButton-test-s42: started on GPU 3 (attempt 1, exec pid 2024953)
[pool] 2026-12-24 21:44:57 A40-H24-robomme16_dagger-chosen-VideoPlaceOrder-test-s42: started on GPU 3 (attempt 1, exec pid 2033126)
[pool] 2026-12-24 22:32:58 A40-H24-robomme16_dagger-chosen-MoveCube-test-s42: started on GPU 6 (attempt 1, exec pid 2036187)
[pool] 2026-12-24 23:13:23 A40-H24-robomme16_dagger-chosen-InsertPeg-test-s42: started on GPU 6 (attempt 1, exec pid 2041640)
[pool] 2026-12-24 23:38:47 A40-H24-robomme16_dagger-chosen-PatternLock-test-s42: started on GPU 2 (attempt 1, exec pid 2044524)
[pool] 2026-12-24 23:57:58 A40-H24-robomme16_dagger-chosen-RouteStick-test-s42: started on GPU 2 (attempt 1, exec pid 2045064)
[pool] 2026-12-25 00:17:10 A40-H24-robomme16_dagger-chosen-BinFill-test-s0: started on GPU 6 (attempt 1, exec pid 2047939)
[pool] 2026-12-25 01:26:21 A40-H24-robomme16_dagger-chosen-PickXtimes-test-s0: started on GPU 1 (attempt 1, exec pid 2053886)
[pool] 2026-12-25 02:06:01 A40-H24-robomme16_dagger-chosen-SwingXtimes-test-s0: started on GPU 1 (attempt 1, exec pid 2056998)
[pool] 2026-12-25 02:46:23 A40-H24-robomme16_dagger-chosen-StopCube-test-s0: started on GPU 1 (attempt 1, exec pid 2062516)
[pool] 2026-12-25 03:08:16 A40-H24-robomme16_dagger-chosen-VideoUnmask-test-s0: started on GPU 1 (attempt 1, exec pid 2063070)
[pool] 2026-12-25 03:25:23 A40-H24-robomme16_dagger-chosen-VideoUnmaskSwap-test-s0: started on GPU 1 (attempt 1, exec pid 2065993)
[pool] 2026-12-25 03:45:55 A40-H24-robomme16_dagger-chosen-ButtonUnmask-test-s0: started on GPU 1 (attempt 1, exec pid 2068928)
[pool] 2026-12-25 04:39:17 A40-H24-robomme16_dagger-chosen-ButtonUnmaskSwap-test-s0: started on GPU 3 (attempt 1, exec pid 2072191)
[pool] 2026-12-25 04:40:39 A40-H24-robomme16_dagger-chosen-PickHighlight-test-s0: started on GPU 2 (attempt 1, exec pid 2072351)
```
## lane cpu log (last 10 lines)
```
```

disk free: 3813G
