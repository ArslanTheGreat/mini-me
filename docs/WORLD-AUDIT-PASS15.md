# WORLD-AUDIT-PASS15 - world / walk-around lane, Pass 15

Pass 15 of the world / walk-around lane, starting from newest fetched main (`d6a69f93`, after movement pass 42 close). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish. `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: DayCycle, Claim, GuidePanel, SeamRush, RusticLook, Landing, WalletLogic, AreaLight, TravelDoorsClient, PhotoHelper, PhotoModeClient, VillageReveal, GearPanel and HudClient. Each round wrote a failing test first, made a real fix, ran the focused test to green, synced the map copy byte-identical, recorded the round here, added a `docs/PROOF-LEDGER.md` row, recorded proof under `captures/world-audit-pass15/round-NN/`, posted a `FROM: BUCK` `claim holds;` heading, and pushed to `main`.
- **New in pass 15 vs passes 1 to 14:** every round names a fresh fault and source line not fixed by passes 1 to 14. Pass 15 covers DayCycle start heartbeat HOLD attribute type, Claim.claim claimPrompt field, Claim.bestGirl collection and GIRLS tables, Claim.bestGem profile.cores table, GuidePanel.draw Config.gradeNames and row.girls tables, SeamRush.start PAY print values, RusticLook.flicker stored phase values, Landing.client and countDeath player Instance, WalletLogic.add and spend invalid amount returned balance, AreaLight.Light.check host position, TravelDoorsClient.selectPrompt prompt type, PhotoHelper.holdCamera camera target, PhotoModeClient.show saved distance enum, VillageReveal.show Config.tierWeights table, GearPanel.screenWidth and GuidePanel.fit ViewportSize type, and HudClient.pop button Instance.

## Round 1 - DayCycle.start heartbeat HOLD attribute type

- **Fault / gap:** the heartbeat passed the raw HG_HoldHour workspace attribute to tonumber, so a table or boolean attribute errored every tick instead of ignoring the hold.
- **Fix:** the heartbeat reads the raw attribute, rejects a non-number and non-string value as nil, then calls tonumber; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e5e2f3d0`.

## Round 2 - Claim.claim claimPrompt field

- **Fault / gap:** claim set plot.claimPrompt.Enabled = false directly, so a plot table without a claim prompt errored the public claim call after the owner check.
- **Fix:** claim now checks plot.claimPrompt before disabling it, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 3 - Claim.bestGirl collection and GIRLS tables

- **Fault / gap:** bestGirl wrapped DeepWell.state in pcall but then iterated DeepWell.GIRLS and indexed state.collection raw, so a missing collection or girls list errored the shelf refresh.
- **Fix:** bestGirl now requires state, state.collection and DeepWell.GIRLS to be tables and skips a non-table girl entry, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 4 - Claim.bestGem profile.cores table

- **Fault / gap:** bestGem rejected only a missing or false cores field, so a string or number cores value reached ipairs and errored the shelf refresh.
- **Fix:** bestGem now requires profile and profile.cores to be tables, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 5 - GuidePanel.draw Config.gradeNames table

- **Fault / gap:** draw indexed Config.gradeNames[row.tier] raw, so a missing or malformed grade list errored the guidebook page build.
- **Fix:** draw now normalizes Config.gradeNames to a table before the row loop, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 6 - GuidePanel.draw row.girls table

- **Fault / gap:** draw looped ipairs(row.girls) for every guide row, so a malformed girls field errored the whole page instead of drawing an empty row.
- **Fix:** draw now normalizes row.girls to a table before the girls loop, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 7 - SeamRush.start PAY print values

- **Fault / gap:** the ready print read SeamRush.PAY.timber, dark and vault raw and passed them to %d, so a rushPay table missing a key or holding a non-number errored the end of start.
- **Fix:** start now reads each pay value through a finite-number helper with the 30 fallback before the print, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 8 - RusticLook.flicker stored phase values

- **Fault / gap:** flicker stored raw base, speed and phase, so a non-number or non-finite value errored the flicker heartbeat arithmetic every third frame.
- **Fix:** flicker now sanitizes base, speed and phase to finite numbers before storing the light entry, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 9 - Landing.client player Instance

- **Fault / gap:** client read player.Character with no Instance check, so a nil or malformed player errored the client flash wiring instead of returning.
- **Fix:** client now returns nil and no player unless player is an Instance before reading Character, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 10 - Landing.countDeath player Instance

- **Fault / gap:** countDeath called profile(player) and player:SetAttribute with no Instance check, so a nil or malformed player errored the death count instead of returning 0.
- **Fix:** countDeath now returns 0 unless player is an Instance before reading the profile, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 11 - WalletLogic.add invalid amount returned balance

- **Fault / gap:** the invalid amount branch of add returned wallet[kind] raw, so a string stored value came back from a typed number return.
- **Fix:** add now sanitizes the stored balance to a finite non-negative number and floors it before returning it, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 12 - WalletLogic.spend invalid amount returned balance

