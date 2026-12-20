# Suite Health (TEST ONLY)

One page for the health of the whole suite. Evidence only: no failing test, game value or other lane file was changed; docs, capture and one new test script only.

**TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. Mine out of scope, movement closed.**

## Run

- Command: `python3 -m unittest discover -s scripts/test` (the default discovery used by `maintain.py`).
- Full capture: `captures/map-audit-pass70/full-suite.log`; short tail: `captures/map-audit-pass70/full-suite-tail.log`.
- Total tests: 11218
- Failures: 554
- Errors: 68
- Skipped: 1592
- Failing rows in table: 622 (failures + errors); 621 unique test ids.

## Origin and recent regression

- Origin commit: 5ce298add. A clean detached worktree at that commit ran the same default discovery: Ran 11178 tests, FAILED (failures=555, errors=68, skipped=1592) (623 failure records, 622 unique test ids) (`captures/map-audit-pass70/origin-check.log`, `captures/map-audit-pass70/origin-failures.txt`).
- The final tree merged fresh origin `1eeb1d148` keeping both sides (card 78, pickaxe 114, NPC 67). Current run: Ran 11218 tests, FAILED (failures=554, errors=68, skipped=1592).
- Already at origin: 621 of 622 rows fail at the fetched origin commit `5ce298add` too, marked `at origin` (plus the 13 NPC 66 rows below that also fail at origin).
- New after merge: 1 row does not fail at origin `5ce298add`: `test_map_pass69_round16.Pass69Round16.test_round_16`. It is marked `regression` with At origin `no`. The newest BOARD heading after the merge does not name `WORLD-MAP.md`.
- Origin failures no longer failing after merge (2): `test_card_pass77_round20.T.test_closeout; test_pickaxe_pass335.PickaxePass335Audit.test_round19_board_heading_keeps_the_claim_and_older_headings`.
- The 13 old map Pass 4-9 tests are a recent regression from NPC 66 (`bc279ee0f`, `DeepWellClient.luau`): they fail at origin `5ce298add` with `attempt to index nil with 'Connect'`, and pass at `9632a7172` before NPC 66. They are marked `regression (NPC 66)` and assigned to the NPC lane, which owns the file.

## Lane rule

Lane owner is the lane of the file the failure comes from. `test_card*` -> card, `test_pickaxe*` -> pickaxe, `test_npc*` -> NPC, `test_world*` -> world, `test_movement*`/`test_move*` -> movement, `test_map*` -> map, and the remaining guards use their source file owner (for example `test_r6_audit_round18` TalkBox -> NPC, `test_hud_icons` currency chips -> card, `test_deep_gates` -> world, `test_ui_contract`/`test_save_safety`/`test_parked_items` -> suite). The 13 old map Pass 4-9 tests fail in `DeepWellClient.luau`, so they are NPC lane, not map lane.

## Failures

