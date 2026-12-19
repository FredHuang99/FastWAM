# pool5 report 2026-12-19 21:03:21 (GPU18)

```
== pool5 2026-12-19 21:03:21 on GPU18: dispatcher pid 1533 ALIVE (last beat 2026-12-19 21:02:56); allowed GPUs [0, 1, 2, 3, 4, 5, 6, 7]; lanes ['a40', 'a40cpu']; nothing new starts after 01-05 23:59
   GPU 0:  35809/46068 MiB, 100% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 1:  36061/46068 MiB, 100% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 2:  34853/46068 MiB,   0% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 3:  35871/46068 MiB, 100% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 4:  36083/46068 MiB,  99% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 5:  35983/46068 MiB, 100% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 6:  35591/46068 MiB, 100% busy  -> BUSY, not a queue task (another user, or ours started outside the queue)
   GPU 7:    679/46068 MiB,   0% busy  -> empty
   queue5 lane processes: 
   tasks: 6205 done, 4 running, 794 pending, 255 on hold

RUNNING
  A40-fetch-obs_s1600_s18-e10 shell       GPU None  attempt 1  since 12-15 20:40  [pool]    last write 1 min ago
  A40-fetch-joint9g_s17-e5 shell       GPU None  attempt 1  since 12-16 07:50  [pool]    last write 1 min ago
  A40-HF-autoprune-loop5 shell       GPU None  attempt 1  since 12-17 01:22  [pool]    last write 2 min ago
  A40-fetch-robomme16_y0-e48000 shell       GPU None  attempt 1  since 12-19 05:35  [pool]    last write 1 min ago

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
  A40-o18-obs_s1600_s18-e10-s0 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s1 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s2 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s3 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s4 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s5 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s6 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s7 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s8 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-obs_s1600_s18-e10-s9 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-o18-describe   shell       after A40-o18-obs_s1600_s18-e10-s0, A40-o18-obs_s1600_s18-e10-s1, A40-o18-obs_s1600_s18-e10-s2, A40-o18-obs_s1600_s18-e10-s3, A40-o18-obs_s1600_s18-e10-s4, A40-o18-obs_s1600_s18-e10-s5, A40-o18-obs_s1600_s18-e10-s6, A40-o18-obs_s1600_s18-e10-s7, A40-o18-obs_s1600_s18-e10-s8, A40-o18-obs_s1600_s18-e10-s9
  A40-H12-put_back_block-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-put_back_block-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-put_back_block-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-put_back_block-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-put_back_block-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-rearrange_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-rearrange_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-rearrange_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-rearrange_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-rearrange_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-press_button-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-press_button-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-press_button-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-press_button-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-press_button-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-blocks_ranking_try-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-blocks_ranking_try-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-blocks_ranking_try-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-blocks_ranking_try-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-blocks_ranking_try-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-cover_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-cover_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-cover_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-cover_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-cover_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-battery_try-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-battery_try-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-battery_try-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-battery_try-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-battery_try-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_T-s0  closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_T-s1  closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_T-s2  closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_T-s3  closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-swap_T-s4  closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-observe_and_pickup-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-observe_and_pickup-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-observe_and_pickup-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-observe_and_pickup-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-observe_and_pickup-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-recordoff-press_button closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-recordoff-swap_T closed_loop after A40-fetch-joint9g_s17-e5
  A40-H12-describe   shell       after A40-H12-put_back_block-s0, A40-H12-put_back_block-s1, A40-H12-put_back_block-s2, A40-H12-put_back_block-s3, A40-H12-put_back_block-s4, A40-H12-swap_blocks-s0, A40-H12-swap_blocks-s1, A40-H12-swap_blocks-s2, A40-H12-swap_blocks-s3, A40-H12-swap_blocks-s4, A40-H12-rearrange_blocks-s0, A40-H12-rearrange_blocks-s1, A40-H12-rearrange_blocks-s2, A40-H12-rearrange_blocks-s3, A40-H12-rearrange_blocks-s4, A40-H12-press_button-s0, A40-H12-press_button-s1, A40-H12-press_button-s2, A40-H12-press_button-s3, A40-H12-press_button-s4, A40-H12-blocks_ranking_try-s0, A40-H12-blocks_ranking_try-s1, A40-H12-blocks_ranking_try-s2, A40-H12-blocks_ranking_try-s3, A40-H12-blocks_ranking_try-s4, A40-H12-cover_blocks-s0, A40-H12-cover_blocks-s1, A40-H12-cover_blocks-s2, A40-H12-cover_blocks-s3, A40-H12-cover_blocks-s4, A40-H12-battery_try-s0, A40-H12-battery_try-s1, A40-H12-battery_try-s2, A40-H12-battery_try-s3, A40-H12-battery_try-s4, A40-H12-swap_T-s0, A40-H12-swap_T-s1, A40-H12-swap_T-s2, A40-H12-swap_T-s3, A40-H12-swap_T-s4, A40-H12-observe_and_pickup-s0, A40-H12-observe_and_pickup-s1, A40-H12-observe_and_pickup-s2, A40-H12-observe_and_pickup-s3, A40-H12-observe_and_pickup-s4
  A40-W05-obs_s1600_s18-e10-s0 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s1 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s2 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s3 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s4 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s5 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s6 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s7 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s8 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-obs_s1600_s18-e10-s9 closed_loop after A40-fetch-obs_s1600_s18-e10
  A40-W05-joint9g_s17-e5-put_back_block-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-put_back_block-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-put_back_block-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-put_back_block-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-put_back_block-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-rearrange_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-rearrange_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-rearrange_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-rearrange_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-rearrange_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-press_button-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-press_button-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-press_button-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-press_button-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-press_button-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-blocks_ranking_try-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-blocks_ranking_try-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-blocks_ranking_try-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-blocks_ranking_try-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-blocks_ranking_try-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-cover_blocks-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-cover_blocks-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-cover_blocks-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-cover_blocks-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-cover_blocks-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-battery_try-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-battery_try-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-battery_try-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-battery_try-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-battery_try-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_T-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_T-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_T-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_T-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-swap_T-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-observe_and_pickup-s0 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-observe_and_pickup-s1 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-observe_and_pickup-s2 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-observe_and_pickup-s3 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-joint9g_s17-e5-observe_and_pickup-s4 closed_loop after A40-fetch-joint9g_s17-e5
  A40-W05-report     shell       after A40-W05-obs_s1600_s18-e10-s0, A40-W05-obs_s1600_s18-e10-s1, A40-W05-obs_s1600_s18-e10-s2, A40-W05-obs_s1600_s18-e10-s3, A40-W05-obs_s1600_s18-e10-s4, A40-W05-obs_s1600_s18-e10-s5, A40-W05-obs_s1600_s18-e10-s6, A40-W05-obs_s1600_s18-e10-s7, A40-W05-obs_s1600_s18-e10-s8, A40-W05-obs_s1600_s18-e10-s9, A40-W05-joint9g_s17-e5-put_back_block-s0, A40-W05-joint9g_s17-e5-put_back_block-s1, A40-W05-joint9g_s17-e5-put_back_block-s2, A40-W05-joint9g_s17-e5-put_back_block-s3, A40-W05-joint9g_s17-e5-put_back_block-s4, A40-W05-joint9g_s17-e5-swap_blocks-s0, A40-W05-joint9g_s17-e5-swap_blocks-s1, A40-W05-joint9g_s17-e5-swap_blocks-s2, A40-W05-joint9g_s17-e5-swap_blocks-s3, A40-W05-joint9g_s17-e5-swap_blocks-s4, A40-W05-joint9g_s17-e5-rearrange_blocks-s0, A40-W05-joint9g_s17-e5-rearrange_blocks-s1, A40-W05-joint9g_s17-e5-rearrange_blocks-s2, A40-W05-joint9g_s17-e5-rearrange_blocks-s3, A40-W05-joint9g_s17-e5-rearrange_blocks-s4, A40-W05-joint9g_s17-e5-press_button-s0, A40-W05-joint9g_s17-e5-press_button-s1, A40-W05-joint9g_s17-e5-press_button-s2, A40-W05-joint9g_s17-e5-press_button-s3, A40-W05-joint9g_s17-e5-press_button-s4, A40-W05-joint9g_s17-e5-blocks_ranking_try-s0, A40-W05-joint9g_s17-e5-blocks_ranking_try-s1, A40-W05-joint9g_s17-e5-blocks_ranking_try-s2, A40-W05-joint9g_s17-e5-blocks_ranking_try-s3, A40-W05-joint9g_s17-e5-blocks_ranking_try-s4, A40-W05-joint9g_s17-e5-cover_blocks-s0, A40-W05-joint9g_s17-e5-cover_blocks-s1, A40-W05-joint9g_s17-e5-cover_blocks-s2, A40-W05-joint9g_s17-e5-cover_blocks-s3, A40-W05-joint9g_s17-e5-cover_blocks-s4, A40-W05-joint9g_s17-e5-battery_try-s0, A40-W05-joint9g_s17-e5-battery_try-s1, A40-W05-joint9g_s17-e5-battery_try-s2, A40-W05-joint9g_s17-e5-battery_try-s3, A40-W05-joint9g_s17-e5-battery_try-s4, A40-W05-joint9g_s17-e5-swap_T-s0, A40-W05-joint9g_s17-e5-swap_T-s1, A40-W05-joint9g_s17-e5-swap_T-s2, A40-W05-joint9g_s17-e5-swap_T-s3, A40-W05-joint9g_s17-e5-swap_T-s4, A40-W05-joint9g_s17-e5-observe_and_pickup-s0, A40-W05-joint9g_s17-e5-observe_and_pickup-s1, A40-W05-joint9g_s17-e5-observe_and_pickup-s2, A40-W05-joint9g_s17-e5-observe_and_pickup-s3, A40-W05-joint9g_s17-e5-observe_and_pickup-s4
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
  A40-H25-robomme16_y0-e48000-BinFill-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-PickXtimes-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-SwingXtimes-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-StopCube-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-VideoUnmask-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-VideoUnmaskSwap-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-ButtonUnmask-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-ButtonUnmaskSwap-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-PickHighlight-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-VideoRepick-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-VideoPlaceButton-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-VideoPlaceOrder-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-MoveCube-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-InsertPeg-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-PatternLock-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-robomme16_y0-e48000-RouteStick-val shell       after A40-fetch-robomme16_y0-e48000
  A40-H25-digest-BinFill shell       after A40-H25-robomme16_y0-e48000-BinFill-val
  A40-H25-digest-PickXtimes shell       after A40-H25-robomme16_y0-e48000-PickXtimes-val
  A40-H25-digest-SwingXtimes shell       after A40-H25-robomme16_y0-e48000-SwingXtimes-val
  A40-H25-digest-StopCube shell       after A40-H25-robomme16_y0-e48000-StopCube-val
  A40-H25-digest-VideoUnmask shell       after A40-H25-robomme16_y0-e48000-VideoUnmask-val
  A40-H25-digest-VideoUnmaskSwap shell       after A40-H25-robomme16_y0-e48000-VideoUnmaskSwap-val
  A40-H25-digest-ButtonUnmask shell       after A40-H25-robomme16_y0-e48000-ButtonUnmask-val
  A40-H25-digest-ButtonUnmaskSwap shell       after A40-H25-robomme16_y0-e48000-ButtonUnmaskSwap-val
  A40-H25-digest-PickHighlight shell       after A40-H25-robomme16_y0-e48000-PickHighlight-val
  A40-H25-digest-VideoRepick shell       after A40-H25-robomme16_y0-e48000-VideoRepick-val
  A40-H25-digest-VideoPlaceButton shell       after A40-H25-robomme16_y0-e48000-VideoPlaceButton-val
  A40-H25-digest-VideoPlaceOrder shell       after A40-H25-robomme16_y0-e48000-VideoPlaceOrder-val
  A40-H25-digest-MoveCube shell       after A40-H25-robomme16_y0-e48000-MoveCube-val
  A40-H25-digest-InsertPeg shell       after A40-H25-robomme16_y0-e48000-InsertPeg-val
  A40-H25-digest-PatternLock shell       after A40-H25-robomme16_y0-e48000-PatternLock-val
  A40-H25-digest-RouteStick shell       after A40-H25-robomme16_y0-e48000-RouteStick-val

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
  12-18 15:52  A40-W05-press_g1600-e3-s9 SKIPPED       
  12-18 15:52  A40-W05-report-e3  PASS          rc=0
  12-18 15:54  A40-W05-press_g1600-e5-s7 DONE          press_button/on n=90 pressed=90 n1_correct=58 n2_correct=49 confirmed=90 count_correct=30 success=30 prog=0.53
  12-18 16:19  A40-W05-press_g1600-e5-s8 DONE          press_button/on n=97 pressed=97 n1_correct=61 n2_correct=53 confirmed=97 count_correct=32 success=32 prog=0.52
  12-18 16:34  A40-W05-press_g1600-e5-s9 DONE          press_button/on n=100 pressed=100 n1_correct=62 n2_correct=55 confirmed=100 count_correct=33 success=33 prog=0.52
  12-19 05:35  A40-H25-y0-lite-check PASS          rc=0
  12-19 05:35  A40-x8-3b-rows     PASS          rc=0
  12-19 07:06  A40-x8-3b-v1-lite  PASS          rc=0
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

## A40-fetch-obs_s1600_s18-e10 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s1600_s18-e10.log):
```
[fetch] 2026-12-19 11:06:48 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:11:49 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:16:49 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:21:50 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:26:50 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:31:51 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:36:51 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:41:52 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:46:53 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:51:53 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 11:56:54 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:01:55 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:06:55 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:11:56 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:16:56 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:21:57 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:26:58 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:31:58 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:36:59 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:42:00 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:47:00 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:52:01 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] 2026-12-19 12:57:01 waiting for exports/obs_s1600_s18_e10 on the relay
[fetch] disk before: /dev/sdb         19T   14T  4.0T  78% /workspace/FastWAM-memory2
[fetch] 2026-12-19 13:02:02 fetching obs_s1600_s18_e10 (attempt 1)
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-obs_s1600_s18-e10.log):
```

[pool] 2026-12-15 20:39:56 exec A40-fetch-obs_s1600_s18-e10 GPU None 
[pool] 2026-12-15 20:40:08 A40-fetch-obs_s1600_s18-e10: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-obs_s1600_s18-e10.log
```

