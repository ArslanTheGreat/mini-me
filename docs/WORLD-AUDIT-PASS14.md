# WORLD-AUDIT-PASS14 - world / walk-around lane, Pass 14

Pass 14 of the world / walk-around lane, starting from newest fetched main (`e9c6194d`, after pass 13 close). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish. `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, prompts, travel doors, seam floor and rush, lighting, guide/cards, photo mode, gear, wallet and claim. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical (map-only branches kept), records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass14/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 14 vs passes 1 to 13:** every round names a fresh fault and source line not fixed by passes 1 to 13. Pass 14 covers WalletLogic.add and spend raw stored balance, SprintBar MAX_SECONDS config, FindGround ignore list, DayCycle.setHour hour type, PhotoHelper.releaseCamera saved camera type, MoodLight.tone non-finite channels, HudClient.read value type, HudClient.placeStrip resources field, TravelDoorsClient bindCamera signal method, PhotoHelper.floorUnder finite heights, PhotoModeClient.show non-table record, VillageReveal show grade list, AreaLight seam core position, Claim.collect player and plot, GuidePanel and GearPanel bindCamera signal method, Landing.start player Instance, RusticLook flicker invalid entry and Landing.flashFor player Instance.

## Round 1 - WalletLogic.add

- **Fault / gap:** add() added to (wallet[kind] or 0) and returned wallet[kind], so a string stored value errored the arithmetic and NaN or infinity came back out of a typed number.
- **Fix:** add() now sanitizes the stored balance to a finite non-negative number before adding, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2304e10e`.

## Round 2 - WalletLogic.spend

- **Fault / gap:** spend() compared and subtracted the raw wallet[kind], so a string stored value errored the comparison and a NaN stored value passed the overdraw check.
- **Fix:** spend() now rejects a non-number, NaN, infinite or negative stored balance before the cost check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2304e10e`.

## Round 3 - SprintBar.MAX_SECONDS

- **Fault / gap:** MAX_SECONDS read SprintStamina.CONFIG.sprintSeconds straight away, so a missing config or a non-finite value made math.clamp fail in the bar update.
- **Fix:** MAX_SECONDS now requires a finite positive number from the config, else 8.0, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2304e10e`.

## Round 4 - FindGround.solidGroundAt

- **Fault / gap:** solidGroundAt passed ignore straight to FilterDescendantsInstances, so a non-table ignore value broke the ground probe.
- **Fix:** solidGroundAt now replaces a non-table ignore with an empty list before the box query, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2304e10e`.

## Round 5 - DayCycle.setHour

- **Fault / gap:** setHour passed any hour value to tonumber, so a table or boolean hour errored before the finite clamp.
- **Fix:** setHour now maps a non-number, non-string hour to 12 before tonumber, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2304e10e`.

## Round 6 - PhotoHelper.releaseCamera

- **Fault / gap:** releaseCamera restored _G.HG_CAM_TYPE straight into cam.CameraType, so a non-enum saved value errored the release.
- **Fix:** releaseCamera now restores the saved camera type only when it is an EnumItem and not Scriptable, else falls back to Custom, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 7 - MoodLight.tone

- **Fault / gap:** tone computed luma and scale from raw channels, so a NaN or infinite channel returned a broken Color3.
- **Fix:** tone now returns black for NaN or infinite channels after the Color3 type check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 8 - HudClient.read

- **Fault / gap:** read passed any attribute or leaderstat value to tonumber, so a boolean or table value errored the HUD refresh.
- **Fix:** read now converts only number or string values before the finite check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 9 - HudClient.placeStrip

- **Fault / gap:** placeStrip handed p.resources straight to H.pinLeft, so a malformed resources field errored the layout bind.
- **Fix:** placeStrip now replaces a non-table resources field with an empty table before pinLeft, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 10 - TravelDoorsClient.bindCamera

- **Fault / gap:** bindCamera called camera:GetPropertyChangedSignal without checking the method, erroring on a minimal camera.
- **Fix:** bindCamera now checks camera.GetPropertyChangedSignal before connecting ViewportSize, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 11 - PhotoHelper.floorUnder

- **Fault / gap:** floorUnder used raw fromY and fallbackY in the ray origin and fallback return, so a NaN or infinite height produced a broken camera point.
- **Fix:** floorUnder now coerces non-finite fromY to 0 and non-finite fallbackY to fromY before the raycast, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `aafe5fdd`.

## Round 12 - PhotoModeClient.show

- **Fault / gap:** show read record.kind on every hidden entry, so a malformed record errored the restore pass.
- **Fix:** show now skips non-table records before reading Parent or kind, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `0529926a`.