| Failing test | Fault | Lane | At origin | Status |
| --- | --- | --- | --- | --- |
| test_one_glyph_chip_per_currency (test_hud_icons.HudCurrencyIcons.test_one_glyph_chip_per_currency) | Expected text is missing from current source: {"Glimmer","✦ | card | yes | at origin |
| test_mica_lead_card_clears_the_spawn_board (test_play_fault_fixes.PlayFaultFixes.test_mica_lead_card_clears_the_spawn_board) | Required value missing: unexpectedly None : lead companion card offset must exist | card | yes | at origin |
| test_lead_card_is_big_and_clears_by_offset (test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset) (path='GirlCompanions.luau') | Expected source pattern is missing from the current file. | card | yes | at origin |
| test_lead_card_is_big_and_clears_by_offset (test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset) (path='GirlCompanions.luau') | Expected source pattern is missing from the current file. | card | yes | at origin |
| test_one_binding_covers_mouse_touch_f_and_gamepad (test_no_action_buttons.NoActionButtons.test_one_binding_covers_mouse_touch_f_and_gamepad) | Expected text is missing from current source: Touch | pickaxe | yes | at origin |
| test_tool_activated_is_still_the_second_trigger (test_no_action_buttons.NoActionButtons.test_tool_activated_is_still_the_second_trigger) | Expected text is missing from current source: Activated:Connect | pickaxe | yes | at origin |
| test_no_camera_shake_unless_the_player_asks (test_pickaxe_assets.SwingTest.test_no_camera_shake_unless_the_player_asks) | Expected text is missing from current source: if shakeOn(character) then | pickaxe | yes | at origin |
| test_arm_target_matches_grip_and_states_stay_on_c0 (test_pickaxe_carry_arm_follow.PickaxeCarryArmFollowTest.test_arm_target_matches_grip_and_states_stay_on_c0) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_damage_and_dig_wait_for_the_contact_callback_not_the_tap (test_pickaxe_combo.PickaxePatternTest.test_damage_and_dig_wait_for_the_contact_callback_not_the_tap) | Expected text is missing from current source: asTool.Activated:Connect | pickaxe | yes | at origin |
| test_one_click_is_one_hit_and_pattern_resets_on_pause_respawn_and_reequip (test_pickaxe_combo.PickaxePatternTest.test_one_click_is_one_hit_and_pattern_resets_on_pause_respawn_and_reequip) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_the_swing_reads_the_stage_and_records_the_contact_frame (test_pickaxe_combo.PickaxePatternTest.test_the_swing_reads_the_stage_and_records_the_contact_frame) | Expected text is missing from current source: if shakeOn(character) then\n\t\tcamShake(character) | pickaxe | yes | at origin |
| test_body_faces_the_camera_aim_before_the_swing (test_pickaxe_contact_pass337.PickaxeContactPass337Test.test_body_faces_the_camera_aim_before_the_swing) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_existing_pickaxe_rules_kept (test_pickaxe_feel_look.PickaxeFeelLook.test_existing_pickaxe_rules_kept) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_ore_node_hit_fires_impact_remote (test_pickaxe_feel_look.PickaxeFeelLook.test_ore_node_hit_fires_impact_remote) | Expected text is missing from current source: fx:FireClient(player, face, "ore", hitColour, false) | pickaxe | yes | at origin |
| test_round_01_summary_count (test_pickaxe_feel_pass111_round01.PickaxeFeelPass111Round01Test.test_round_01_summary_count) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_02_summary_split (test_pickaxe_feel_pass111_round02.PickaxeFeelPass111Round02Test.test_round_02_summary_split) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_03_labels (test_pickaxe_feel_pass111_round03.PickaxeFeelPass111Round03Test.test_round_03_labels) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_04_section_fields (test_pickaxe_feel_pass111_round04.PickaxeFeelPass111Round04Test.test_round_04_section_fields) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_05_classification (test_pickaxe_feel_pass111_round05.PickaxeFeelPass111Round05Test.test_round_05_classification) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_06_curve (test_pickaxe_feel_pass111_round06.PickaxeFeelPass111Round06Test.test_round_06_curve) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_07_grip (test_pickaxe_feel_pass111_round07.PickaxeFeelPass111Round07Test.test_round_07_grip) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_08_prints (test_pickaxe_feel_pass111_round08.PickaxeFeelPass111Round08Test.test_round_08_prints) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_09_build (test_pickaxe_feel_pass111_round09.PickaxeFeelPass111Round09Test.test_round_09_build) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_10_mine_hit (test_pickaxe_feel_pass111_round10.PickaxeFeelPass111Round10Test.test_round_10_mine_hit) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_11_mine_drag (test_pickaxe_feel_pass111_round11.PickaxeFeelPass111Round11Test.test_round_11_mine_drag) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_12_mine_reset (test_pickaxe_feel_pass111_round12.PickaxeFeelPass111Round12Test.test_round_12_mine_reset) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_13_sync (test_pickaxe_feel_pass111_round13.PickaxeFeelPass111Round13Test.test_round_13_sync) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_14_art (test_pickaxe_feel_pass111_round14.PickaxeFeelPass111Round14Test.test_round_14_art) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_15_spacing (test_pickaxe_feel_pass111_round15.PickaxeFeelPass111Round15Test.test_round_15_spacing) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_16_toast (test_pickaxe_feel_pass111_round16.PickaxeFeelPass111Round16Test.test_round_16_toast) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_17_gemkin (test_pickaxe_feel_pass111_round17.PickaxeFeelPass111Round17Test.test_round_17_gemkin) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_18_extras (test_pickaxe_feel_pass111_round18.PickaxeFeelPass111Round18Test.test_round_18_extras) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_19_links (test_pickaxe_feel_pass111_round19.PickaxeFeelPass111Round19Test.test_round_19_links) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_20_guards (test_pickaxe_feel_pass111_round20.PickaxeFeelPass111Round20Test.test_round_20_guards) | Expected text is missing from current source: OWNER-DECISIONS.md | pickaxe | yes | at origin |
| test_round_01_scope (test_pickaxe_feel_pass112_round01.PickaxeFeelPass112Round01Test.test_round_01_scope) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_02_numbering (test_pickaxe_feel_pass112_round02.PickaxeFeelPass112Round02Test.test_round_02_numbering) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_03_expected (test_pickaxe_feel_pass112_round03.PickaxeFeelPass112Round03Test.test_round_03_expected) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_04_failure (test_pickaxe_feel_pass112_round04.PickaxeFeelPass112Round04Test.test_round_04_failure) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_05_world_order (test_pickaxe_feel_pass112_round05.PickaxeFeelPass112Round05Test.test_round_05_world_order) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_06_spawn (test_pickaxe_feel_pass112_round06.PickaxeFeelPass112Round06Test.test_round_06_spawn) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_07_plaza (test_pickaxe_feel_pass112_round07.PickaxeFeelPass112Round07Test.test_round_07_plaza) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_08_bench (test_pickaxe_feel_pass112_round08.PickaxeFeelPass112Round08Test.test_round_08_bench) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_09_travel (test_pickaxe_feel_pass112_round09.PickaxeFeelPass112Round09Test.test_round_09_travel) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_10_tree (test_pickaxe_feel_pass112_round10.PickaxeFeelPass112Round10Test.test_round_10_tree) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_11_cave (test_pickaxe_feel_pass112_round11.PickaxeFeelPass112Round11Test.test_round_11_cave) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_12_death (test_pickaxe_feel_pass112_round12.PickaxeFeelPass112Round12Test.test_round_12_death) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_13_pickaxe (test_pickaxe_feel_pass112_round13.PickaxeFeelPass112Round13Test.test_round_13_pickaxe) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_14_phone (test_pickaxe_feel_pass112_round14.PickaxeFeelPass112Round14Test.test_round_14_phone) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_15_sittings (test_pickaxe_feel_pass112_round15.PickaxeFeelPass112Round15Test.test_round_15_sittings) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_16_links (test_pickaxe_feel_pass112_round16.PickaxeFeelPass112Round16Test.test_round_16_links) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_17_sources (test_pickaxe_feel_pass112_round17.PickaxeFeelPass112Round17Test.test_round_17_sources) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_18_guards (test_pickaxe_feel_pass112_round18.PickaxeFeelPass112Round18Test.test_round_18_guards) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_19_closeout (test_pickaxe_feel_pass112_round19.PickaxeFeelPass112Round19Test.test_round_19_closeout) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_20_closure (test_pickaxe_feel_pass112_round20.PickaxeFeelPass112Round20Test.test_round_20_closure) | Expected text is missing from current source: STUDIO-PLAY-PACK.md | pickaxe | yes | at origin |
| test_round_20_closeout (test_pickaxe_feel_pass113_round20.PickaxeFeelPass113Round20Test.test_round_20_closeout) | Expected text is missing from current source: PARSE-AUDIT.md | pickaxe | yes | at origin |
| test_round_09_impact_star (test_pickaxe_feel_pass54_round09.PickaxeFeelPass54Round09Test.test_round_09_impact_star) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_10_impact_dust (test_pickaxe_feel_pass54_round10.PickaxeFeelPass54Round10Test.test_round_10_impact_dust) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_09_impact_ring_pool (test_pickaxe_feel_pass55_round09.PickaxeFeelPass55Round09Test.test_round_09_impact_ring_pool) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_10_impact_ring_delay (test_pickaxe_feel_pass55_round10.PickaxeFeelPass55Round10Test.test_round_10_impact_ring_delay) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_09_impact_crack_pool (test_pickaxe_feel_pass56_round09.PickaxeFeelPass56Round09Test.test_round_09_impact_crack_pool) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass57_base.PickaxePass57Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass58_base.PickaxePass58Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass59_base.PickaxePass59Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass60_base.PickaxePass60Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass61_base.PickaxePass61Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass62_base.PickaxePass62Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass63_base.PickaxePass63Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass64_base.PickaxePass64Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass65_base.PickaxePass65Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass66_base.PickaxePass66Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass67_base.PickaxePass67Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass68_base.PickaxePass68Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass69_base.PickaxePass69Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass70_base.PickaxePass70Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass71_base.PickaxePass71Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass72_base.PickaxePass72Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass73_base.PickaxePass73Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass74_base.PickaxePass74Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pre_feel_movement_mechanics_are_unchanged (test_pickaxe_feel_pass75_base.PickaxePass75Base.test_pre_feel_movement_mechanics_are_unchanged) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_round_01_plain_order (test_pickaxe_feel_pass87_round01.PickaxeFeelPass87Round01Test.test_round_01_plain_order) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_break_order (test_pickaxe_feel_pass87_round02.PickaxeFeelPass87Round02Test.test_round_02_break_order) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_ore_order (test_pickaxe_feel_pass87_round03.PickaxeFeelPass87Round03Test.test_round_03_ore_order) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_04_break_and_ore_drop (test_pickaxe_feel_pass87_round04.PickaxeFeelPass87Round04Test.test_round_04_break_and_ore_drop) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_detect_break (test_pickaxe_feel_pass87_round05.PickaxeFeelPass87Round05Test.test_round_05_detect_break) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_infer_before_flash (test_pickaxe_feel_pass87_round06.PickaxeFeelPass87Round06Test.test_round_06_infer_before_flash) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_strong_look (test_pickaxe_feel_pass87_round07.PickaxeFeelPass87Round07Test.test_round_07_strong_look) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_break_repeat (test_pickaxe_feel_pass87_round08.PickaxeFeelPass87Round08Test.test_round_08_break_repeat) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_late_echo (test_pickaxe_feel_pass87_round09.PickaxeFeelPass87Round09Test.test_round_09_late_echo) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_trailing_echo (test_pickaxe_feel_pass87_round10.PickaxeFeelPass87Round10Test.test_round_10_trailing_echo) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_one_look_false_true (test_pickaxe_feel_pass87_round11.PickaxeFeelPass87Round11Test.test_round_11_one_look_false_true) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_break_before (test_pickaxe_feel_pass87_round12.PickaxeFeelPass87Round12Test.test_round_12_break_before) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_13_same_frame (test_pickaxe_feel_pass87_round13.PickaxeFeelPass87Round13Test.test_round_13_same_frame) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_number_order (test_pickaxe_feel_pass87_round14.PickaxeFeelPass87Round14Test.test_round_14_number_order) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_number_this_hit (test_pickaxe_feel_pass87_round15.PickaxeFeelPass87Round15Test.test_round_15_number_this_hit) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_number_fallback (test_pickaxe_feel_pass87_round16.PickaxeFeelPass87Round16Test.test_round_16_number_fallback) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_reset (test_pickaxe_feel_pass87_round17.PickaxeFeelPass87Round17Test.test_round_17_reset) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_corepop_separate (test_pickaxe_feel_pass87_round18.PickaxeFeelPass87Round18Test.test_round_18_corepop_separate) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_scope (test_pickaxe_feel_pass87_round19.PickaxeFeelPass87Round19Test.test_round_19_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_cycle (test_pickaxe_feel_pass87_round20.PickaxeFeelPass87Round20Test.test_round_20_cycle) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_stage_reader (test_pickaxe_feel_pass88_round01.PickaxeFeelPass88Round01Test.test_round_01_stage_reader) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_set_before_cues (test_pickaxe_feel_pass88_round02.PickaxeFeelPass88Round02Test.test_round_02_set_before_cues) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_crack_stage (test_pickaxe_feel_pass88_round03.PickaxeFeelPass88Round03Test.test_round_03_crack_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_ring_stage (test_pickaxe_feel_pass88_round04.PickaxeFeelPass88Round04Test.test_round_04_ring_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_dust_stage (test_pickaxe_feel_pass88_round05.PickaxeFeelPass88Round05Test.test_round_05_dust_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_weak_stage (test_pickaxe_feel_pass88_round06.PickaxeFeelPass88Round06Test.test_round_06_weak_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_shade_stage (test_pickaxe_feel_pass88_round07.PickaxeFeelPass88Round07Test.test_round_07_shade_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_sound_stage (test_pickaxe_feel_pass88_round08.PickaxeFeelPass88Round08Test.test_round_08_sound_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_per_seam_stage (test_pickaxe_feel_pass88_round09.PickaxeFeelPass88Round09Test.test_round_09_per_seam_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_two_slots (test_pickaxe_feel_pass88_round10.PickaxeFeelPass88Round10Test.test_round_10_two_slots) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_two_faces (test_pickaxe_feel_pass88_round11.PickaxeFeelPass88Round11Test.test_round_11_two_faces) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_stage_drop_clears (test_pickaxe_feel_pass88_round12.PickaxeFeelPass88Round12Test.test_round_12_stage_drop_clears) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_13_stage_zero (test_pickaxe_feel_pass88_round13.PickaxeFeelPass88Round13Test.test_round_13_stage_zero) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_leave_clear (test_pickaxe_feel_pass88_round14.PickaxeFeelPass88Round14Test.test_round_14_leave_clear) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_break_reset (test_pickaxe_feel_pass88_round15.PickaxeFeelPass88Round15Test.test_round_15_break_reset) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_clear_look (test_pickaxe_feel_pass88_round16.PickaxeFeelPass88Round16Test.test_round_16_clear_look) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_respawn (test_pickaxe_feel_pass88_round17.PickaxeFeelPass88Round17Test.test_round_17_respawn) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_sound_once (test_pickaxe_feel_pass88_round18.PickaxeFeelPass88Round18Test.test_round_18_sound_once) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_echo_quiet (test_pickaxe_feel_pass88_round19.PickaxeFeelPass88Round19Test.test_round_19_echo_quiet) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_scope (test_pickaxe_feel_pass88_round20.PickaxeFeelPass88Round20Test.test_round_20_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_owner_recycle (test_pickaxe_feel_pass89_round01.PickaxeFeelPass89Round01Test.test_round_01_owner_recycle) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_abc_a (test_pickaxe_feel_pass89_round02.PickaxeFeelPass89Round02Test.test_round_02_abc_a) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_recycle_clear (test_pickaxe_feel_pass89_round03.PickaxeFeelPass89Round03Test.test_round_03_recycle_clear) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_bad_data (test_pickaxe_feel_pass89_round04.PickaxeFeelPass89Round04Test.test_round_04_bad_data) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_jump_clamp (test_pickaxe_feel_pass89_round05.PickaxeFeelPass89Round05Test.test_round_05_jump_clamp) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_backwards (test_pickaxe_feel_pass89_round06.PickaxeFeelPass89Round06Test.test_round_06_backwards) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_break_stage (test_pickaxe_feel_pass89_round07.PickaxeFeelPass89Round07Test.test_round_07_break_stage) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_prune_rules (test_pickaxe_feel_pass89_round08.PickaxeFeelPass89Round08Test.test_round_08_prune_rules) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_prune_call (test_pickaxe_feel_pass89_round09.PickaxeFeelPass89Round09Test.test_round_09_prune_call) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_prune_drop (test_pickaxe_feel_pass89_round10.PickaxeFeelPass89Round10Test.test_round_10_prune_drop) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_last_seen_clear (test_pickaxe_feel_pass89_round11.PickaxeFeelPass89Round11Test.test_round_11_last_seen_clear) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_gone_seam (test_pickaxe_feel_pass89_round12.PickaxeFeelPass89Round12Test.test_round_12_gone_seam) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_13_watch_reset (test_pickaxe_feel_pass89_round13.PickaxeFeelPass89Round13Test.test_round_13_watch_reset) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_intact_midlook (test_pickaxe_feel_pass89_round14.PickaxeFeelPass89Round14Test.test_round_14_intact_midlook) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_two_breaks (test_pickaxe_feel_pass89_round15.PickaxeFeelPass89Round15Test.test_round_15_two_breaks) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_no_part_pile (test_pickaxe_feel_pass89_round16.PickaxeFeelPass89Round16Test.test_round_16_no_part_pile) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_sound_pool (test_pickaxe_feel_pass89_round17.PickaxeFeelPass89Round17Test.test_round_17_sound_pool) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_helpers_no_new (test_pickaxe_feel_pass89_round18.PickaxeFeelPass89Round18Test.test_round_18_helpers_no_new) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_listener_clear (test_pickaxe_feel_pass89_round19.PickaxeFeelPass89Round19Test.test_round_19_listener_clear) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_scope (test_pickaxe_feel_pass89_round20.PickaxeFeelPass89Round20Test.test_round_20_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20 (test_pickaxe_feel_pass90_round20.Pass90Round20.test_round_20) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20 (test_pickaxe_feel_pass91_round20.Pass91Round20.test_round_20) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_pool_comment (test_pickaxe_feel_pass92_round01.PickaxeFeelPass92Round01Test.test_round_01_pool_comment) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_pool_three (test_pickaxe_feel_pass92_round02.PickaxeFeelPass92Round02Test.test_round_02_pool_three) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_three_hits (test_pickaxe_feel_pass92_round03.PickaxeFeelPass92Round03Test.test_round_03_three_hits) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_four_hits (test_pickaxe_feel_pass92_round04.PickaxeFeelPass92Round04Test.test_round_04_four_hits) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_six_two_seams (test_pickaxe_feel_pass92_round05.PickaxeFeelPass92Round05Test.test_round_05_six_two_seams) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_root_rebuild (test_pickaxe_feel_pass92_round06.PickaxeFeelPass92Round06Test.test_round_06_root_rebuild) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_main_setup (test_pickaxe_feel_pass92_round07.PickaxeFeelPass92Round07Test.test_round_07_main_setup) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_round_08_one_per_click (test_pickaxe_feel_pass92_round08.PickaxeFeelPass92Round08Test.test_round_08_one_per_click) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_break_once (test_pickaxe_feel_pass92_round09.PickaxeFeelPass92Round09Test.test_round_09_break_once) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_ore_pitch (test_pickaxe_feel_pass92_round10.PickaxeFeelPass92Round10Test.test_round_10_ore_pitch) | Expected text is missing from current source: * soundStagePitch * orePitch) | pickaxe | yes | at origin |
| test_round_11_silent_miss (test_pickaxe_feel_pass92_round11.PickaxeFeelPass92Round11Test.test_round_11_silent_miss) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_stage_pitch (test_pickaxe_feel_pass92_round12.PickaxeFeelPass92Round12Test.test_round_12_stage_pitch) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_round_13_pitch_clamp (test_pickaxe_feel_pass92_round13.PickaxeFeelPass92Round13Test.test_round_13_pitch_clamp) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_recycled_pitch (test_pickaxe_feel_pass92_round14.PickaxeFeelPass92Round14Test.test_round_14_recycled_pitch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_stop_pool (test_pickaxe_feel_pass92_round15.PickaxeFeelPass92Round15Test.test_round_15_stop_pool) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_delayed_guard (test_pickaxe_feel_pass92_round16.PickaxeFeelPass92Round16Test.test_round_16_delayed_guard) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_gui_cleanup (test_pickaxe_feel_pass92_round17.PickaxeFeelPass92Round17Test.test_round_17_gui_cleanup) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_cleanup_calls (test_pickaxe_feel_pass92_round18.PickaxeFeelPass92Round18Test.test_round_18_cleanup_calls) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_ready_print (test_pickaxe_feel_pass92_round19.PickaxeFeelPass92Round19Test.test_round_19_ready_print) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_banner_silent (test_pickaxe_feel_pass92_round20.PickaxeFeelPass92Round20Test.test_round_20_banner_silent) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_carry_marker (test_pickaxe_feel_pass93_round01.PickaxeFeelPass93Round01Test.test_round_01_carry_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_juice_marker (test_pickaxe_feel_pass93_round02.PickaxeFeelPass93Round02Test.test_round_02_juice_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_target_climb (test_pickaxe_feel_pass93_round03.PickaxeFeelPass93Round03Test.test_round_03_target_climb) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_target_ride (test_pickaxe_feel_pass93_round04.PickaxeFeelPass93Round04Test.test_round_04_target_ride) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_susp_reasons (test_pickaxe_feel_pass93_round05.PickaxeFeelPass93Round05Test.test_round_05_susp_reasons) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_riding_helper (test_pickaxe_feel_pass93_round06.PickaxeFeelPass93Round06Test.test_round_06_riding_helper) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_susp_for (test_pickaxe_feel_pass93_round07.PickaxeFeelPass93Round07Test.test_round_07_susp_for) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_susp_branch (test_pickaxe_feel_pass93_round08.PickaxeFeelPass93Round08Test.test_round_08_susp_branch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_susp_attrs (test_pickaxe_feel_pass93_round09.PickaxeFeelPass93Round09Test.test_round_09_susp_attrs) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_susp_swing (test_pickaxe_feel_pass93_round10.PickaxeFeelPass93Round10Test.test_round_10_susp_swing) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_dismount (test_pickaxe_feel_pass93_round11.PickaxeFeelPass93Round11Test.test_round_11_dismount) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_susp_init (test_pickaxe_feel_pass93_round12.PickaxeFeelPass93Round12Test.test_round_12_susp_init) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_13_juice_state_watch (test_pickaxe_feel_pass93_round13.PickaxeFeelPass93Round13Test.test_round_13_juice_state_watch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_juice_ride_watch (test_pickaxe_feel_pass93_round14.PickaxeFeelPass93Round14Test.test_round_14_juice_ride_watch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_cancel_look (test_pickaxe_feel_pass93_round15.PickaxeFeelPass93Round15Test.test_round_15_cancel_look) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_juice_reason (test_pickaxe_feel_pass93_round16.PickaxeFeelPass93Round16Test.test_round_16_juice_reason) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_juice_guards (test_pickaxe_feel_pass93_round17.PickaxeFeelPass93Round17Test.test_round_17_juice_guards) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_low_fps (test_pickaxe_feel_pass93_round18.PickaxeFeelPass93Round18Test.test_round_18_low_fps) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_head_pose (test_pickaxe_feel_pass93_round19.PickaxeFeelPass93Round19Test.test_round_19_head_pose) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_scope (test_pickaxe_feel_pass93_round20.PickaxeFeelPass93Round20Test.test_round_20_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_carry_marker (test_pickaxe_feel_pass94_round01.PickaxeFeelPass94Round01Test.test_round_01_carry_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_juice_marker (test_pickaxe_feel_pass94_round02.PickaxeFeelPass94Round02Test.test_round_02_juice_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_target_ride (test_pickaxe_feel_pass94_round03.PickaxeFeelPass94Round03Test.test_round_03_target_ride) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_riding_helper (test_pickaxe_feel_pass94_round04.PickaxeFeelPass94Round04Test.test_round_04_riding_helper) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_ride_value (test_pickaxe_feel_pass94_round05.PickaxeFeelPass94Round05Test.test_round_05_ride_value) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_ride_facts (test_pickaxe_feel_pass94_round06.PickaxeFeelPass94Round06Test.test_round_06_ride_facts) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_juice_reason (test_pickaxe_feel_pass94_round07.PickaxeFeelPass94Round07Test.test_round_07_juice_reason) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_cancel_ride (test_pickaxe_feel_pass94_round08.PickaxeFeelPass94Round08Test.test_round_08_cancel_ride) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_player_ride_watch (test_pickaxe_feel_pass94_round09.PickaxeFeelPass94Round09Test.test_round_09_player_ride_watch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_char_ride_watch (test_pickaxe_feel_pass94_round10.PickaxeFeelPass94Round10Test.test_round_10_char_ride_watch) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_ride_watch_rule (test_pickaxe_feel_pass94_round11.PickaxeFeelPass94Round11Test.test_round_11_ride_watch_rule) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_respawn_refresh (test_pickaxe_feel_pass94_round12.PickaxeFeelPass94Round12Test.test_round_12_respawn_refresh) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_13_juice_respawn (test_pickaxe_feel_pass94_round13.PickaxeFeelPass94Round13Test.test_round_13_juice_respawn) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_switch_rides (test_pickaxe_feel_pass94_round14.PickaxeFeelPass94Round14Test.test_round_14_switch_rides) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_both_gone (test_pickaxe_feel_pass94_round15.PickaxeFeelPass94Round15Test.test_round_15_both_gone) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_skates_midswing (test_pickaxe_feel_pass94_round16.PickaxeFeelPass94Round16Test.test_round_16_skates_midswing) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_bike_facts (test_pickaxe_feel_pass94_round17.PickaxeFeelPass94Round17Test.test_round_17_bike_facts) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_hover_dual (test_pickaxe_feel_pass94_round18.PickaxeFeelPass94Round18Test.test_round_18_hover_dual) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_other_attrs (test_pickaxe_feel_pass94_round19.PickaxeFeelPass94Round19Test.test_round_19_other_attrs) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_scope (test_pickaxe_feel_pass94_round20.PickaxeFeelPass94Round20Test.test_round_20_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_01_carry_marker (test_pickaxe_feel_pass95_round01.PickaxeFeelPass95Round01Test.test_round_01_carry_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_02_juice_marker (test_pickaxe_feel_pass95_round02.PickaxeFeelPass95Round02Test.test_round_02_juice_marker) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_03_carry_prompt_helper (test_pickaxe_feel_pass95_round03.PickaxeFeelPass95Round03Test.test_round_03_carry_prompt_helper) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_04_juice_prompt_helper (test_pickaxe_feel_pass95_round04.PickaxeFeelPass95Round04Test.test_round_04_juice_prompt_helper) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_05_target_prompt (test_pickaxe_feel_pass95_round05.PickaxeFeelPass95Round05Test.test_round_05_target_prompt) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_06_prompt_reason (test_pickaxe_feel_pass95_round06.PickaxeFeelPass95Round06Test.test_round_06_prompt_reason) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_07_card_cancel (test_pickaxe_feel_pass95_round07.PickaxeFeelPass95Round07Test.test_round_07_card_cancel) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_08_talk_cancel (test_pickaxe_feel_pass95_round08.PickaxeFeelPass95Round08Test.test_round_08_talk_cancel) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_09_prompt_close (test_pickaxe_feel_pass95_round09.PickaxeFeelPass95Round09Test.test_round_09_prompt_close) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_10_reset_once (test_pickaxe_feel_pass95_round10.PickaxeFeelPass95Round10Test.test_round_10_reset_once) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_11_suspended_clicks (test_pickaxe_feel_pass95_round11.PickaxeFeelPass95Round11Test.test_round_11_suspended_clicks) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_12_tool_swap (test_pickaxe_feel_pass95_round12.PickaxeFeelPass95Round12Test.test_round_12_tool_swap) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_13_unequip (test_pickaxe_feel_pass95_round13.PickaxeFeelPass95Round13Test.test_round_13_unequip) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_14_rapid_pattern (test_pickaxe_feel_pass95_round14.PickaxeFeelPass95Round14Test.test_round_14_rapid_pattern) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_15_rapid_arcs (test_pickaxe_feel_pass95_round15.PickaxeFeelPass95Round15Test.test_round_15_rapid_arcs) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_16_late_hit (test_pickaxe_feel_pass95_round16.PickaxeFeelPass95Round16Test.test_round_16_late_hit) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_17_late_hit_look (test_pickaxe_feel_pass95_round17.PickaxeFeelPass95Round17Test.test_round_17_late_hit_look) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_18_late_then_click (test_pickaxe_feel_pass95_round18.PickaxeFeelPass95Round18Test.test_round_18_late_then_click) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_19_forge_guards (test_pickaxe_feel_pass95_round19.PickaxeFeelPass95Round19Test.test_round_19_forge_guards) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_round_20_scope (test_pickaxe_feel_pass95_round20.PickaxeFeelPass95Round20Test.test_round_20_scope) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_one_hit_per_click_and_contact_frame_seven_on_the_client (test_pickaxe_forge_hit.ForgeHitSourceTest.test_one_hit_per_click_and_contact_frame_seven_on_the_client) | Expected text is missing from current source: startStrike(stage) | pickaxe | yes | at origin |
| test_r6_swing_writes_right_shoulder_c0_after_the_animator (test_pickaxe_grip_swing.PickaxeGripSwingTest.test_r6_swing_writes_right_shoulder_c0_after_the_animator) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_eight_rows_in_the_order_the_clip_shows (test_pickaxe_ladder.LadderTest.test_eight_rows_in_the_order_the_clip_shows) | Actual list differs from the expected list. | pickaxe | yes | at origin |
| test_every_rung_borrows_one_of_the_five_meshes_we_own (test_pickaxe_ladder.LadderTest.test_every_rung_borrows_one_of_the_five_meshes_we_own) | Items in the first set but not the second: | pickaxe | yes | at origin |
| test_the_price_always_rises (test_pickaxe_ladder.LadderTest.test_the_price_always_rises) | IndexError: list index out of range | pickaxe | yes | at origin |
| test_the_r6_shoulder_is_the_only_visible_writer (test_pickaxe_motor_chain.PickaxeMotorChainTest.test_the_r6_shoulder_is_the_only_visible_writer) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_start_strike_rejects_infinite_aim (test_pickaxe_pass10_round08.PickaxePass10Round08Test.test_start_strike_rejects_infinite_aim) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_strike_rejects_infinite_aim (test_pickaxe_pass10_round09.PickaxePass10Round09Test.test_strike_rejects_infinite_aim) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_contact_rejects_seated_or_ragdolled (test_pickaxe_pass10_round10.PickaxePass10Round10Test.test_contact_rejects_seated_or_ragdolled) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_swing_requires_pickaxe_in_hand_before_pattern_or_arm (test_pickaxe_pass1_round02.PickaxePass1Round02Test.test_swing_requires_pickaxe_in_hand_before_pattern_or_arm) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_swing_reads_tool_cooldown_before_pattern_tap (test_pickaxe_pass1_round06.PickaxePass1Round06Test.test_swing_reads_tool_cooldown_before_pattern_tap) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_10 (test_pickaxe_pass22_round10.PickaxePass22Round10Test.test_round_10) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_12 (test_pickaxe_pass22_round12.PickaxePass22Round12Test.test_round_12) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_15 (test_pickaxe_pass22_round15.PickaxePass22Round15Test.test_round_15) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_20 (test_pickaxe_pass23_round20.PickaxePass23Round20Test.test_round_20) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_seam_ahead_guards_root (test_pickaxe_pass24_round07.PickaxePass24Round07Test.test_seam_ahead_guards_root) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_16_guard (test_pickaxe_pass25_round16.PickaxePass25Round16Test.test_round_16_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_start_strike_refuses_non_number_health (test_pickaxe_pass27_round15.PickaxePass27Round15Test.test_start_strike_refuses_non_number_health) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_16_guard (test_pickaxe_pass29_round16.PickaxePass29Round16Test.test_round_16_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_17_guard (test_pickaxe_pass29_round17.PickaxePass29Round17Test.test_round_17_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_17_guard (test_pickaxe_pass32_round17.PickaxePass32Round17Test.test_round_17_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round10_swing_clock_fires_contact_at_frame7_and_ends_at_frame20 (test_pickaxe_pass335.PickaxePass335Audit.test_round10_swing_clock_fires_contact_at_frame7_and_ends_at_frame20) | /tmp/<tmp>/spec.luau:839: attempt to index nil with 'Parent' | pickaxe | yes | at origin |
| test_round14_client_one_hit_path_and_pattern (test_pickaxe_pass335.PickaxePass335Audit.test_round14_client_one_hit_path_and_pattern) | Expected text is missing from current source: startStrike(stage) | pickaxe | yes | at origin |
| test_round_13_guard (test_pickaxe_pass33_round13.PickaxePass33Round13Test.test_round_13_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_13_on_impact_health (test_pickaxe_pass34_round13.PickaxePass34Round13Test.test_round_13_on_impact_health) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_20_on_impact_character (test_pickaxe_pass34_round20.PickaxePass34Round20Test.test_round_20_on_impact_character) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_touch_drag_does_not_swing (test_pickaxe_pass3_round14.PickaxePass3Round14Test.test_touch_drag_does_not_swing) | Expected text is missing from current source: local touchStart = nil | pickaxe | yes | at origin |
| test_round_07_guard (test_pickaxe_pass40_round07.PickaxePass40Round07Test.test_round_07_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_08_guard (test_pickaxe_pass40_round08.PickaxePass40Round08Test.test_round_08_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_19_guard (test_pickaxe_pass40_round19.PickaxePass40Round19Test.test_round_19_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_06 (test_pickaxe_pass41_round06.PickaxePass41Round06Test.test_round_06) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_01_guard (test_pickaxe_pass42_round01.PickaxePass42Round01Test.test_round_01_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_04 (test_pickaxe_pass42_round04.PickaxePass42Round04Test.test_round_04) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_06 (test_pickaxe_pass42_round06.PickaxePass42Round06Test.test_round_06) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_07 (test_pickaxe_pass42_round07.PickaxePass42Round07Test.test_round_07) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_09 (test_pickaxe_pass42_round09.PickaxePass42Round09Test.test_round_09) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_01_guard (test_pickaxe_pass43_round01.PickaxePass43Round01Test.test_round_01_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_02_guard (test_pickaxe_pass43_round02.PickaxePass43Round02Test.test_round_02_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_03_guard (test_pickaxe_pass43_round03.PickaxePass43Round03Test.test_round_03_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_03 (test_pickaxe_pass46_round03.PickaxePass45Round03Test.test_round_03) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_17 (test_pickaxe_pass48_round17.PickaxePass48Round17Test.test_round_17) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_multi_touch_guard (test_pickaxe_pass4_round12.PickaxePass4Round12Test.test_multi_touch_guard) | Expected text is missing from current source: local touchInput = nil | pickaxe | yes | at origin |
| test_contact_callback_live_guard (test_pickaxe_pass4_round13.PickaxePass4Round13Test.test_contact_callback_live_guard) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_round_07 (test_pickaxe_pass53_round07.PickaxePass53Round07Test.test_round_07) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_round_08 (test_pickaxe_pass53_round08.PickaxePass53Round08Test.test_round_08) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_11 (test_pickaxe_pass53_round11.PickaxePass53Round11Test.test_round_11) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_01 (test_pickaxe_pass54_round01.PickaxePass54Round01Test.test_round_01) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_03 (test_pickaxe_pass54_round03.PickaxePass54Round03Test.test_round_03) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_round_11 (test_pickaxe_pass54_round11.PickaxePass54Round11Test.test_round_11) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_12 (test_pickaxe_pass54_round12.PickaxePass54Round12Test.test_round_12) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_13 (test_pickaxe_pass54_round13.PickaxePass54Round13Test.test_round_13) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_01 (test_pickaxe_pass55_round01.PickaxePass55Round01Test.test_round_01) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_02 (test_pickaxe_pass55_round02.PickaxePass55Round02Test.test_round_02) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_03 (test_pickaxe_pass55_round03.PickaxePass55Round03Test.test_round_03) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_04 (test_pickaxe_pass55_round04.PickaxePass55Round04Test.test_round_04) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_05 (test_pickaxe_pass55_round05.PickaxePass55Round05Test.test_round_05) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_15 (test_pickaxe_pass56_round15.PickaxePass56Round15Test.test_round_15) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_round_16 (test_pickaxe_pass56_round16.PickaxePass56Round16Test.test_round_16) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_juice_hitpoints_uses_equipped_tier (test_pickaxe_pass5_round17.PickaxePass5Round17Test.test_juice_hitpoints_uses_equipped_tier) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_strike_refuses_seated_or_ragdolled (test_pickaxe_pass6_round03.PickaxePass6Round03Test.test_strike_refuses_seated_or_ragdolled) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_juice_impact_requires_tool (test_pickaxe_pass6_round16.PickaxePass6Round16Test.test_juice_impact_requires_tool) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_strike_resets_swing_on_new_body (test_pickaxe_pass7_round07.PickaxePass7Round07Test.test_strike_resets_swing_on_new_body) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_client_swing_refuses_bad_body (test_pickaxe_pass8_round06.PickaxePass8Round06Test.test_client_swing_refuses_bad_body) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_client_aim_falls_back (test_pickaxe_pass8_round08.PickaxePass8Round08Test.test_client_aim_falls_back) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_edge_menu_guard_on_swing (test_pickaxe_pass9_round01.PickaxePass9Round01Test.test_edge_menu_guard_on_swing) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_edge_menu_guard_on_contact (test_pickaxe_pass9_round02.PickaxePass9Round02Test.test_edge_menu_guard_on_contact) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_edge_menu_guard_on_touch_begin (test_pickaxe_pass9_round03.PickaxePass9Round03Test.test_edge_menu_guard_on_touch_begin) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_contact_rejects_nan_health (test_pickaxe_pass9_round06.PickaxePass9Round06Test.test_contact_rejects_nan_health) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_juice_impact_rejects_nan_health (test_pickaxe_pass9_round12.PickaxePass9Round12Test.test_juice_impact_rejects_nan_health) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_break_echo_dedupe_under_lag (test_pickaxe_pass9_round14.PickaxePass9Round14Test.test_break_echo_dedupe_under_lag) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_strike_aim_sanitized (test_pickaxe_pass9_round19.PickaxePass9Round19Test.test_strike_aim_sanitized) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_no_flat_cost_and_no_silly_jump (test_pickaxe_progression.LadderCurveTest.test_no_flat_cost_and_no_silly_jump) | Assertion value mismatch. | pickaxe | yes | at origin |
| test_stone_stays_250_shards_and_20_glimmer (test_pickaxe_progression.LadderCurveTest.test_stone_stays_250_shards_and_20_glimmer) | Expected line or value not found (StopIteration). | pickaxe | yes | at origin |
| test_both_strike_and_prompt_raise_need_from_tier_and_grade (test_pickaxe_progression.TierGateSourceTest.test_both_strike_and_prompt_raise_need_from_tier_and_grade) | Pinned source text differs in PhysicalMining.luau. | pickaxe | yes | at origin |
| test_rush_seams_carry_the_matching_pick_floor (test_pickaxe_progression.TierGateSourceTest.test_rush_seams_carry_the_matching_pick_floor) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_shared_and_server_changed_pairs_are_byte_identical (test_pickaxe_progression.TierGateSourceTest.test_shared_and_server_changed_pairs_are_byte_identical) | Pinned source text differs in PickaxeLadder.luau. | pickaxe | yes | at origin |
| test_the_gap_shrinks_as_the_tiers_rise_and_never_under_the_floor (test_pickaxe_retime.GapTest.test_the_gap_shrinks_as_the_tiers_rise_and_never_under_the_floor) | Assertion value mismatch. | pickaxe | yes | at origin |
| test_beta_and_map_copies_match (test_pickaxe_tier_look.PickaxeTierLookTest.test_beta_and_map_copies_match) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_each_rung_names_its_borrowed_template (test_pickaxe_tier_templates.TierTemplateTest.test_each_rung_names_its_borrowed_template) | Pinned source text differs from the current source. | pickaxe | yes | at origin |
| test_mine_tool_activated_only_swings_for_pickaxe_and_pattern_text_is_true (test_r6_audit_round3.R6Round3Audit.test_mine_tool_activated_only_swings_for_pickaxe_and_pattern_text_is_true) | Expected text is missing from current source: if tool:GetAttribute("ToolId") == "pickaxe" then | pickaxe | yes | at origin |
| test_render_step_writes_rest_c0_base_rotation_in_torso_frame (test_r6_swing_c0.R6SwingC0Test.test_render_step_writes_rest_c0_base_rotation_in_torso_frame) | Expected old source text is missing from the current file. | pickaxe | yes | at origin |
| test_pattern_clock_runs_while_swinging_and_until_reset (test_round17_audit.Round17Audit.test_pattern_clock_runs_while_swinging_and_until_reset) | Expected old source line is missing from the current file. | pickaxe | yes | at origin |
| test_next_core_cut_pays_one_grade_higher_once (test_radiant_dawn_hold.RadiantServerTest.test_next_core_cut_pays_one_grade_higher_once) | Expected old source text is missing from the current file. | map | yes | at origin |
| test_rustic_look_copy_unchanged_in_map (test_walkaround_run4.DeepHallBrazierOffLanding.test_rustic_look_copy_unchanged_in_map) | Pinned source text differs from the current source. | map | yes | at origin |
| test_bulk_pull_finishes_while_single_reveal_is_open (test_map_pass4_round15.MapPass4Round15.test_bulk_pull_finishes_while_single_reveal_is_open) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_single_reveal_closes_bulk_summary_before_opening (test_map_pass4_round15.MapPass4Round15.test_single_reveal_closes_bulk_summary_before_opening) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_second_ready_during_first_fade_cancels_the_old_fade (test_map_pass4_round17.MapPass4Round17.test_second_ready_during_first_fade_cancels_the_old_fade) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_two_ready_events_in_a_row_keep_the_second_toast (test_map_pass4_round17.MapPass4Round17.test_two_ready_events_in_a_row_keep_the_second_toast) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_camera_swap_and_viewport_resize_fit_the_screen (test_map_pass5_round19.MapPass5Round19.test_camera_swap_and_viewport_resize_fit_the_screen) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_no_camera_falls_back_to_320_and_all_controls_fit (test_map_pass5_round19.MapPass5Round19.test_no_camera_falls_back_to_320_and_all_controls_fit) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_round_16 (test_map_pass69_round16.Pass69Round16.test_round_16) | Expected text is missing from current source: WORLD-MAP.md | NPC | no | regression |
| test_bulk_getstate_failure_still_draws_dust_and_pity (test_map_pass7_round13.MapPass7Round13.test_bulk_getstate_failure_still_draws_dust_and_pity) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_bulk_getstate_success_draws_the_fresh_state (test_map_pass7_round13.MapPass7Round13.test_bulk_getstate_success_draws_the_fresh_state) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_refused_ten_pull_applies_fresh_state (test_map_pass7_round14.MapPass7Round14.test_refused_ten_pull_applies_fresh_state) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_refused_ten_pull_survives_a_failed_refresh (test_map_pass7_round14.MapPass7Round14.test_refused_ten_pull_survives_a_failed_refresh) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_late_old_tick_does_not_overwrite_the_newest_balance (test_map_pass8_round20.MapPass8Round20.test_late_old_tick_does_not_overwrite_the_newest_balance) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_failed_refusal_refresh_retries_and_draws_fresh_state (test_map_pass8_round4.MapPass8Round4.test_failed_refusal_refresh_retries_and_draws_fresh_state) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_apply_state_draws_and_hides_the_dust_chip (test_map_pass9_round12.MapPass9Round12.test_apply_state_draws_and_hides_the_dust_chip) | DeepWellClient test mock has no Connect on a signal. | NPC | yes | regression (NPC 66) |
| test_people_build_stand_idle_and_walk_in_luau (test_npc_pass1.NpcPass1Headless.test_people_build_stand_idle_and_walk_in_luau) | Spec check failed: idle must write joint C0 | NPC | yes | at origin |
| test_people_idle_is_c0_only (test_npc_pass1_round10.NpcPass1Round10.test_people_idle_is_c0_only) | Spec check failed: idle must move shoulders through C0 | NPC | yes | at origin |
| test_walker_guards_and_c0_gait (test_npc_pass1_round11.NpcPass1Round11.test_walker_guards_and_c0_gait) | Spec check failed: walker legs must swing through C0 | NPC | yes | at origin |
| test_heartbeat_player_position_pcall (test_npc_pass22_round09.NpcPass22Round09.test_heartbeat_player_position_pcall) | Spec check failed: walker still animates when a player Position read fails | NPC | yes | at origin |
| test_heartbeat_moveto_pcall (test_npc_pass22_round12.NpcPass22Round12.test_heartbeat_moveto_pcall) | Spec check failed: walker still animates when MoveTo fails | NPC | yes | at origin |
| test_second_press_close_pcall (test_npc_pass23_round10.NpcPass23Round10.test_second_press_close_pcall) | [NpcTalk] 1 people have a Talk prompt, 1 prompts made, 3 lines at most | NPC | yes | at origin |
| test_idle_root_parent_pcall (test_npc_pass23_round15.NpcPass23Round15.test_idle_root_parent_pcall) | Spec check failed: idle clock advanced after failed root Parent read | NPC | yes | at origin |
| test_stuck_teleport_cframe_pcall (test_npc_pass23_round16.NpcPass23Round16.test_stuck_teleport_cframe_pcall) | Spec check failed: stuck nudge count resets after failed teleport, got 8 | NPC | yes | at origin |
| test_heartbeat_character_pcall (test_npc_pass23_round17.NpcPass23Round17.test_heartbeat_character_pcall) | Spec check failed: walker still animates after failed player Character read | NPC | yes | at origin |
| test_idle_head_yaw_axis_and_offset (test_npc_pass2_round03.NpcPass2Round03.test_idle_head_yaw_axis_and_offset) | Spec check failed: head must yaw around Y, got RY nil | NPC | yes | at origin |
| test_walk_gait_pitch_axis (test_npc_pass2_round04.NpcPass2Round04.test_walk_gait_pitch_axis) | Spec check failed: legs must swing around X, got RX nil | NPC | yes | at origin |
| test_walker_pauses_for_nearby_player (test_npc_pass2_round05.NpcPass2Round05.test_walker_pauses_for_nearby_player) | Spec check failed: walker must stop for a nearby player | NPC | yes | at origin |
| test_resume_after_pause (test_npc_pass3_round05.NpcPass3Round05.test_resume_after_pause) | Spec check failed: player nearby sets pause | NPC | yes | at origin |
| test_vertical_pause_gate (test_npc_pass3_round06.NpcPass3Round06.test_vertical_pause_gate) | Spec check failed: a player beside the walker still pauses it | NPC | yes | at origin |
| test_stride_scales_with_speed (test_npc_pass3_round07.NpcPass3Round07.test_stride_scales_with_speed) | Spec check failed: slow stride amplitude, got 0 | NPC | yes | at origin |
| test_waypoint_radius (test_npc_pass3_round08.NpcPass3Round08.test_waypoint_radius) | Spec check failed: 2 studs from waypoint must advance, got index 2 | NPC | yes | at origin |
| test_idle_blink (test_npc_pass4_round02.NpcPass4Round02.test_idle_blink) | Spec check failed: eyes close during blink, got 0.1 | NPC | yes | at origin |
| test_idle_weight_shift (test_npc_pass4_round03.NpcPass4Round03.test_idle_weight_shift) | Spec check failed: left hip shifts at idle, got nil | NPC | yes | at origin |
| test_ambient_idle_look (test_npc_pass4_round04.NpcPass4Round04.test_ambient_idle_look) | Spec check failed: idle looks around with no player, got nil | NPC | yes | at origin |
| test_walk_head_bob (test_npc_pass4_round05.NpcPass4Round05.test_walk_head_bob) | Spec check failed: walk head bobs, got RX nil | NPC | yes | at origin |
| test_waypoint_rest (test_npc_pass4_round07.NpcPass4Round07.test_waypoint_rest) | Spec check failed: reaching a waypoint sets a rest | NPC | yes | at origin |
| test_stander_turn_level_gate (test_npc_pass4_round13.NpcPass4Round13.test_stander_turn_level_gate) | Spec check failed: stander still turns to a same-level player, got X 0 | NPC | yes | at origin |
| test_walk_blink (test_npc_pass4_round15.NpcPass4Round15.test_walk_blink) | Spec check failed: walker eyes close during blink, got 0.1 | NPC | yes | at origin |
| test_close_clears_last_line (test_npc_pass4_round16.NpcPass4Round16.test_close_clears_last_line) | [NpcTalk] 1 people have a Talk prompt, 1 prompts made, 3 lines at most | NPC | yes | at origin |
| test_double_blink (test_npc_pass5_round06.NpcPass5Round06.test_double_blink) | Spec check failed: second blink closes eyes, got 0.1 | NPC | yes | at origin |
| test_idle_attentive_still (test_npc_pass5_round07.NpcPass5Round07.test_idle_attentive_still) | Spec check failed: idle still sways with nobody near, got nil | NPC | yes | at origin |
| test_walk_bob_speed (test_npc_pass5_round08.NpcPass5Round08.test_walk_bob_speed) | Spec check failed: slow bob has motion, got 0 | NPC | yes | at origin |
| test_area_scan_range (test_npc_pass5_round09.NpcPass5Round09.test_area_scan_range) | Spec check failed: street scan is wider than forge, street nil forge nil | NPC | yes | at origin |
| test_walk_shoulder_roll (test_npc_pass5_round10.NpcPass5Round10.test_walk_shoulder_roll) | Spec check failed: left shoulder rolls, got nil | NPC | yes | at origin |
| test_breath_role (test_npc_pass6_round04.NpcPass6Round04.test_breath_role) | Spec check failed: walker breathes deeper than sitter, sitter 0 walker 0 | NPC | yes | at origin |
| test_paused_stride_still (test_npc_pass6_round05.NpcPass6Round05.test_paused_stride_still) | Spec check failed: moving walker still bobs | NPC | yes | at origin |
| test_walk_root_roll (test_npc_pass6_round06.NpcPass6Round06.test_walk_root_roll) | Spec check failed: walk root rolls on C0, got RZ nil | NPC | yes | at origin |
| test_shoulder_speed (test_npc_pass6_round07.NpcPass6Round07.test_shoulder_speed) | Spec check failed: slow shoulder roll has motion, got 0 | NPC | yes | at origin |
| test_sway_area (test_npc_pass6_round08.NpcPass6Round08.test_sway_area) | Spec check failed: plaza sways more than forge, plaza 0 forge 0 | NPC | yes | at origin |
| test_stuck_dt (test_npc_pass6_round10.NpcPass6Round10.test_stuck_dt) | Spec check failed: stuck window uses dt and nudges once, got nil | NPC | yes | at origin |
| test_attentive_breath (test_npc_pass7_round04.NpcPass7Round04.test_attentive_breath) | Spec check failed: idle breathing moves far from a player, got 0 | NPC | yes | at origin |
| test_paused_looks_at_player (test_npc_pass7_round05.NpcPass7Round05.test_paused_looks_at_player) | Spec check failed: near player pauses the walker | NPC | yes | at origin |
| test_walker_separation (test_npc_pass7_round06.NpcPass7Round06.test_walker_separation) | Spec check failed: trailing walker pauses when another walker is close, got nil | NPC | yes | at origin |
| test_nudge_reset (test_npc_pass7_round07.NpcPass7Round07.test_nudge_reset) | Spec check failed: one stalled nudge recorded, got nil | NPC | yes | at origin |
| test_start_keeps_state (test_npc_pass7_round11.NpcPass7Round11.test_start_keeps_state) | [NpcTalk] 1 people have a Talk prompt, 1 prompts made, 3 lines at most | NPC | yes | at origin |
| test_talk_hold_attr (test_npc_pass7_round13.NpcPass7Round13.test_talk_hold_attr) | [NpcTalk] 1 people have a Talk prompt, 1 prompts made, 3 lines at most | NPC | yes | at origin |
| test_people_honours_hold (test_npc_pass7_round14.NpcPass7Round14.test_people_honours_hold) | Spec check failed: talk hold pauses the walker, got nil | NPC | yes | at origin |
| test_long_name (test_npc_pass7_round17.NpcPass7Round17.test_long_name) | [TalkBox] ready: 3 short lines of 46 letters at most, 16 px text, one shared close | NPC | yes | at origin |
| test_waypoint_resets_nudges (test_npc_pass8_round04.NpcPass8Round04.test_waypoint_resets_nudges) | Spec check failed: one stalled nudge recorded, got nil | NPC | yes | at origin |
| test_rest_turns_to_player (test_npc_pass8_round05.NpcPass8Round05.test_rest_turns_to_player) | Spec check failed: reached waypoint sets rest | NPC | yes | at origin |
| test_nonfinite_hold (test_npc_pass8_round06.NpcPass8Round06.test_nonfinite_hold) | Spec check failed: finite future hold still pauses | NPC | yes | at origin |
| test_equal_name_walkers (test_npc_pass8_round07.NpcPass8Round07.test_equal_name_walkers) | Spec check failed: trailing equal-name walker pauses, got nil | NPC | yes | at origin |
| test_player_leaving_clears (test_npc_pass8_round08.NpcPass8Round08.test_player_leaving_clears) | [NpcTalk] 1 people have a Talk prompt, 1 prompts made, 3 lines at most | NPC | yes | at origin |
| test_switch_speaker_clears_old (test_npc_pass8_round09.NpcPass8Round09.test_switch_speaker_clears_old) | [NpcTalk] 2 people have a Talk prompt, 2 prompts made, 3 lines at most | NPC | yes | at origin |
| test_bad_player_root_skipped (test_npc_pass9_round04.NpcPass9Round04.test_bad_player_root_skipped) | Spec check failed: walker still animates with a malformed player root | NPC | yes | at origin |
| test_idle_missing_root (test_npc_pass9_round05.NpcPass9Round05.test_idle_missing_root) | Spec check failed: idle still animates after root removal | NPC | yes | at origin |
| test_closing_does_not_restore_the_old_lifes_saved_speed (test_r6_audit_round18.R6Round18Audit.test_closing_does_not_restore_the_old_lifes_saved_speed) | Expected old source text is missing from the current file. | NPC | yes | at origin |
| test_talk_still_stops_and_restores_the_same_body (test_r6_audit_round18.R6Round18Audit.test_talk_still_stops_and_restores_the_same_body) | Expected old source line is missing from the current file. | NPC | yes | at origin |
| test_beta_and_map_copies_are_byte_identical (test_deep_gates.DeepGatesTest.test_beta_and_map_copies_are_byte_identical) | BETA and map copies differ in DeepGates.luau. | world | yes | at origin |
| test_rows_advance_through_take_and_cut (test_first_minute_guide.GuideRowsHeadlessTest.test_rows_advance_through_take_and_cut) | [Guide] TestPlayer step 1 first_seam paid 250 Shards, Shards now 250 | world | yes | at origin |
| test_first_reward_and_guide_step_chain (test_first_two_minutes_audit.GuidanceRewardAuditTest.test_first_reward_and_guide_step_chain) | Luau spec fails with add on nil. | world | yes | at origin |
| test_starter_rock_pays_first_reward_and_one_fixed_core (test_first_two_minutes_audit.StarterRockAuditTest.test_starter_rock_pays_first_reward_and_one_fixed_core) | [Mining] the Swing remote runs PhysicalMining.strike | world | yes | at origin |
| test_free_wood_pickaxe_and_stone_upgrade_in_hand (test_first_two_minutes_audit.ToolOwnAuditTest.test_free_wood_pickaxe_and_stone_upgrade_in_hand) | [ToolOwn] ready: pickaxe, sack, lantern, spyglass, shield, bandage, equip remote up | world | yes | at origin |
| test_the_middle_band_is_empty (test_hud_and_zones.HudLayoutMeasurementTest.test_the_middle_band_is_empty) | small phone: the centre is not clear | world | yes | at origin |
| test_roster_runs_and_gemkinmine_sees_all_50 (test_live_mining_wiring.GemkinMineHeadless.test_roster_runs_and_gemkinmine_sees_all_50) | BAD Roster.all holds 50 girls (43 + 7 notyet), got 43 | world | yes | at origin |
| test_make_core_grade_is_a_number_and_the_name_matches (test_module_contract.ModuleContract.test_make_core_grade_is_a_number_and_the_name_matches) | Luau spec check failed. | world | yes | at origin |
| test_mining_is_the_recovered_file (test_module_contract.ModuleContract.test_mining_is_the_recovered_file) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_nodes_adopts_and_never_destroys (test_module_contract.ModuleContract.test_nodes_adopts_and_never_destroys) | Luau spec check failed. | world | yes | at origin |
| test_rows_match_the_code (test_place_contract.ContractTable.test_rows_match_the_code) [mouth-headroom] | Place contract cannot find the mouth Landing entry. | world | yes | at origin |
| test_walked_stair_route_to_vault_and_no_pathfinding_consumer (test_round3_close_audit.Round3CloseAudit.test_walked_stair_route_to_vault_and_no_pathfinding_consumer) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_step_requires_basepart_root (test_world_pass10_round04.T.test_step_requires_basepart_root) | 'Hollow shaft landing' unexpectedly found in '--!nonstrict\n-- ServerScriptService/BetaServer/FallSave\n-- Pass 92: a player who drops mo... | world | yes | at origin |
| test_check_walks_all_rig_hosts (test_world_pass10_round06.T.test_check_walks_all_rig_hosts) | Pinned source text differs from the current source. | world | yes | at origin |
| test_start_runs_once (test_world_pass10_round12.T.test_start_runs_once) | Pinned source text differs from the current source. | world | yes | at origin |
| test_glass_is_dimmed_in_both_copies (test_world_pass10_round19.T.test_glass_is_dimmed_in_both_copies) | Pinned source text differs from the current source. | world | yes | at origin |
| test_non_table_wallet_and_non_string_kind_are_guarded (test_world_pass11_round05.T.test_non_table_wallet_and_non_string_kind_are_guarded) | Pinned source text differs from the current source. | world | yes | at origin |
| test_paid_guards_seam_instance (test_world_pass11_round08.T.test_paid_guards_seam_instance) | Pinned source text differs from the current source. | world | yes | at origin |
| test_look_start_runs_once (test_world_pass11_round11.T.test_look_start_runs_once) | Pinned source text differs from the current source. | world | yes | at origin |
| test_panel_guards_title_and_lines (test_world_pass11_round20.T.test_panel_guards_title_and_lines) | Pinned source text differs from the current source. | world | yes | at origin |
| test_held_requires_finite_positive_number (test_world_pass12_round01.T.test_held_requires_finite_positive_number) | Pinned source text differs from the current source. | world | yes | at origin |
| test_panel_filters_line_entries (test_world_pass12_round09.T.test_panel_filters_line_entries) | Pinned source text differs from the current source. | world | yes | at origin |
| test_short_text_uses_utf8_length_and_offset (test_world_pass12_round10.T.test_short_text_uses_utf8_length_and_offset) | Expected text is missing from current source: utf8.len(text) | world | yes | at origin |
| test_start_resets_lights_and_hosts (test_world_pass12_round13.T.test_start_resets_lights_and_hosts) | Pinned source text differs from the current source. | world | yes | at origin |
| test_open_now_validates_forced_tier (test_world_pass12_round14.T.test_open_now_validates_forced_tier) | Pinned source text differs from the current source. | world | yes | at origin |
| test_collect_requires_finite_pending (test_world_pass12_round17.T.test_collect_requires_finite_pending) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_repaint_resets_all_four_counters (test_world_pass12_round18.T.test_repaint_resets_all_four_counters) | Pinned source text differs from the current source. | world | yes | at origin |
| test_balance_returns_only_finite_numbers (test_world_pass13_round01.T.test_balance_returns_only_finite_numbers) | Pinned source text differs from the current source. | world | yes | at origin |
| test_place_strip_guards_non_table (test_world_pass13_round08.T.test_place_strip_guards_non_table) | Pinned source text differs from the current source. | world | yes | at origin |
| test_paid_guards_tier_attribute_type (test_world_pass13_round12.T.test_paid_guards_tier_attribute_type) | Pinned source text differs from the current source. | world | yes | at origin |
| test_flicker_start_runs_once (test_world_pass13_round14.T.test_flicker_start_runs_once) | Pinned source text differs from the current source. | world | yes | at origin |
| test_start_guards_cavern_type (test_world_pass13_round17.T.test_start_guards_cavern_type) | Pinned source text differs from the current source. | world | yes | at origin |
| test_check_guards_host_instance (test_world_pass13_round20.T.test_check_guards_host_instance) | Pinned source text differs from the current source. | world | yes | at origin |
| test_add_uses_sanitized_current (test_world_pass14_round01.T.test_add_uses_sanitized_current) | Pinned source text differs from the current source. | world | yes | at origin |
| test_spend_requires_finite_current (test_world_pass14_round02.T.test_spend_requires_finite_current) | Pinned source text differs from the current source. | world | yes | at origin |
| test_ignore_list_is_table (test_world_pass14_round04.T.test_ignore_list_is_table) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_read_guards_value_type (test_world_pass14_round08.T.test_read_guards_value_type) | Pinned source text differs from the current source. | world | yes | at origin |
| test_place_strip_guards_resources (test_world_pass14_round09.T.test_place_strip_guards_resources) | Pinned source text differs from the current source. | world | yes | at origin |
| test_seam_cores_require_finite_position (test_world_pass14_round14.T.test_seam_cores_require_finite_position) | Pinned source text differs from the current source. | world | yes | at origin |
| test_flicker_skips_invalid_entries (test_world_pass14_round19.T.test_flicker_skips_invalid_entries) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round13.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass15_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass16_round01.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round09.T.test_guard) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_guard (test_world_pass17_round10.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round15.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass17_round16.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round10.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round19.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass18_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round02.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round03.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round04.T.test_guard) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_guard (test_world_pass19_round05.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round18.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass19_round19.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_map_copy_matches (test_world_pass1_round12.AreaLightRigTest.test_map_copy_matches) | Pinned source text differs from the current source. | world | yes | at origin |
| test_map_copy_matches (test_world_pass1_round20.RusticLookGroundRayTest.test_map_copy_matches) | Pinned source text differs from the current source. | world | yes | at origin |
| test_map_copies_match (test_world_pass1_round9.RusticLookPaletteTest.test_map_copies_match) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round04.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round05.T.test_guard) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_guard (test_world_pass20_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round09.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round10.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round13.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round14.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round15.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round16.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round18.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass20_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round01.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round02.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round03.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round04.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round05.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round09.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round10.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round13.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round14.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round15.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round19.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass21_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round01.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round02.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round03.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round04.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round05.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round09.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round10.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round11.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round13.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round14.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass22_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round01.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round02.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round03.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round04.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round06.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round07.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round08.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round09.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round10.T.test_guard) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_guard (test_world_pass23_round11.T.test_guard) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_guard (test_world_pass23_round12.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round13.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round14.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round15.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round16.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round17.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round18.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round19.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_guard (test_world_pass23_round20.T.test_guard) | Pinned source text differs from the current source. | world | yes | at origin |
| test_both_copies_match_for_the_fix (test_world_pass2_round13.SeamBeaconGlareTest.test_both_copies_match_for_the_fix) | Pinned source text differs from the current source. | world | yes | at origin |
| test_spawn_ray_and_floor_plate_are_solid_and_queryable (test_world_pass2_round15.ServerGuardSpawnRayTest.test_spawn_ray_and_floor_plate_are_solid_and_queryable) | Expected text is missing from current source: plate.CanCollide = true | world | yes | at origin |
| test_beta_and_map_movement_copies_stay_identical (test_world_pass2_round19.PlayerMovesProbeWaterTest.test_beta_and_map_movement_copies_stay_identical) | Pinned source text differs from the current source. | world | yes | at origin |
| test_ray_and_overlap_params_respect_collision_and_ignore_water (test_world_pass2_round20.FallSaveGroundParamsTest.test_ray_and_overlap_params_respect_collision_and_ignore_water) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_named_spots_still_checked_before_use (test_world_pass3_round3.FallSaveVaultSpotTest.test_named_spots_still_checked_before_use) | Expected text is missing from current source: if hasGround(cf, character) then | world | yes | at origin |
| test_partial_award_state_is_restored_and_published (test_world_pass3_round8.GuidanceAwardPartialTest.test_partial_award_state_is_restored_and_published) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_restore_only_accepts_boolean_award_parts (test_world_pass3_round8.GuidanceAwardPartialTest.test_restore_only_accepts_boolean_award_parts) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_both_copies_lower_crest_light (test_world_pass4_round20.CavernCrestLightTest.test_both_copies_lower_crest_light) | beta crest light 1.15 | world | yes | at origin |
| test_crest_and_glow_contract_stay (test_world_pass4_round20.CavernCrestLightTest.test_crest_and_glow_contract_stay) | beta pinned glow tier stays | world | yes | at origin |
| test_beta_tracks_active_preset_and_restores_clock (test_world_pass4_round8.UndergroundLightPresetTest.test_beta_tracks_active_preset_and_restores_clock) | beta needs preset clock hold | world | yes | at origin |
| test_map_keeps_same_preset_hold (test_world_pass4_round8.UndergroundLightPresetTest.test_map_keeps_same_preset_hold) | map hold stays | world | yes | at origin |
| test_nodes_nil_guards (test_world_pass5_round11.T.test_nodes_nil_guards) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_dark_tier_accept_guard (test_world_pass5_round15.T.test_dark_tier_accept_guard) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_mouth_lamp (test_world_pass5_round3.T.test_mouth_lamp) | Expected line or value not found (StopIteration). | world | yes | at origin |
| test_shaft_lanterns (test_world_pass5_round4.T.test_shaft_lanterns) | Expected line or value not found (StopIteration). | world | yes | at origin |
| test_quest_marker_and_post (test_world_pass5_round6.T.test_quest_marker_and_post) | Expected line or value not found (StopIteration). | world | yes | at origin |
| test_map_copy_realigned (test_world_pass6_round3.T.test_map_copy_realigned) | Pinned source text differs from the current source. | world | yes | at origin |
| test_strict_types (test_world_pass6_round6.T.test_strict_types) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_seam_matte_loop (test_world_pass6_round7.T.test_seam_matte_loop) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_quest_post_spawn_x (test_world_pass6_round8.T.test_quest_post_spawn_x) | Expected line or value not found (StopIteration). | world | yes | at origin |
| test_pick_price_line (test_world_pass6_round9.T.test_pick_price_line) | Expected old source text is missing from the current file. | world | yes | at origin |
| test_moodlight_boots_after_look_in_beta_and_map (test_world_pass7_round1.T.test_moodlight_boots_after_look_in_beta_and_map) | Expected text is missing from current source: d.Name == "Cut face | world | yes | at origin |
| test_ground_ray_flags_present (test_world_pass7_round12.T.test_ground_ray_flags_present) | Expected text is missing from current source: ray.FilterType = Enum.RaycastFilterType.Exclude | world | yes | at origin |
| test_check_raycast_uses_filtered_params (test_world_pass8_round11.T.test_check_raycast_uses_filtered_params) | Pinned source text differs from the current source. | world | yes | at origin |
| test_started_guard_wraps_the_build (test_world_pass8_round13.T.test_started_guard_wraps_the_build) | Expected old source line is missing from the current file. | world | yes | at origin |
| test_publish_guards_left (test_world_pass8_round16.T.test_publish_guards_left) | Pinned source text differs from the current source. | world | yes | at origin |
| test_give_heavy_core_checks_root_type (test_world_pass8_round17.T.test_give_heavy_core_checks_root_type) | Pinned source text differs from the current source. | world | yes | at origin |
| test_non_finite_values_never_reach_the_chip_text (test_world_pass9_round05.T.test_non_finite_values_never_reach_the_chip_text) | Pinned source text differs from the current source. | world | yes | at origin |
| test_first_spot_requires_finite_vector3 (test_world_pass9_round09.T.test_first_spot_requires_finite_vector3) | Pinned source text differs from the current source. | world | yes | at origin |
| test_start_guards_repeat_and_marks_after_check (test_world_pass9_round10.T.test_start_guards_repeat_and_marks_after_check) | Pinned source text differs from the current source. | world | yes | at origin |
| test_both_functions_guard_before_arithmetic (test_world_pass9_round13.T.test_both_functions_guard_before_arithmetic) | Pinned source text differs from the current source. | world | yes | at origin |
| test_every_src_luau_file_parses (test_all_luau_parse.AllLuauParseTests.test_every_src_luau_file_parses) | Luau parse errors in FootIK.luau, Locomotion.luau, PlayerMoves.luau. | movement | yes | at origin |
| test_round16_runner_pins_scope_attributes_order_sprint_lean (test_movement_pass10.MovementPass10Test.test_round16_runner_pins_scope_attributes_order_sprint_lean) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_round19_report_feed_queue_board_movedoc_count_mirror (test_movement_pass10.MovementPass10Test.test_round19_report_feed_queue_board_movedoc_count_mirror) | Expected source pattern is missing from the current file. | movement | yes | at origin |
| test_round19_report_feed_queue_board_movedoc_count_mirror (test_movement_pass11.MovementPass11Test.test_round19_report_feed_queue_board_movedoc_count_mirror) | Expected source pattern is missing from the current file. | movement | yes | at origin |
| test_round19_count_mirror_and_full_suite_counts (test_movement_pass12.MovementPass12Test.test_round19_count_mirror_and_full_suite_counts) | Required value missing: unexpectedly None | movement | yes | at origin |
| test_round19_count_mirror_and_full_suite_counts (test_movement_pass13.MovementPass13Test.test_round19_count_mirror_and_full_suite_counts) | Required value missing: unexpectedly None | movement | yes | at origin |
| test_round19_count_mirror_and_full_suite_counts (test_movement_pass14.MovementPass14Test.test_round19_count_mirror_and_full_suite_counts) | Required value missing: unexpectedly None | movement | yes | at origin |
| test_the_stride_writer_runs_after_every_other_joint_writer (test_movement_pass2.MovementPass2Test.test_the_stride_writer_runs_after_every_other_joint_writer) | Order check failed: PickaxeSwing.luau runs at or after MoveStride and could overwrite the hips | movement | yes | at origin |
| test_round02_playermoves_wall_probe_cache_refreshes (test_movement_pass24.MovementPass24Test.test_round02_playermoves_wall_probe_cache_refreshes) | BETA and map copies differ in PlayerMoves.luau. | movement | yes | at origin |
| test_round14_playermoves_stepsprint_nonnumber_health (test_movement_pass24.MovementPass24Test.test_round14_playermoves_stepsprint_nonnumber_health) | BETA and map copies differ in PlayerMoves.luau. | movement | yes | at origin |
| test_round15_playermoves_burstspeed_nonfinite (test_movement_pass24.MovementPass24Test.test_round15_playermoves_burstspeed_nonfinite) | BETA and map copies differ in PlayerMoves.luau. | movement | yes | at origin |
| test_round20_parkour_unit_nonnumber_and_closeout (test_movement_pass24.MovementPass24Test.test_round20_parkour_unit_nonnumber_and_closeout) | Assertion value mismatch. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass25_round20.MovementPass25Round20Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass26_round15.MovementPass26Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass26_round20.MovementPass26Round20Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass27_round16.MovementPass27Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass27_round17.MovementPass27Round17Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass28_round07.MovementPass28Round07Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass28_round08.MovementPass28Round08Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass29_round14.MovementPass29Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass29_round15.MovementPass29Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass30_round12.MovementPass30Round12Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass31_round15.MovementPass31Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass32_round16.MovementPass32Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass32_round17.MovementPass32Round17Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass34_round14.MovementPass34Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass34_round15.MovementPass34Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass34_round16.MovementPass34Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass34_round17.MovementPass34Round17Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass36_round04.MovementPass36Round04Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass36_round05.MovementPass36Round05Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass36_round06.MovementPass36Round06Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass36_round07.MovementPass36Round07Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round10.MovementPass38Round10Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round11.MovementPass38Round11Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round12.MovementPass38Round12Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round13.MovementPass38Round13Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round14.MovementPass38Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round15.MovementPass38Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round16.MovementPass38Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass38_round18.MovementPass38Round18Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass39_round18.MovementPass39Round18Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass39_round19.MovementPass39Round19Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass39_round20.MovementPass39Round20Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_writer_scope_and_restore_guards_after_pass4 (test_movement_pass4.MovementPass4Test.test_writer_scope_and_restore_guards_after_pass4) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round14.MovementPass41Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round15.MovementPass41Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round16.MovementPass41Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round17.MovementPass41Round17Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round18.MovementPass41Round18Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass41_round19.MovementPass41Round19Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass42_round15.MovementPass42Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass43_round04.MovementPass43Round04Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass43_round05.MovementPass43Round05Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass44_round19.MovementPass44Round19Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass44_round20.MovementPass44Round20Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass46_round03.MovementPass46Round03Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass46_round14.MovementPass46Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass46_round18.MovementPass46Round18Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass46_round19.MovementPass46Round19Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass47_round11.MovementPass47Round11Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass47_round12.MovementPass47Round12Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass47_round13.MovementPass47Round13Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass47_round14.MovementPass47Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass48_round13.MovementPass48Round13Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass48_round14.MovementPass48Round14Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass48_round15.MovementPass48Round15Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass48_round16.MovementPass48Round16Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_map_copy_and_baseline (test_movement_pass48_round17.MovementPass48Round17Test.test_map_copy_and_baseline) | Pinned source text differs from the current source. | movement | yes | at origin |
| test_writer_scope_restore_and_no_new_joint_writes (test_movement_pass5.MovementPass5Test.test_writer_scope_restore_and_no_new_joint_writes) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_writer_scope_restore_and_no_new_joint_writes_after_pass6 (test_movement_pass6.MovementPass6Test.test_writer_scope_restore_and_no_new_joint_writes_after_pass6) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_writer_scope_restore_and_pass7_edit_adds_nothing_new (test_movement_pass7.MovementPass7Test.test_writer_scope_restore_and_pass7_edit_adds_nothing_new) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_scope_guards_and_sprint_lean_untouched (test_movement_pass8.MovementPass8Test.test_scope_guards_and_sprint_lean_untouched) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_attribute_order_pinned_lines_scope_and_sprint_lean (test_movement_pass9.MovementPass9Test.test_attribute_order_pinned_lines_scope_and_sprint_lean) | Order check failed: PickaxeSwing.luau runs at or after MoveStride | movement | yes | at origin |
| test_a_new_walk_writer_with_no_flag_fails (test_one_play_driver.OnePlayDriver.test_a_new_walk_writer_with_no_flag_fails) | ['server/Inventory.luau writes WalkSpeed and is not a named writer: say why it may and what starts it', 'server/NewThing.luau writes Walk... | movement | yes | at origin |
| test_every_walk_writer_is_named (test_one_play_driver.OnePlayDriver.test_every_walk_writer_is_named) | Actual list differs from the expected list. | movement | yes | at origin |
| test_the_real_queues_pass (test_parked_items.ParkedItems.test_the_real_queues_pass) | Actual list differs from the expected list. | suite | yes | at origin |
| test_no_src_file_shadows_a_place_only_script (test_save_safety.PlaceOnlyGuardTest.test_no_src_file_shadows_a_place_only_script) | Actual list differs from the expected list. | suite | yes | at origin |
| test_every_element_keeps_its_rule (test_ui_contract.UIContract.test_every_element_keeps_its_rule) | UI contract broken in the bag or a button. | suite | yes | at origin |

## Count per lane

| Lane | Count |
| --- | ---: |
| card | 4 |
| pickaxe | 299 |
| map | 2 |
| NPC | 67 |
| world | 171 |
| movement | 76 |
| suite | 3 |
| total | 622 |

## Checker

`python3 scripts/test/suite_health_check.py` runs the default discovery, regenerates the failure table and lane counts, and fails when a row or count in this page no longer matches the real run. `python3 scripts/test/suite_health_check.py --log captures/map-audit-pass70/full-suite.log` checks the saved capture without running the suite again.

Evidence only: no failing test was fixed and no other lane file was edited. TEST ONLY.