- **Fault / gap:** the invalid amount branch of spend returned wallet[kind] raw, so a string stored value came back from a typed number return.
- **Fix:** spend now sanitizes the stored balance to a finite non-negative number and floors it before returning it, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 13 - AreaLight.Light.check host position

- **Fault / gap:** Light.check raycast from d.Position raw and computed distance from it, so a host entry with a NaN or infinite Position poisoned the rig check instead of turning the light off.
- **Fix:** Light.check now skips a non-finite host position and turns its light off before the raycast, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 14 - TravelDoorsClient.selectPrompt prompt type

- **Fault / gap:** selectPrompt stored any value as selectedPrompt and refreshPrompt read Parent and Enabled straight away, so a malformed prompt errored the prompt selection.
- **Fix:** selectPrompt now clears a non-nil non-Instance prompt to nil before refreshPrompt, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 15 - PhotoHelper.holdCamera camera target

- **Fault / gap:** the RenderStepped handler accepted any truthy _G.HG_CAM and called CFrame.lookAt(t.pos, t.look), so a malformed camera target errored every frame.
- **Fix:** holdCamera now requires a table target with Vector3 pos and look before the camera write, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 16 - PhotoModeClient.show saved distance enum

- **Fault / gap:** show assigned record.distance straight to DisplayDistanceType, so a malformed saved distance errored the restore pass instead of restoring None.
- **Fix:** show now replaces a non-EnumItem record.distance with None before assigning DisplayDistanceType, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 17 - VillageReveal.show Config.tierWeights table

- **Fault / gap:** show read #Config.tierWeights raw in the clamp and the tier line, so a missing or malformed tier weight list errored the reveal card.
- **Fix:** show now normalizes Config.tierWeights to a table with at least one entry before the clamp and the tier line, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 18 - GearPanel.screenWidth camera.ViewportSize type

- **Fault / gap:** screenWidth indexed camera.ViewportSize.X with no Vector2 check, so a camera object with a missing or malformed ViewportSize errored panel layout at load.
- **Fix:** screenWidth now requires camera and a Vector2 ViewportSize before reading X, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 19 - GuidePanel.fit camera.ViewportSize type

- **Fault / gap:** fit read viewport.X and viewport.Y with no Vector2 check, so a camera object with a missing or malformed ViewportSize errored the panel fit.
- **Fix:** fit now replaces a non-Vector2 viewport with Vector2.new(360, 640) before the size math, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Round 20 - HudClient.pop button Instance

- **Fault / gap:** pop called button:FindFirstChildOfClass with no Instance check, so a malformed or destroyed button entry errored the press pop.
- **Fix:** pop now returns unless button is an Instance before finding the UIStroke, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass15_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-14:** pass 15 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `ca44a866`.

## Close-out - 20 of 20 pass 15 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first (`scripts/test/test_world_pass15_roundNN.py`), a BETA fix synced to the map copy (all 14 changed BETA/map pairs byte-identical; GuidanceHud, HudLayout and FieldBag map branches untouched), a focused test to green, a `world pass 15` ledger row with the real rebased commit hash, proof under `captures/world-audit-pass15/round-NN/` (report.md, evidence.json, checks.log) and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Fix commits after rebase: R1 `e5e2f3d0`, R2-R20 `ca44a866`; proof/close commit follows.
- **Scope and new vs passes 1 to 14:** every round section above names its own new fault. No two rounds share a fault and none repeats a pass 1 to 14 round.
- **Own-lane stale pins updated (all with a source-commit comment):** `scripts/test/test_day_cycle.py` and `scripts/test/test_world_pass9_round19.py` for the R1 DayCycle heartbeat HOLD type guard (source `e5e2f3d0`); `scripts/test/test_world_pass8_round19.py` for the R17 VillageReveal tierWeights guard (source `ca44a866`). No test was weakened or deleted.
- **Outside-lane stale pins reported, not edited:** `scripts/test/test_world_pass3_round19.py` (`test_viewport_width_and_height_are_finite`, TalkBox viewport pin) and the pre-existing full-suite failures outside the world lane.
- **Checks:** focused pass 15 rounds 20 OK (all 20 failed first on old source); world pass 1-15 suite `Ran 384 tests OK`; 14 changed BETA/map pairs byte-identical; `queue_check.py` `QUEUE OK`; `proof_ledger.py --check` `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3036 rows` (exit 0); full suite `Ran 6303 tests in 114.496s FAILED (failures=8, errors=1, skipped=1836)` with 0 pass 15 failures, all failures outside the world lane (2 count mirror, `test_movement_pass24` handoff pin, and 6 pickaxe/ore stale pins: `test_pickaxe_pass9_round15`, `test_ore_grades`, `test_pickaxe_pass335` round 19 board heading, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`), reported not edited. Count mirror not written because the full suite is not green. Logs in `captures/world-audit-pass15/final-check/checks.log`.
