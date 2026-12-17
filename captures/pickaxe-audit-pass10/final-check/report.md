# Pickaxe audit pass 10 final check (20 rounds)

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed; no Studio Play frames, no side-by-side comparison against clip 8860 or Master's MP4, no fake Play claim.
- **Rounds:** all 20 pass 10 rounds landed as separate commits with report.md, evidence.json and checks.log under `captures/pickaxe-audit-pass10/round-01` to `round-20`. Base before pass 10 was `52d2dc89` (pass 9 closed); round 20 commit is `a4640c26`; the closure commit (docs, README/progress mirror, final proof) is on top.
- **Round commits:**
  1. `ed09501d` PickaxeClient NaN-health notice and watch guard
  2. `17001ce8` PickaxeSwing.faceAim requires a living Humanoid
  3. `fc89f770` PickaxeJuice.profile rejects NaN and infinite pick ids
  4. `4e22b492` PickaxeSwing PreSimulation cancels a swing on Sit or PlatformStand
  5. `1e5459b8` PickaxeSwing PreSimulation rejects positive infinite dt
  6. `20389d61` PickaxeClip patternTap and patternStep normalize corrupted activeStage
  7. `0737ad87` PickaxeSwing.flatAimYaw rejects infinite X or Z components
  8. `a2a86b18` MineLifeClient.startStrike rejects infinite camera aim
  9. `992dffc9` PhysicalMining.strike rejects infinite aim before Unit
  10. `24e8c57e` MineLifeClient contact callback stops a mid-swing seated or ragdolled blow
  11. `22a4623d` PickaxeJuiceClient late pooled timers skip destroyed parts
  12. `70226c47` PickaxeJuiceClient clearLook guards a destroyed pooled billboard
  13. `06dbf9bd` PickaxeJuiceClient onCorePop dedupes concurrent retries at one point
  14. `c0f687ba` PhysicalMining core grade rejects NaN, negative and infinite values
  15. `c43fda28` PhysicalMining.strike floors fractional Hits and MineStr
  16. `cc7b906a` PhysicalMining.strike refuses NaN health
  17. `0fec35c8` MiningService.takeCores caps the loop to the cores present
  18. `d185c1e9` PickaxeHit.inRange rejects negative and non-finite inputs
  19. `a01aef63` ToolUse.onUse rejects NaN health and infinite Cooldown
  20. `a4640c26` ToolOwn.equip and handBack treat NaN health as dead
- **Map parity:** every changed BETA pickaxe file has a byte-identical copy in `projects/hidden-gems/{Shared,Server,Client}/`; the parity failure in the full suite is `MovePose.luau` after movement pass 16, not a pickaxe file.
- **Stale pin fixed:** `scripts/test/test_pickaxe_pass337.py` round 16 no longer requires the live README mirror to match the historical pass 337 report; `docs/PICKAXE-AUDIT-PASS337.md` records the historical counts. Other streams adding tests no longer break the pickaxe suite through that pin.
- **Ledger:** 20 `pickaxe pass 10` rows appended to `docs/PROOF-LEDGER.md` with actual commit hashes, all `TEST ONLY`; proof ledger counts 0 PLAY FRAME, 4 PC ONLY, 578 TEST ONLY.
- **Checks passed:** 20 focused pass 10 tests; all 396 pickaxe tests; proof ledger, queue check, day page check, truth check, maintain check with 3096 tests, count mirror and `git diff --check`.
- **Full suite on the closure tree:** `Ran 3096 tests in 234.659s`, `FAILED (failures=6, skipped=5)`; no pass 10 or pickaxe test fails.
- **Failures outside pass 10 (all 6, left with their owners):**
  1. `test_every_push_posts.EveryPushPosts.test_every_push_from_this_date_forward_posts_a_heading` — named-red, older/origin headingless commits; `EXCUSED` and the test untouched.
  2. `test_standing_rules.StandingRules.test_the_boards_are_not_silent` — named-red, `BOARD-BOOFY.md` silence; untouched.
  3. `test_hl_lm_parity.MapParityTests.test_only_named_map_files_differ_from_beta` — map side, `MovePose.luau` Shared copy differs after movement pass 16; not a pickaxe file.
  4. `test_map_pass3_round20.MapPass3Round20.test_headless_missing_pickaxe_warns_after_window_and_hides_on_remove` — map side, headless shim lacks `GetAttributeChangedSignal`; untouched.
  5. `test_map_pass3_round20.MapPass3Round20.test_headless_respawn_window_stays_quiet` — map side, same missing shim method; untouched.
  6. `test_movement_pass16.MovementPass16Test.test_round19_docs_feed_queue_count_mirror_and_stale_pass14_pin` — movement side, its report says 3079 and test expects live mirror 3096 after pass 10 added tests; untouched.
- **Open Play gap:** real Studio Play swing-match frames against clip 8860 and Master's MP4 stay owed from TahaLaptop; R6 rows 7 and 10 stay OPEN. No save or publish; `SAVE-LOCK.md` untouched; Boofy's 13 read-only files untouched.
- **Boofy notes:** `HudButtons.luau:694` tier count and `Config.picks` names vs the ladder stay his calls; the 320 px `WalletHud`/`GuidanceHud` overlap and `FieldBag.luau:171` price row stay his open fixes.
