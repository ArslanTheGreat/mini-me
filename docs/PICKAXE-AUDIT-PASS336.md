# Pickaxe chop audit pass 336 - 20 rounds on the pass 335 open problems (TEST ONLY)

Owner: pickaxe stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. Every round is **TEST ONLY**: no place save, no publish, no lock
and no Studio edit. No Studio Play ran in this chat and no Play claim is made. Another chat
("Pickaxe Contact Pose Fix") landed the pass 337 contact/bloom work (`c383d101`); this pass
keeps its files untouched and works only on the hit/gate/timing/refusal/config side and tests.
`docs/R6-ACCEPTANCE.md` rows 7 and 10 stay OPEN.

Started from the four pass 335 open problems:
1. A fresh server's first swing could be refused as cooldown for the first ~0.9 s.
2. `Config.picks` had only two tier names, so `Pick` 3+ refusals read generic `better pick`.
3. The reach refusal printed `13.0` next to `reach is 13` for a 13.01 refusal.
4. The contact study main text still carried pre-audit numbers beside the pass 334 corrections.

All four are fixed with the smallest honest source or doc change. No locked pose, grip, timing,
contact pose or bloom value changed, and no movement, `RusticShapes.luau`, `SAVE-LOCK.md`,
`BOARD-BOOFY.md`, parked chibi/mine or Studio file was touched.

## Round log

### Round 01 - Tree, rebase, scope and suite baseline
**Roasted:** pulled `origin/main` first and rebased onto `842eb61e` (includes pass 337
`c383d101`, pickaxe pass 5 rounds, movement pass 8/9, map pass 11). A `luau` binary is in
`.tools/luau`, so the real Luau specs execute. Baseline full suite before edits: 2499 tests, `Ran 2499 tests`,
`FAILED (failures=20, skipped=14)`: the two named pre-existing failures
(`test_every_push_posts` older headingless pushes, `test_standing_rules` `BOARD-BOOFY.md`
silence, both off-limits here), 17 map pass 4/5/7/8/9 specs that only fail when Luau is
installed, and our own pass 335 round 19 test counting a BUCK handoff heading that mentions
"pickaxe 335" as a second pass 335 heading. Focused pickaxe tests before edits pass apart from
that one test.
**Fixed:** none in this round.
**Verified:** TEST ONLY. Rebase up to date at `842eb61e`; pass 337 contact/bloom files
(`PickaxeSwing.faceAim`, `PickaxeJuice.flash = false`) present and not touched by this pass; no
Studio Play pass.
**New problems:** none from the tree; the 17 map spec failures and the two named failures are
recorded and left to their owners.

### Round 02 - Pass 335 fixes stay in place
**Roasted:** re-read the pass 335 source edits and re-ran the real modules. `PickaxeSwing`
still has `CLOCK_EPS = 1e-6` on the contact and length comparisons; `PickaxeHit.powerOf` still
uses `if not n or not (n >= 1) then` so NaN clamps to 1; `PhysicalMining` still takes
`REACH = PickaxeHit.REACH` and calls `PickaxeHit.inRange` / `powerMeets`. Real Luau check:
13 studs in arc hits, 13.01 refused, tier 2 is short of 3, NaN power is 1.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round02_pass335_fixes_stay_in_place` runs real `PickaxeHit` and
`PickaxeClip` code.
**New problems:** none.

### Round 03 - Fresh server first-swing cooldown refusal (fix)
**Roasted:** reproduced the pass 335 fault in `PhysicalMining.strike`: `lastSwing[player] or 0`
made a fresh player look like they swung at clock 0, so at `os.clock() = 0.02` the first swing
was refused as `0.88 s of 0.90 s left` on a fresh server. Fixed by reading the stored value
only when it exists: `local last = lastSwing[player]` and `if last and now - last < tool.gap
then`. A first swing at 0.02 s now lands and sets `MineStr` 1 with no refusal; the next click
0.2 s later is refused with the unchanged `the pick is still on cooldown, 0.70 s of 0.90 s
left`; at 0.92 s a new swing lands `MineStr` 2.
**Fixed:** `projects/hidden-gems-beta/src/server/PhysicalMining.luau` cooldown gate is
nil-safe.
**Verified:** TEST ONLY. `test_round03_fresh_server_first_swing_has_no_cooldown_fix` runs the
real headless `PhysicalMining.strike`.
**New problems:** none.

### Round 04 - Clock zero still arms the cooldown
**Roasted:** checked the edge where the first swing happens at exactly `os.clock() = 0`. In
Luau `0` is truthy, so storing `lastSwing[player] = 0` still arms the cooldown after the first
swing; the new `if last and ...` gate does not mistake it for nil. Real headless check: first
swing at clock 0 lands `MineStr` 1; a click at 0.05 is refused with `the pick is still on
cooldown, 0.85 s of 0.90 s left`; at 0.90 a new swing lands `MineStr` 2.
**Fixed:** none (edge verification of the round 03 fix).
**Verified:** TEST ONLY. `test_round04_clock_zero_still_arms_cooldown`.
**New problems:** none.

### Round 05 - Cooldown gate position and refused swings stay free
**Roasted:** checked the cooldown gate still sits before both the ore node path and the seam
lookup (`local last = lastSwing[player]` before `oreNodeNear` and before `nearestSeam`), and
`lastSwing[leaving] = nil` still clears the clock on player leave. Real headless check: a
fresh player's tier refusal at 0.10 s leaves no cooldown; lowering the seam `Pick` to 1 at the
same 0.10 s lands `MineStr` 1, proving a refusal spends neither the swing nor the clock.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round05_fresh_refusal_does_not_spend_the_swing` checks source
order and real headless behavior.
**New problems:** none.