## Round 13 - VillageReveal.show

- **Fault / gap:** show looped ipairs(Config.gradeNames) and read #Config.gradeNames raw, so a malformed grade list errored the reveal card.
- **Fix:** show now falls back to an empty table when Config.gradeNames is not a table, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `0529926a`.

## Round 14 - AreaLight.start

- **Fault / gap:** Light.start summed seam core Positions without a finite check, so one malformed core poisoned the bottom tier anchor and raycast.
- **Fix:** Light.start now skips non-finite seam_vault positions before summing, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `0529926a`.

## Round 15 - Claim.collect

- **Fault / gap:** collect read plot.owner and player.UserId straight away, so a nil player or malformed plot errored the public collect call.
- **Fix:** collect now returns false unless player is an Instance and plot is a table before the owner check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `0529926a`.

## Round 16 - GuidePanel.bindCamera

- **Fault / gap:** bindCamera called camera:GetPropertyChangedSignal without checking the method, erroring on a minimal camera.
- **Fix:** bindCamera now checks camera.GetPropertyChangedSignal before connecting ViewportSize, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `84914163`.

## Round 17 - GearPanel.bindCamera

- **Fault / gap:** bindCamera called camera:GetPropertyChangedSignal without checking the method, erroring on a minimal camera.
- **Fix:** bindCamera now checks camera.GetPropertyChangedSignal before connecting ViewportSize, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `84914163`.

## Round 18 - Landing.start

- **Fault / gap:** start indexed player.Character and watched[player] with no Instance check, so a nil or malformed player errored the landing watch.
- **Fix:** start now returns nil and no player unless player is an Instance before touching watched, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `84914163`.

## Round 19 - RusticLook.flickerStart

- **Fault / gap:** the flicker heartbeat wrote l.light.Brightness for every stored entry, so a malformed or destroyed light entry errored the flicker pass.
- **Fix:** flickerStart now skips non-table, missing-light or parentless entries before writing Brightness, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `84914163`.

## Round 20 - Landing.flashFor

- **Fault / gap:** flashFor called player:SetAttribute without an Instance check, so a nil or malformed player errored the health flash.
- **Fix:** flashFor now returns nil unless player is an Instance before the pulse check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass14_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-13:** pass 14 fresh fault; no earlier pass guarded this line.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `84914163`.

## Close-out - 20 of 20 pass 14 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first (`scripts/test/test_world_pass14_roundNN.py`), a BETA fix synced to the map copy (BETA and map copies byte-identical for all 16 changed files; GuidanceHud, HudLayout and FieldBag keep their map branches untouched; Client/Top TravelDoorsClient keeps its map-only branch), a focused test to green, a `world pass 14` ledger row with the real rebased commit hash, proof under `captures/world-audit-pass14/round-NN/` (report.md, evidence.json, checks.log) and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Fix commits after rebase: R1-R5 `2304e10e`, R6-R11 `aafe5fdd`, R12-R15 `0529926a`, R16-R20 `84914163`; proof commits `a37b680c` and `86f65918`; claim heading `63367ba1`. Started from newest fetched main `e9c6194d`, rebased on pickaxe pass 43 `e9478e41` keeping both sides of BOARD-BUFFY.md.
- **Scope and new vs passes 1 to 13:** every round section above names its own new fault. No two rounds share a fault and none repeats a pass 1 to 13 round. No stale pin in the world lane needed an edit this pass; the one world-family failure on main (`test_world_pass3_round19` TalkBox viewport pin) is outside pass 14 scope and was reported, not edited.
- **Outside-lane stale pins reported, not edited:** `test_world_pass3_round19` (TalkBox viewport pin), plus the pre-existing map pass 26 SeamRush pins (`test_map_pass26_round1/2/3`) whose source guards are not on main.
- **Checks:** focused pass 14 rounds 20 OK (all 20 failed first on old source); focused world suite 364 tests with 1 outside-lane failure (`test_world_pass3_round19` TalkBox viewport pin); 16 changed BETA/map pairs byte-identical; `queue_check.py` QUEUE OK; `proof_ledger.py --check` PLAY FRAME 0, PC ONLY 4, TEST ONLY 2916; full suite `Ran 6142 tests FAILED (failures=10, skipped=1836)` with 0 pass 14 failures (2 count mirror, 4 map pass 26 SeamRush pins, map pass 4 round 6, pickaxe feel pass 2 round 15, stamina, world pass 3 round 19), all outside lane and reported, not edited; logs in `captures/world-audit-pass14/final-check/`. Count mirror not written because the suite is not green.