## A40-fetch-joint9g_s17-e5 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9g_s17-e5.log):
```
[fetch] 2026-12-19 11:01:50 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:06:51 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:11:51 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:16:52 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:21:52 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:26:53 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:31:54 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:36:54 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:41:55 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:46:56 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:51:56 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 11:56:57 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:01:57 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:06:58 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:11:58 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:16:59 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:22:00 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:27:00 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:32:01 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:37:01 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:42:02 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:47:02 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:52:03 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 12:57:03 waiting for exports/joint9g_s17_e5 on the relay
[fetch] 2026-12-19 13:02:04 waiting for exports/joint9g_s17_e5 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-joint9g_s17-e5.log):
```

[pool] 2026-12-16 07:50:26 exec A40-fetch-joint9g_s17-e5 GPU None 
[pool] 2026-12-16 07:50:35 A40-fetch-joint9g_s17-e5: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-joint9g_s17-e5.log
```

## A40-HF-autoprune-loop5 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-HF-autoprune-loop5.log):
```
[autoprune-loop] 2026-12-19 14:54:29 next check in 60 min
[autoprune-loop] 2026-12-19 15:54:29 usage refresh + check
[autoprune-loop] 2026-12-19 15:54:37 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 64.6%
[autoprune-loop] 2026-12-19 15:55:42 next check in 60 min
[autoprune-loop] 2026-12-19 16:55:42 usage refresh + check
[autoprune-loop] 2026-12-19 16:55:50 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 64.6%
[autoprune-loop] 2026-12-19 16:56:54 next check in 60 min
[autoprune-loop] 2026-12-19 17:56:54 usage refresh + check
[autoprune-loop] 2026-12-19 17:57:02 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 64.6%
[autoprune-loop] 2026-12-19 17:58:06 next check in 60 min
[autoprune-loop] 2026-12-19 18:58:06 usage refresh + check
[autoprune-loop] 2026-12-19 18:58:15 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 66.7%
[autoprune-loop] 2026-12-19 18:59:19 next check in 60 min
[autoprune-loop] 2026-12-19 19:59:19 usage refresh + check
[autoprune-loop] 2026-12-19 19:59:30 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 73.1%
[autoprune-loop] 2026-12-19 20:00:35 next check in 60 min
[autoprune-loop] 2026-12-19 21:00:35 usage refresh + check
[autoprune-loop] 2026-12-19 21:00:46 usage refreshed; prune check
HF PRUNE AUTO: deleted []; projected 78.8%
[autoprune-loop] 2026-12-19 21:01:51 next check in 60 min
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