### Round 06 - `Config.picks` names all eight ladder tiers (fix)
**Roasted:** `Config.picks` was `{ 'Starter pick', 'Guild pick' }`, so any seam with `Pick` 3
or more fell through to the generic `better pick` line. `Config.picks` now lists all eight
tier names: `Starter pick`, `Guild pick`, then the six `PickaxeLadder.rows` names `Copper
Pickaxe`, `Iron Pickaxe`, `Gold Pickaxe`, `Crystal Pickaxe`, `Obsidian Pickaxe`, `Uranium
Pickaxe`. Real Luau runs of `Config` + `PickaxeLadder`: 8 entries, tiers 3-8 equal the ladder
row names, tier 9 stays nil for the generic fallback. Because `Iron` and `Obsidian` start with
a vowel sound, `PhysicalMining.strike` and `MiningService` add the `an` article for those two
while keeping the original `string.format("This seam needs a %s.", Config.picks[need] or
"better pick")` line and the `This seam needs a ` prefix pinned by older tests.
**Fixed:** `projects/hidden-gems-beta/src/shared/Config.luau` eight tier names;
`PhysicalMining.luau` and `MiningService.luau` article override for Iron and Obsidian.
**Verified:** TEST ONLY. `test_round06_config_picks_names_all_eight_tiers_fix` loads real
`Config` and `PickaxeLadder` in Luau.
**New problems:** `Config.picks` names 3-8 copy `PickaxeLadder.rows` names rather than derive
them; the new test pins the alignment so drift fails loudly.

### Round 07 - Tier refusal names the needed pick (fix)
**Roasted:** ran the real headless strike across the tier table: tier 2 stone on `Pick` 3 gives
`This seam needs a Copper Pickaxe.`; wood on `Pick` 4 gives `This seam needs an Iron Pickaxe.`;
`Pick` 5 gives `Gold Pickaxe`, `Pick` 6 `Crystal Pickaxe`, `Pick` 7 `an Obsidian Pickaxe`,
`Pick` 8 `a Uranium Pickaxe`, `Pick` 2 keeps `a Guild pick`, `Pick` 9 keeps the generic `a
better pick`, and a gold tier-5 pick lands one hit on a `Pick` 5 seam. Refusals write the same
line to `HG_LastRefusal` and `BETA_Toast` and leave the seam untouched.
**Fixed:** source fix from round 06; tests cover every tier name and the exact-tier landing.
**Verified:** TEST ONLY. `test_round07_tier_refusal_names_the_needed_pick_fix` runs real
headless `PhysicalMining.strike`.
**New problems:** none.

