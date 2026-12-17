# Pickaxe audit pass 7 final check (20 rounds)

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed; no Studio Play frames, no side-by-side comparison against clip 8860 or the MP4, no fake Play claim.
- **Rounds:** all 20 pass 7 rounds landed as separate commits with report.md, evidence.json and checks.log under `captures/pickaxe-audit-pass7/round-01` to `round-20`.
- **Ledger:** 20 `pickaxe pass 7` rows appended to `docs/PROOF-LEDGER.md` with actual commit hashes, all `TEST ONLY`.
- **Checks passed:** the 20 focused pass 7 tests, all 296 pickaxe tests, `test_map_pass11_round3` (now green on rebased main), proof ledger (0 PLAY FRAME, 4 PC ONLY, 394 TEST ONLY), queue check, day page check, truth check, and `git diff --check`.
- **Full suite on the final rebased tree:** 2611 tests, 41 failures outside pass 7, 5 skipped; no pass 7 test fails and no pickaxe test fails.
- **Failures outside pass 7 (all 41):**
  1. `test_every_push_posts.EveryPushPosts.test_every_push_from_this_date_forward_posts_a_heading` (named-red, pre-existing; commits without a BOARD-BUFFY heading)
  2. `test_map_pass11_round9.MapPass11Round11.test_existing_open_events_are_reused_and_still_open_the_panel` (map pass 11)
  3. `test_map_pass4_bind_shutdown.MapPass4BindShutdown.test_bind_shutdown_registers_one_callback_and_calls_flush` (map pass 4)
  4. `test_map_pass4_bind_shutdown.MapPass4BindShutdown.test_bind_shutdown_waits_for_bind_to_close_and_binds_once` (map pass 4)
  5. `test_map_pass4_round15.MapPass4Round15.test_bulk_pull_finishes_while_single_reveal_is_open` (map pass 4)
  6. `test_map_pass4_round15.MapPass4Round15.test_single_reveal_closes_bulk_summary_before_opening` (map pass 4)
  7. `test_map_pass4_round16.MapPass4Round16.test_gear_button_in_deep_well_closes_deep_well` (map pass 4)
  8. `test_map_pass4_round16.MapPass4Round16.test_k_and_gear_open_close_deep_well_and_deep_well_closes_gear` (map pass 4)
  9. `test_map_pass4_round17.MapPass4Round17.test_second_ready_during_first_fade_cancels_the_old_fade` (map pass 4)
  10. `test_map_pass4_round17.MapPass4Round17.test_two_ready_events_in_a_row_keep_the_second_toast` (map pass 4)
  11. `test_map_pass4_round20.MapPass4Round20.test_gear_panel_at_320_with_no_camera_keeps_status_above_buttons` (map pass 4)
  12. `test_map_pass4_round6.MapPass4Round6.test_overlapping_bulk_pull_holds_the_busy_lock` (map pass 4)
  13. `test_map_pass4_round6.MapPass4Round6.test_two_pulls_in_the_same_frame_charge_once` (map pass 4)
  14. `test_map_pass4_round7.MapPass4Round7.test_bulk_duplicate_refunds_reach_wallet_once_each` (map pass 4)
  15. `test_map_pass4_round7.MapPass4Round7.test_duplicate_pull_refund_shows_in_wallet_balance` (map pass 4)
  16. `test_map_pass4_round8.MapPass4Round8.test_failed_load_then_periodic_save_keeps_old_values` (map pass 4)
  17. `test_map_pass4_round8.MapPass4Round8.test_failed_load_then_player_removing_keeps_old_values` (map pass 4)
  18. `test_map_pass5_round19.MapPass5Round19.test_camera_swap_and_viewport_resize_fit_the_screen` (map pass 5)
  19. `test_map_pass5_round19.MapPass5Round19.test_no_camera_falls_back_to_320_and_all_controls_fit` (map pass 5)
  20. `test_map_pass5_round3.MapPass5Round3.test_gear_fast_taps_send_one_request_and_lock_releases` (map pass 5)
  21. `test_map_pass5_round4.MapPass5Round4.test_player_removing_runs_save_leave_and_writes_the_profile` (map pass 5)
  22. `test_map_pass5_round4.MapPass5Round4.test_repeated_bind_does_not_double_hook_and_unknown_player_is_safe` (map pass 5)
  23. `test_map_pass7_round1.MapPass7Round1.test_refused_bulk_spend_grants_no_ten_pull_and_retry_works` (map pass 7)
  24. `test_map_pass7_round1.MapPass7Round1.test_refused_single_spend_grants_no_pull_and_retry_works` (map pass 7)
  25. `test_map_pass7_round12.MapPass7Round12.test_failed_refund_is_owed_then_paid_on_the_next_roll` (map pass 7)
  26. `test_map_pass7_round12.MapPass7Round12.test_saved_owed_refund_is_retried_after_reload` (map pass 7)
  27. `test_map_pass7_round13.MapPass7Round13.test_bulk_getstate_failure_still_draws_dust_and_pity` (map pass 7)
  28. `test_map_pass7_round13.MapPass7Round13.test_bulk_getstate_success_draws_the_fresh_state` (map pass 7)
  29. `test_map_pass7_round14.MapPass7Round14.test_refused_ten_pull_applies_fresh_state` (map pass 7)
  30. `test_map_pass7_round14.MapPass7Round14.test_refused_ten_pull_survives_a_failed_refresh` (map pass 7)
  31. `test_map_pass7_round16.MapPass7Round16.test_second_lantern_use_holds_for_its_full_duration` (map pass 7)
  32. `test_map_pass8_round10.MapPass8Round10.test_camera_swap_and_resize_rebind_layout` (map pass 8)
  33. `test_map_pass8_round10.MapPass8Round10.test_width_is_clamped_to_the_viewport_with_a_margin` (map pass 8)
  34. `test_map_pass8_round20.MapPass8Round20.test_late_old_tick_does_not_overwrite_the_newest_balance` (map pass 8)
  35. `test_map_pass8_round3.MapPass8Round3.test_bulk_fallback_draws_the_new_collection_list` (map pass 8)
  36. `test_map_pass8_round4.MapPass8Round4.test_failed_refusal_refresh_retries_and_draws_fresh_state` (map pass 8)
  37. `test_map_pass8_round7.MapPass8Round7.test_no_profile_and_refused_profile_add_are_handled` (map pass 8)
  38. `test_map_pass9_round12.MapPass9Round12.test_apply_state_draws_and_hides_the_dust_chip` (map pass 9)
  39. `test_map_pass9_round2.MapPass9Round2.test_failed_refusal_refresh_retries_twice_then_draws` (map pass 9)
  40. `test_map_pass9_round6.MapPass9Round6.test_open_field_guide_hides_and_close_restores_the_carry_line` (map pass 9)
  41. `test_standing_rules.StandingRules.test_the_boards_are_not_silent` (named-red, pre-existing; BOARD-BOOFY stale)
- **Map-pass note:** 39 of the 41 failures are map-pass tests (38 from map passes 4-9 plus `test_map_pass11_round9` from map pass 11). None is caused by pickaxe pass 7; all 296 pickaxe tests pass.
- **Open Play gap:** real Studio Play swing-match frames against clip 8860 and Master's MP4 stay owed on Master's PC; no round here claims them. No Boofy read-only file, `SAVE-LOCK.md`, save or publish was touched.