## A40-H25-y0-lite-check (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-H25-y0-lite-check.log):
```

[queue5] 2026-12-19 05:35:56 $ bash -c cd /workspace/FastWAM-memory2 && python3 -c "import json, os, sys; L = 'scripts/robomme/eval_roots/robomme16_lite'; p = json.load(open(L + '/IDENTITY.json'))['config']['paths']; miss = [v for v in p.values() if not os.path.exists(v)]; print('lite root', L, 'paths', p, 'missing', miss); sys.exit(1 if miss or not os.path.getsize(L + '/NORM_STATS.json') else 0)"
lite root scripts/robomme/eval_roots/robomme16_lite paths {'vae': '/workspace/FastWAM/resources/encoders/Wan2.2_VAE.pth', 't5': '/workspace/FastWAM/resources/encoders/models_t5_umt5-xxl-enc-bf16.pth', 'tokenizer': '/workspace/FastWAM/resources/tokenizer/google/umt5-xxl'} missing []
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-H25-y0-lite-check.log):
```

[pool] 2026-12-19 05:35:47 exec A40-H25-y0-lite-check GPU None 
[pool] 2026-12-19 05:35:56 A40-H25-y0-lite-check: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-H25-y0-lite-check.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-H25-y0-lite-check.md
[queue5] 2026-12-19 05:36:06 A40-H25-y0-lite-check: PASS  rc=0
```

## A40-fetch-robomme16_y0-e48000 (running, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-robomme16_y0-e48000.log):
```
[fetch] 2026-12-19 11:02:27 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:07:28 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:12:28 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:17:29 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:22:29 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:27:30 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:32:31 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:37:31 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:42:32 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:47:32 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:52:33 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 11:57:34 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:02:34 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:07:35 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:12:36 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:17:36 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:22:37 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:27:37 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:32:38 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:37:38 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:42:39 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:47:40 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:52:40 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 12:57:41 waiting for exports/robomme16_y0_e48000 on the relay
[fetch] 2026-12-19 13:02:41 waiting for exports/robomme16_y0_e48000 on the relay
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-fetch-robomme16_y0-e48000.log):
```

[pool] 2026-12-19 05:35:47 exec A40-fetch-robomme16_y0-e48000 GPU None 
[pool] 2026-12-19 05:35:56 A40-fetch-robomme16_y0-e48000: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-fetch-robomme16_y0-e48000.log
```