### Round 08 - Tier refusal leaves the seam and gate clean
**Roasted:** checked a `Pick` 5 seam refused with a wood pick at fresh clock 0.25 s: `MineStr`,
`Mine_HitWall` and `Mine_SwingAt` stay nil, the toast/refusal is `This seam needs a Gold
Pickaxe.`, and lowering `Pick` to 1 lets the same clock land `MineStr` 1. A click 0.1 s later
is refused with the normal `the pick is still on cooldown, 0.80 s of 0.90 s left`, proving the
fresh-server fix does not weaken the normal gap.
**Fixed:** none (verification of rounds 03 and 06 together).
**Verified:** TEST ONLY. `test_round08_tier_refusal_leaves_seam_and_gate_clean`.
**New problems:** none.

### Round 09 - MiningService prompt shares the tier names and article rule
**Roasted:** the legacy prompt path in `MiningService.onPrompt` formats its own toast from
`Config.picks`; it now uses the same `an` rule for Iron and Obsidian as the strike path. The
source still uses `Config.picks[need]` and the existing `PhysicalMining` pin line is unchanged.
A real mismatch was found in that path and logged, not edited: `MiningService.onPrompt` gates
on `(profile.pick or 1) < need` (saved profile level) while `PhysicalMining.strike` gates on
the equipped tool `Tier` / `BETA_Pick` through `PickaxeHit.powerMeets`; a player with a saved
pick lower than the equipped tool could be refused at the prompt while the strike would land
(or the reverse for a raw 0 profile level).
**Fixed:** `MiningService.luau` article rule only; the profile-vs-tool gate is recorded.
**Verified:** TEST ONLY. `test_round09_mining_service_prompt_uses_the_same_names` checks both
source paths and the Config names from round 06.
**New problems:** prompt tier check uses `profile.pick` instead of the equipped tool tier
that `PhysicalMining.strike` uses; needs owner/stream call on which is authoritative.

### Round 10 - Reach refusal prints the real distance (fix)
**Roasted:** `nearestSeam` formatted the refusal with `%.1f`, so a 13.01 seam printed `is 13.0
studs away, reach is 13`. Changed to `%.2f`. Real headless check: 13.01 reads `nearest seam
Seam_at1301 is 13.01 studs away, reach is 13 (aim 0.00,0.00,-1.00)`; 13.256 reads `13.26
studs away`; a seam at exactly 13.00 still lands. The `13.00` edge still rounds at two
decimals if a seam sits at 13.0001, which is the accepted limit of fixed-decimal text.
**Fixed:** `projects/hidden-gems-beta/src/server/PhysicalMining.luau` reach refusal format
`%.1f` -> `%.2f`.
**Verified:** TEST ONLY. `test_round10_range_refusal_precision_fix` runs real headless
`PhysicalMining.strike` and pins the source format.
**New problems:** none beyond the two-decimal rounding note.

### Round 11 - Other refusal texts stay unchanged
**Roasted:** verified the behind-swing refusal still reads `nearest seam Seam_back is behind
the swing, 4.0 studs away (aim 0.00,0.00,-1.00)`; the `Pick` 2 refusal still reads `This seam
needs a Guild pick.` on refusal and toast; the cooldown refusal after a landed fresh swing
still reads `the pick is still on cooldown, 0.80 s of 0.90 s left`. Only the reach precision
and the tier names changed.
**Fixed:** none (regression guard).
**Verified:** TEST ONLY. `test_round11_other_refusal_texts_stay_unchanged` runs real headless
`PhysicalMining.strike`.
**New problems:** none.

### Round 12 - Contact study main text now matches the pass 334 audit (fix)
**Roasted:** the study main text still carried the pre-audit numbers next to the pass 334
corrections: minimum `3.03` studs (raw is `3.10`, corrected `3.03`), seam hit `3.04` above sole
(raw proof `3.09`, calibrated model `2.984`), shoulder `0.50` ahead of the hip (actual `0.426`
ahead and `0.565` up), target plane `2.37` (actual `2.444`), crouch `2.8` (actual `2.01`), and
crouch-1.5 separation `2.70` (actual `2.80`). Updated those main-text lines to carry both raw
and corrected values; the historical pass 334 audit table and the later pass 337 section keep
their own record untouched.
**Fixed:** `docs/PICKAXE-CONTACT-STUDY.md` main text corrections only.
**Verified:** TEST ONLY. `test_round12_contact_study_main_text_uses_pass334_numbers` and
`test_round13_pass334_corrections_recomputed`.
**New problems:** none.

