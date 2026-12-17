# Pickaxe audit pass 9 final check (20 rounds)

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed; no Studio Play frames, no side-by-side comparison against clip 8860 or the MP4, no fake Play claim.
- **Rounds:** all 20 pass 9 rounds landed as separate commits with report.md, evidence.json and checks.log under `captures/pickaxe-audit-pass9/round-01` to `round-20`.
- **Follow-up:** commit `ce75d3cf` on the rebased tree keeps the pass 337 prompt gate pin with a sanitized local `profile` view, the older `popFlash` `if slot.token == token then` pin with the destroyed-part guard nested inside, and the pass 3 round 20 pinned notice line with the EdgeMenu guard after it. It copies those BETA follow-up changes into the map source tree (`projects/hidden-gems/Server/MiningService.luau`, `projects/hidden-gems/Client/MineLifeClient.luau`, `projects/hidden-gems/Client/PickaxeClient.luau`) so the parity check stays clean for those files, and resyncs the README/progress feed mirror and `docs/PICKAXE-AUDIT-PASS337.md` to the discovered 2996 tests.
- **Rebase note:** origin advanced to `752509b7` (movement pass 14 and map pass 14) during closure. The rebase kept origin's pass 14 rows, board entries, source fixes and README/progress content; the mirror was resynced to the actual discovered 2996 tests (origin said 2994). Origin map pass 14 fixed the earlier 13 map-pass failures and 10 stale map specs.
- **Ledger:** 20 `pickaxe pass 9` rows appended to `docs/PROOF-LEDGER.md` with actual commit hashes, all `TEST ONLY`; proof ledger counts 0 PLAY FRAME, 4 PC ONLY, 516 TEST ONLY (origin map pass 14 added 20 map rows).
- **Checks passed:** the 20 focused pass 9 tests, all 376 pickaxe tests, proof ledger, queue check, day page check, truth check, maintain check with 2996 tests, count mirror, pass 337 mirror and `git diff --check`.
- **Full suite on the final rebased tree:** 2996 tests in 227.836 s, 6 failures outside pass 9, 5 skipped; no pass 9 test fails and no pickaxe test fails.
- **Failures outside pass 9 (all 6):**
1. `test_every_push_posts.EveryPushPosts.test_every_push_from_this_date_forward_posts_a_heading`
2. `test_hl_lm_parity.MapParityTests.test_only_named_map_files_differ_from_beta`
3. `test_map_pass3_round20.MapPass3Round20.test_headless_missing_pickaxe_warns_after_window_and_hides_on_remove`
4. `test_map_pass3_round20.MapPass3Round20.test_headless_respawn_window_stays_quiet`
5. `test_movement_pass14.MovementPass14Test.test_round19_count_mirror_and_full_suite_counts`
6. `test_standing_rules.StandingRules.test_the_boards_are_not_silent`
- **Map-side note:** 3 of the 6 failures are map-side. `test_hl_lm_parity` reports `MovePoseRunner.luau` differs between BETA and the map copy after movement pass 14 changed BETA without updating the map copy. The two `test_map_pass3_round20` headless shim tests fail because the shim lacks `GetAttributeChangedSignal` for the EdgeMenu listener; its source-pin test passes after follow-up `ce75d3cf`. No map-side test, shim or `MovePoseRunner` copy was edited here; all 3 are left for the map stream as requested.
- **Movement-side note:** `test_movement_pass14.test_round19_count_mirror_and_full_suite_counts` expects the current README mirror (2996) to appear in `docs/MOVEMENT-AUDIT-PASS14.md`, which records 2994; left for the movement stream.
- **Named-red note:** `test_every_push_posts` lists 21 older or origin commits with no board heading; `test_standing_rules` reports `BOARD-BOOFY.md` silence. Neither is changed; `EXCUSED` and the named-red test stay untouched.
- **Boofy read-only note:** `HudButtons.luau:694` reads "Pickaxe tier: %d of 6" for an 8-tier ladder, and `Config.picks` tier 1 and 2 names differ from the ladder names; not edited, left on `BOARD-BUFFY.md`.
- **Open Play gap:** real Studio Play swing-match frames against clip 8860 and Master's MP4 stay owed on Master's PC; no round here claims them. No Boofy read-only file, `SAVE-LOCK.md`, save or publish was touched.