## A40-x8-3b-rows (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8-3b-rows.log):
```

[queue5] 2026-12-19 05:35:57 $ bash -c cd /workspace/FastWAM-memory2 && python3 -c "import json, pathlib; [pathlib.Path('outputs/fullft/ROBOMME_EP_' + l + '.json').write_text(json.dumps({'label': l, 'rows': [json.loads(x) for x in open('outputs/robomme/closed_loop/' + l + '/episodes.jsonl') if x.strip()], 'text_lines': [x.strip() for x in open('outputs/robomme/closed_loop/' + l + '/policy.log', errors='replace') if 'text for' in x][:60]})) or print(l, 'ok') for l in ('robomme_g400_arprop_e5_BinFill', 'robomme_g400_arprop_e5_PickXtimes')]"
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8-3b-rows.log):
```

[pool] 2026-12-19 05:35:47 exec A40-x8-3b-rows GPU None 
[pool] 2026-12-19 05:35:57 A40-x8-3b-rows: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8-3b-rows.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8-3b-rows.md
[queue5] 2026-12-19 05:36:06 A40-x8-3b-rows: PASS  rc=0
```

## A40-x8-3b-v1-lite (done, attempt 1, GPU None)

job log tail (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8-3b-v1-lite.log):
```

[queue5] 2026-12-19 07:06:08 $ bash -c cd /workspace/FastWAM-memory2 && python3 -c "import hashlib, json, pathlib; P = pathlib.Path('outputs/memory_v2/press/dense_robomme_v1'); f = {n: (P / n).read_bytes() for n in ('NORM_STATS.json', 'IDENTITY.json')}; d = {n: {'text': b.decode('utf-8'), 'sha256': hashlib.sha256(b).hexdigest()} for n, b in f.items()}; pathlib.Path('outputs/fullft/ROBOMME_V1_LITE.json').write_text(json.dumps(d)); print({n: v['sha256'][:16] for n, v in d.items()})"
{'NORM_STATS.json': '7577cb55b03d0536', 'IDENTITY.json': '922326844b65f379'}
```
pool log for this task (/workspace/FastWAM-memory2/outputs/memory_v2/queue5/exec/A40-x8-3b-v1-lite.log):
```

