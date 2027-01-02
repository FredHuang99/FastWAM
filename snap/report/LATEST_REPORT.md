# pool5 report 2027-01-03 00:47:29 (GPU18)

```
== pool5 2027-01-03 00:47:29 on GPU18: dispatcher pid 1533 ALIVE (last beat 2027-01-03 00:47:29); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:  41895/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 1:  40535/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 2:  41839/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 3:  40479/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 4:  24995/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 5:  13011/46068 MiB,  14% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 6:  39247/46068 MiB,  88% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 7:  24995/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   queue5 lane processes: 
   tasks: 6692 done, 1 running, 699 pending, 292 on hold

RUNNING
  A40-HF-autoprune-loop5 shell       GPU None  attempt 1  since 12-17 01:22  [pool]    last write 52 min ago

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
  A40-B1-cf1600-gate16 attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-B1-cf1600-s0-x8-s3 attempt 3: 2 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-B1-cf1600-s0-x8-s7 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-B1-cf1600-s0-x8-s8 attempt 3: 1 episodes ended with ERROR.json (re-run retries only those)  -> now done DONE
  A40-B1-cf1600-gate-extend attempt 3: rc=3: non-zero exit  -> now done ERROR
  A40-v7-shots       attempt 3: rc=1: Python exception  -> now done ERROR

LATEST VERDICTS
  12-28 20:51  A40-v7-preview-r2-push-check PASS          rc=0
  12-28 20:51  A40-v7-pack-check  PASS          rc=0
  12-28 21:20  A40-v7-pack2-check PASS          rc=0
  12-28 22:20  A40-v7-pack3-check PASS          rc=0
  12-28 22:30  A40-v7-pack4-check PASS          rc=0
  12-30 03:03  A40-q4-pause-check PASS          rc=0
  12-30 03:05  A40-E21-press-check PASS          rc=0
  12-30 03:42  A40-q4-pause2-check PASS          rc=0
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
[autoprune-loop] 2027-01-02 17:41:27 next check in 60 min
[autoprune-loop] 2027-01-02 18:41:27 usage refresh + check
[autoprune-loop] 2027-01-02 18:41:38 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 18:43:49 next check in 60 min
[autoprune-loop] 2027-01-02 19:43:49 usage refresh + check
[autoprune-loop] 2027-01-02 19:44:02 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 19:46:17 next check in 60 min
[autoprune-loop] 2027-01-02 20:46:17 usage refresh + check
[autoprune-loop] 2027-01-02 20:46:29 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 20:48:41 next check in 60 min
[autoprune-loop] 2027-01-02 21:48:41 usage refresh + check
[autoprune-loop] 2027-01-02 21:48:52 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 21:51:04 next check in 60 min
[autoprune-loop] 2027-01-02 22:51:04 usage refresh + check
[autoprune-loop] 2027-01-02 22:51:15 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 22:53:28 next check in 60 min
[autoprune-loop] 2027-01-02 23:53:28 usage refresh + check
[autoprune-loop] 2027-01-02 23:53:40 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 80.1%
[autoprune-loop] 2027-01-02 23:55:52 next check in 60 min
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

## dispatcher log (pool.log, last 40 lines)
```
[pool] 2026-12-27 09:28:59 A40-B1-cf1600-s0-x8-s6: started on GPU 5 (attempt 1, exec pid 2383017)
[pool] 2026-12-27 09:28:59 A40-B1-cf1600-s0-x16-s0: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s0: SKIPPED  
[pool] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s1: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s1: SKIPPED  
[pool] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s2: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s2: SKIPPED  
[pool] 2026-12-27 09:29:00 A40-B1-cf1600-s0-x16-s3: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s3: SKIPPED  
[pool] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s4: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s4: SKIPPED  
[pool] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s5: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s5: SKIPPED  
[pool] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s6: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s6: SKIPPED  
[pool] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s7: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s7: SKIPPED  
[pool] 2026-12-27 09:29:01 A40-B1-cf1600-s0-x16-s8: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:02 A40-B1-cf1600-s0-x16-s8: SKIPPED  
[pool] 2026-12-27 09:29:02 A40-B1-cf1600-s0-x16-s9: skipped (requires PASS of ['A40-B1-cf1600-gate16'])
[queue5] 2026-12-27 09:29:02 A40-B1-cf1600-s0-x16-s9: SKIPPED  
[pool] 2026-12-27 09:37:59 A40-B1-cf1600-s0-x8-s7: started on GPU 3 (attempt 1, exec pid 2389249)
[pool] 2026-12-27 09:43:31 A40-B1-cf1600-s0-x8-s8: started on GPU 1 (attempt 1, exec pid 2393548)
[pool] 2026-12-27 09:48:20 A40-B1-cf1600-s0-x8-s9: started on GPU 4 (attempt 1, exec pid 2398874)
[pool] 2026-12-27 09:52:27 A40-B1-cf1600-s0-x8-s3: started on GPU 5 (attempt 2, exec pid 2400900)
[pool] 2026-12-27 10:05:27 A40-B1-cf1600-s0-x8-s3: started on GPU 1 (attempt 3, exec pid 2406098)
[pool] 2026-12-27 10:05:27 A40-B1-cf1600-s0-x8-s7: started on GPU 3 (attempt 2, exec pid 2406099)
[pool] 2026-12-27 10:11:35 A40-B1-cf1600-s0-x8-s8: started on GPU 1 (attempt 2, exec pid 2407094)
[pool] 2026-12-27 10:17:45 A40-B1-cf1600-s0-x8-s7: started on GPU 1 (attempt 3, exec pid 2407504)
[pool] 2026-12-27 10:23:55 A40-B1-cf1600-s0-x8-s8: started on GPU 1 (attempt 3, exec pid 2409816)
[pool] 2026-12-28 15:19:38 A40-v7-shots: started on GPU 0 (attempt 1, exec pid 2531175)
[pool] 2026-12-28 15:19:38 A40-v7-cap-e22-clock: started on GPU 1 (attempt 1, exec pid 2531176)
[pool] 2026-12-28 15:19:38 A40-v7-cap-e22-ledger: started on GPU 2 (attempt 1, exec pid 2531177)
[pool] 2026-12-28 15:19:38 A40-v7-cap-obs-s0: started on GPU 3 (attempt 1, exec pid 2531178)
[pool] 2026-12-28 15:19:38 A40-v7-cap-obs-s1: started on GPU 4 (attempt 1, exec pid 2531179)
[pool] 2026-12-28 15:33:13 A40-v7-shots: started on GPU 0 (attempt 2, exec pid 2536419)
[pool] 2026-12-28 15:46:07 A40-v7-shots: started on GPU 0 (attempt 3, exec pid 2538739)
[pool] 2026-12-28 16:49:57 A40-v7-shots2: started on GPU 0 (attempt 1, exec pid 2549085)
[pool] 2026-12-28 18:20:08 A40-v7-shots-r2: started on GPU 1 (attempt 1, exec pid 2558808)
[pool] 2026-12-28 18:20:08 A40-v7-cap-obs-r2: started on GPU 2 (attempt 1, exec pid 2558809)
```
## lane cpu log (last 10 lines)
```
```

disk free: 3705G