### Round 13 - Pass 334 corrections recomputed independently
**Roasted:** recomputed the study corrections in Python from the documented proof geometry:
raw row-7-target to seam-hit distances `3.104 / 3.206 / 3.608` at lateral `0.80 / 0 / 2.64`
minus the `-0.07` correction gives `3.034 / 3.136 / 3.538` (`3.03 / 3.14 / 3.54`); seam height
`5.09 - 2.00 = 3.09` raw and `2.9444 + 0.04 = 2.9844` model; shoulder pivot after `Rx(8)
Ry(30)` is `0.426` aheadF and `0.565` up; gap `2.444`; room `0.863`; crouch `2.006`; crouch
1.5 separation `2.80` > `2.592`. All match the corrected main text and the pass 334 audit.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round13_pass334_corrections_recomputed`.
**New problems:** none.

### Round 14 - Pass 337 contact/bloom work untouched
**Roasted:** checked this pass did not touch any contact pose or bloom file: `PickaxeSwing`
still has `flatAimYaw`, `faceAim` and `HG_SwingFaceYaw`; `PickaxeJuice` keeps `flash = false`;
the pass 337 test file is present; our edits are confined to `PhysicalMining.luau`,
`MiningService.luau`, `Config.luau`, the contact study main text and tests.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY. `test_round14_pass337_contact_and_bloom_work_untouched`.
**New problems:** none.

### Round 15 - Locked pose and grip values untouched
**Roasted:** re-read `PickaxeClip` and `Pickaxe`: stage keys `strikeKey(4, 60, 0, -45, 0)`,
`strikeKey(7, -30, -40, -45, 30)`, `strikeKey(12, -30, 0, -65, 30)`, diagonal rolls `+55 /
-55`, root cap 8, pitch cap 95, 30 fps, 20 frames, contact frame 7, contact time 7/30, pattern
frames `{ 7, 7, 7 }`, hold `{ 0, 0, 0 }`, next `{ 2, 3, 1 }`, wrist rows, locked grip `0` out
/ `45` forward and `GRIP_FROM_BUTT_M = 0.10` are all unchanged. The hit source still reads no
`HG_Head`, `headEnd` or `pickHead`.
**Fixed:** none (verification).
**Verified:** TEST ONLY. `test_round15_locked_pose_and_grip_values_untouched`.
**New problems:** none.

### Round 16 - Forge hit gate still verified by real Luau
**Roasted:** ran real `PickaxeHit` + `PickaxeClip` in Luau: reach 13 lands and 13.0001
refuses; facing 0.1 is refused and 0.1000001 accepted; explicit reach `"25"` is read; power
`(3,3)` meets and `(2,3)` misses; `powerOf("garbage")`, `0` and NaN clamp to 1; `canHit`
reports `"range"` before `"power"` and `"hit"` at the edge; contact frame 7 at `7/30` s.
**Fixed:** none (regression guard after the gate/refusal edits).
**Verified:** TEST ONLY. `test_round16_forge_hit_gate_still_verified_real_luau`.
**New problems:** none.

### Round 17 - Existing test pins aligned
**Roasted:** updated the pass 335 test expectations for the two changed texts (`13.01` with
two decimals, `Copper Pickaxe` for `Pick` 3) and fixed its round 19 topic filter so a BUCK
handoff heading that mentions "pickaxe 335" is not counted as the pass 335 audit heading. The
older source pins for `This seam needs a %s.` and `Config.picks[need] or "better pick"` still
match because the article override sits beside them.
**Fixed:** `scripts/test/test_pickaxe_pass335.py` expected strings and topic filter;
`scripts/test/test_pickaxe_pass7_round07.py` old source pin updated from
`local since = now - (lastSwing[player] or 0)` to the nil-safe `local last = lastSwing[player]`
form; new `scripts/test/test_pickaxe_pass336.py` carries 20 tests.
**Verified:** TEST ONLY. Pass 335 and 336 focused tests plus `test_bare_hands`,
`test_pickaxe_forge_hit` and `test_map_pass3_round12` pass.
**New problems:** none.

### Round 18 - Report, feed, ledger and count mirror
**Roasted:** added this report (`docs/PICKAXE-AUDIT-PASS336.md`, 20 TEST ONLY rounds), a
`PROOF-LEDGER.md` row `pickaxe clip 8860 | 9 | Pass 336 ... | pending | TEST ONLY`, a pass 336
feature and not-proven row in `projects/hidden-gems/progress.json`, appended the pass 336
record to `docs/PICKAXE-SWING-BLOCKER.md`, posted the board heading and refreshed the README
and feed test-count mirror with `scripts/maintain.py --write --ack-source --tests 2631`.
Earlier pass 337, 335, movement and map reports were not overwritten.
**Fixed:** report, feed, ledger, blocker record and count mirror.
**Verified:** TEST ONLY. `test_round18_report_feed_ledger_and_count_mirror`,
`proof_ledger.py --check` and `maintain.py --check --tests 2631`.
**New problems:** none.

### Round 19 - Board heading keeps the claim and older headings
**Roasted:** posted the pass 336 heading with `python3 scripts/post_heading.py --from BUCK
--topic "claim holds; ..."`; it adds one heading and loses no older heading. The pass 337
contact heading, the pass 335 Forge heading and the movement pass 6 heading remain;
`SAVE-LOCK.md`, `BOARD-BOOFY.md` and `plans/BOOFY-CLAIM.md` were not edited.
**Fixed:** board heading.
**Verified:** TEST ONLY. `test_round19_board_heading_keeps_the_claim_and_older_headings`.
**New problems:** none.

### Round 20 - Close-out, full suite and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo-side and TEST ONLY; no Studio Play
ran here. Four real fixes: fresh server cooldown gate ignores a missing last swing (round 03);
`Config.picks` names all eight tiers with the Iron/Obsidian article rule (round 06);
reach refusal prints two decimals so 13.01 reads 13.01 (round 10); contact study main text now
matches the pass 334 corrections (round 12). Focused pass 336 tests: 20 pass. After the final
rebase onto fast-moving origin/main `8231eeb9` (movement Play proof R2 fix, map pass 10/11, movement pass 10, save lock round 14) and the count mirror: `Ran 2631 tests` (134.764 s) with 43 failures and 14 skipped on the raw
run. Two were `test_count_mirror` on the stale 2611 mirror; they passed after the mirror sync to
2631. The remaining 41 are the two named pre-existing failures (`test_every_push_posts`,
`test_standing_rules`) and 39 map specs (17 map pass 4/5/7/8/9 specs on the earlier base, plus
the map pass 4/5/7/8/9 and map pass 11 round9 specs on this base) that fail under the
`.tools/luau` binary; none is a pickaxe or pass 336 test.
`docs/R6-ACCEPTANCE.md` rows 7 and 10 stay OPEN; the laptop chat's real Play frames against
clip 8860 remain owed. The prediction `~5.14 / ~-0.04 / ~6.39` stays a comparison value only,
not a target, and pass 337's stock-rig model (2.990 / 1.908 / 2.601) stands beside it.

Then rebased onto `b71eea92` (map pass 12, test-only) for the push: mirror updated to 2691 tests; focused pass 336, pass 335, pass 7 round 7 and count_mirror tests pass, maintain and proof ledger checks pass, full suite not rerun after that test-only rebase.

**Fixed:** rounds 03, 06, 10 and 12 source/doc fixes; round 17 test pins; rounds 18/19
report/feed/ledger/blocker/board/count sync.
**Verified:** TEST ONLY. Focused pass 336: 20 pass; focused pickaxe suite passes with Luau;
full suite 2631 tests, 43 failures on the raw run (2 stale count-mirror tests passed after sync,
leaving 41: 2 named pre-existing plus 39 map specs under Luau) and 14 skipped; `maintain.py --check` passes with `--tests 2631`; `proof_ledger.py --check`
passes; `post_heading.py` added one heading with 0 older headings lost.
**New problems:** open debt: (1) rows 7 and 10 of `docs/R6-ACCEPTANCE.md` still need the real
laptop Studio Play read of the contact pose, grip and respawn/re-equip; (2) `MiningService`
prompt tier gate uses `profile.pick` while `PhysicalMining.strike` uses the equipped tool
tier through `PickaxeHit.powerMeets`; logged before editing, owner call needed; (3)
`Config.picks` duplicates six ladder names and is guarded by a test; (4) reach refusal still
rounds at two decimals for a seam inside 13.005; (5) 39 map specs (including map pass 11 round9) fail when the `luau` binary is installed on
`origin/main` `8231eeb9`, up from 17 on the earlier 842eb61e base; they are outside this pickaxe
pass and left to their owners.