[pool] 2026-12-19 07:05:59 exec A40-x8-3b-v1-lite GPU None 
[pool] 2026-12-19 07:06:08 A40-x8-3b-v1-lite: start (attempt 1/3) on GPU None; job log /workspace/FastWAM-memory2/outputs/memory_v2/queue5/tasks/A40-x8-3b-v1-lite.log
[autopsy] /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8-3b-v1-lite.md
[queue5] 2026-12-19 07:06:18 A40-x8-3b-v1-lite: PASS  rc=0
```

## verdicts in the last 24.0 h

- A40-H25-y0-lite-check: **PASS** (2026-12-19 05:35:57) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-H25-y0-lite-check.md
- A40-x8-3b-rows: **PASS** (2026-12-19 05:35:57) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8-3b-rows.md
- A40-x8-3b-v1-lite: **PASS** (2026-12-19 07:06:09) rc=0
  autopsy: /workspace/FastWAM-memory2/outputs/memory_v2/autopsy/AUTOPSY_A40-x8-3b-v1-lite.md

## dispatcher log (pool.log, last 40 lines)
```
[queue5] 2026-12-18 14:16:11 A40-v25r2-press_g1600-e5-press-s2: SKIPPED  
[pool] 2026-12-18 14:16:11 A40-v25r2-press_g1600-e5-press-s3: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s3: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s4: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s4: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s5: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s5: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s6: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s6: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s7: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s7: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s8: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s8: SKIPPED  
[pool] 2026-12-18 14:16:12 A40-v25r2-press_g1600-e5-press-s9: skipped (requires PASS of ['A40-V25-C53-gate-r2'])
[queue5] 2026-12-18 14:16:13 A40-v25r2-press_g1600-e5-press-s9: SKIPPED  
[pool] 2026-12-18 14:21:38 A40-W05-press_g1600-e5-s5: started on GPU 0 (attempt 1, exec pid 397104)
[pool] 2026-12-18 14:21:38 A40-W05-press_g1600-e5-s6: started on GPU 3 (attempt 1, exec pid 397105)
[pool] 2026-12-18 14:40:00 A40-W05-press_g1600-e5-s7: started on GPU 6 (attempt 1, exec pid 404128)
[pool] 2026-12-18 15:04:59 A40-W05-press_g1600-e5-s8: started on GPU 2 (attempt 1, exec pid 412958)
[pool] 2026-12-18 15:19:53 A40-W05-press_g1600-e5-s9: started on GPU 4 (attempt 1, exec pid 416547)
[pool] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s0: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s0: SKIPPED  
[pool] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s1: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s1: SKIPPED  
[pool] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s2: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s2: SKIPPED  
[pool] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s3: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s3: SKIPPED  
[pool] 2026-12-18 15:52:20 A40-W05-press_g1600-e3-s4: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s4: SKIPPED  
[pool] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s5: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s5: SKIPPED  
[pool] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s6: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s6: SKIPPED  
[pool] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s7: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s7: SKIPPED  
[pool] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s8: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s8: SKIPPED  
[pool] 2026-12-18 15:52:21 A40-W05-press_g1600-e3-s9: skipped (requires PASS of ['A40-W05-gate-press_g1600-e3'])
[queue5] 2026-12-18 15:52:22 A40-W05-press_g1600-e3-s9: SKIPPED  
```
## lane cpu log (last 10 lines)
```
```

disk free: 4053G
