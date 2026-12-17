# MAP-AUDIT-20 pass 15 plan (2026-12-17)

Pass 15 is the next free map pass after `docs/MAP-AUDIT-PASS14.md`; no `PASS15` file existed on current `main` at start. It has 20 fresh rounds; none repeats a pass 6 to pass 14 round. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

Pass 15 leaves the pickaxe-side stale pins (`test_map_pass3_round20` 3 failures and `test_round17_audit` popFlash 1 failure) untouched and records a short note for the pickaxe stream on `BOARD-BUFFY.md`. The movement-side `MovePoseRunner` HL/LM parity mismatch and movement count mirror are also left untouched. No Boofy read-only file, protected R6 body or movement file, no pickaxe source and no `SAVE-LOCK.md` or place save/publish was touched; breach `180ace49` is not reverted.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/HoleGrid.luau`: HoleGrid.start set started = true before destroying and rebuilding HG_HoleGrid, so a throw during the build locked the module permanently. | Moved started = true to after the rebuild, before return #holes, filled; a failed build leaves started false and can retry. | `test_map_pass15_round1` 3 tests: source pins the guard before the lookup and started after the rebuild; simulation throws with an old folder, keeps the guard open, then builds once and skips a third call. Studio Play frame owed. |
| 2 | `server/FloorPatch.luau`: FloorPatch.start set started = true before the old-folder destroy and patch loop, so a throw during the build locked retry. | Moved started = true to after the rebuild and print, before the function end. | `test_map_pass15_round2` 3 tests: source pins the guard before the lookup and started after the print; simulation throws during the rebuild, then retries once and skips a third call. Studio Play frame owed. |
| 3 | `server/FindGround.luau`: Ground.start set started = true before clearing and rebuilding HG_FindGround, so a throw during the ground survey locked retry. | Moved started = true to after the survey and _ = IN, before the function end. | `test_map_pass15_round3` 3 tests: source pins the guard before the lookup and started after _ = IN; simulation throws during the build, retries once and skips a third call. Studio Play frame owed. |
| 4 | `server/SeamFloor.luau`: SeamFloor.start set started = true before the old-folder destroy and floor build, so a throw during the build locked retry. | Moved started = true to after the build and print; the no-seam early return still leaves started false. | `test_map_pass15_round4` 3 tests: source pins the guard before the lookup and started after the print; simulation keeps the no-seam refusal, survives a throw, then builds once. Studio Play frame owed. |
| 5 | `server/Hoverboard.luau`: Board.start set started = true before replacing the HGBoard remote and wiring players, so a throw during wiring locked retry. | Moved started = true to after the PlayerRemoving connection at the end of Board.start. | `test_map_pass15_round5` 3 tests: source pins the guard before the old remote and started after PlayerRemoving; simulation throws while connecting, retries and wires once. Studio Play frame owed. |
| 6 | `server/DayCycle.luau`: DayCycle.apply passed a NaN or infinite hour from Heartbeat HG_HoldHour into preset(hour) and a NaN ClockTime write. | Added a tonumber and finite guard at the top of DayCycle.apply after the dark-zone test; invalid hours return false before preset. | `test_map_pass15_round6` 3 tests: source pins the guard before DayCycle.preset(hour); refusal returns false inside that branch; simulation rejects NaN and +/-inf and keeps a valid apply. Studio Play frame owed. |
| 7 | `server/GirlUltimate.luau`: GirlUltimate.fire returned false, no character without updating HG_UltReason, leaving a stale earlier reason on the player. | Set player HG_UltReason to no character in the missing-root branch before returning. | `test_map_pass15_round7` 3 tests: source pins the reason set in the missing-root branch and before the return; simulation replaces a stale reason and clears on a successful fire. Studio Play frame owed. |
| 8 | `server/GirlUltimate.luau`: GirlUltimate.watchWorld read a NaN HG_Fled into seen, so later valid increases never paid because now > NaN was always false. | Normalised the initial HG_Fled with a finite guard and made the watcher ignore non-finite values before updating seen. | `test_map_pass15_round8` 3 tests: source pins the finite initial and the early return before seen = now; simulation ignores NaN/infinity and pays only real increases. Studio Play frame owed. |
| 9 | `client/SprintBar.luau`: SprintBar.update passed NaN stamina or NaN seconds into math.clamp, the fill size and the seconds label format. | Added finite checks after the nil-default reads: bad stamina falls back to 1 and bad seconds to value * MAX_SECONDS. | `test_map_pass15_round9` 3 tests: source pins both finite checks before clamp and format; simulation renders NaN stamina as full and uses fallback seconds for NaN/inf. Studio Play frame owed. |
| 10 | `client/RushHud.luau`: RushHud.drawLine treated any number Rush_Left, including NaN or infinity, as valid and passed math.floor(left) into %d. | Added a finite check for left before math.max and math.floor; non-finite values show 0 seconds. | `test_map_pass15_round10` 3 tests: source pins the finite guard before the floor and the guarded secs expression; simulation turns NaN, infinity and strings into 0 and keeps 45.9 as 45. Studio Play frame owed. |
| 11 | `server/NpcTalk.luau`: NpcTalk.dressModel skipped any model carrying the copied HG_TalkDressed attribute, so a cloned person kept an unwired prompt. | Replaced the attribute-only guard with a weak instance-keyed wired table, set before the mark and prompt creation; the attribute stays for compatibility. | `test_map_pass15_round11` 3 tests: source pins the weak table and instance guard; the dressed mark and prompt order stay; simulation wires a clone once and still skips the original twice. Studio Play frame owed. |
| 12 | `server/SeamRush.luau`: SeamRush.openNow accepted an unknown forced tier, consumed FIRST_SPOT and built a vein with a missing tier row. | Validated tierById(tierId) before freeSpot and return nil with a no-such-tier print when the tier is unknown; removed the dead tier check after freeSpot. | `test_map_pass15_round12` 3 tests: source pins tier validation before freeSpot and buildVein; unknown tier returns nil; simulation keeps FIRST_SPOT for a bad tier and consumes it for a valid tier. Studio Play frame owed. |
| 13 | `shared/Ultimate.luau`: Ultimate.canFire accepted NaN or infinite charge and NaN now, and an infinite readyAt reached string.format with %d. | Added finite charge and readyAt checks in canFire, refused NaN/infinite now while cooling, and kept the normal cooling message for finite clocks. | `test_map_pass15_round13` 3 tests: source pins the charge and clock guards before the format; simulation refuses NaN charge, NaN now and infinite readyAt and keeps ready and 45 s cooldown. Studio Play frame owed. |
| 14 | `shared/WalletLogic.luau`: WalletLogic.add accepted a positive amount below one, floored it to zero and returned true with no balance change. | Floored amount into gain and refused gain <= 0 before adding, matching spend. | `test_map_pass15_round14` 3 tests: source pins gain and the refusal before the add; simulation refuses 0.5 and 0.999 without changing balance and adds whole amounts. Studio Play frame owed. |
| 15 | `shared/GradeLabel.luau`: GradeLabel.number returned NaN for a NaN grade and a NaN index for the letter lookup. | Added a finite guard in the number branch returning 1 before the floor and clamp. | `test_map_pass15_round15` 3 tests: source pins the finite guard before clamp; simulation maps NaN and +/-infinity to 1 and keeps 3 and III as 3. Studio Play frame owed. |
| 16 | `server/TravelDoors.luau`: TravelDoors.joinSource kept NaN from tele.from or SourcePlaceId as the arrival source because NaN is truthy and not equal to zero. | Sanitised tele.from and the SourcePlaceId fallback with finite checks that reset bad values to 0. | `test_map_pass15_round16` 3 tests: source pins both finite resets after their reads; simulation falls back from NaN tele.from to a finite SourcePlaceId and turns both NaN/infinity to 0. Studio Play frame owed. |
| 17 | `client/UndergroundLight.luau`: UndergroundLight.freshAreas accepted published Vector3 boxes with NaN or infinite components and built unusable cave areas. | Added finiteBoxPoint and used it for both box corners; a bad published corner marks allThere false and falls back to CaveLight.measure. | `test_map_pass15_round17` 3 tests: source pins the helper and the finite corner condition; simulation rejects NaN and infinity boxes and accepts a finite box. Studio Play frame owed. |
| 18 | `client/UndergroundLight.luau`: UndergroundLight.leave copied a NaN or infinite HG_Hour attribute into Lighting.ClockTime when leaving a cave. | Extended the hour type check with NaN and +/-infinity guards before writing ClockTime. | `test_map_pass15_round18` 3 tests: source pins the finite condition before the ClockTime write; simulation leaves the clock untouched for NaN/infinity and restores a valid 14; HG_CaveArea still clears. Studio Play frame owed. |
| 19 | `server/AreaLight.luau`: AreaLight.start set started = true before the old-folder destroy and rig build, so a throw during the build locked retry. | Moved started = true to after Light.check() at the end of Light.start; the guard stays before the lights reset and rebuild. | `test_map_pass15_round19` 3 tests: source pins started after the old lookup, the total lights print and Light.check(); simulation throws during the rig build, keeps the guard open, then builds once with 19 lights and skips a third call. Studio Play frame owed. |
| 20 | `shared/GradeLabel.luau`: GradeLabel.of returned the text nan or inf for a non-finite numeric core grade instead of the I fallback. | Added a finite guard in the numeric branch of of that returns I for NaN or +/-infinity. | `test_map_pass15_round20` 3 tests: source pins the finite guard before tostring(math.floor(number)); simulation maps NaN/infinity grades to I and keeps gradeName and finite numeric/string grades. Studio Play frame owed. |

## Pass 15 rules

- Pull `main` and take the next free pass number; pass 15 was free after `docs/MAP-AUDIT-PASS14.md`.
- 20 rounds, each with 3 tests written and failing first against the old source, a real source fix and a `pending` `TEST ONLY` row in `docs/PROOF-LEDGER.md`.
- No round is marked done until real Studio Play frames exist; Studio is unreachable from this cloud chat.
- No round repeats a pass 6 to 14 round; no Boofy read-only file, 5 protected R6 file, movement source or pickaxe source is edited.
- Never save or publish the place; `SAVE-LOCK.md` stays untouched.

## Round record

| round | status | tests | Studio Play frame |
| --- | --- | --- | --- |
| 1 | FIXED test-only | `test_map_pass15_round1` 3 pass | owed |
| 2 | FIXED test-only | `test_map_pass15_round2` 3 pass | owed |
| 3 | FIXED test-only | `test_map_pass15_round3` 3 pass | owed |
| 4 | FIXED test-only | `test_map_pass15_round4` 3 pass | owed |
| 5 | FIXED test-only | `test_map_pass15_round5` 3 pass | owed |
| 6 | FIXED test-only | `test_map_pass15_round6` 3 pass | owed |
| 7 | FIXED test-only | `test_map_pass15_round7` 3 pass | owed |
| 8 | FIXED test-only | `test_map_pass15_round8` 3 pass | owed |
| 9 | FIXED test-only | `test_map_pass15_round9` 3 pass | owed |
| 10 | FIXED test-only | `test_map_pass15_round10` 3 pass | owed |
| 11 | FIXED test-only | `test_map_pass15_round11` 3 pass | owed |
| 12 | FIXED test-only | `test_map_pass15_round12` 3 pass | owed |
| 13 | FIXED test-only | `test_map_pass15_round13` 3 pass | owed |
| 14 | FIXED test-only | `test_map_pass15_round14` 3 pass | owed |
| 15 | FIXED test-only | `test_map_pass15_round15` 3 pass | owed |
| 16 | FIXED test-only | `test_map_pass15_round16` 3 pass | owed |
| 17 | FIXED test-only | `test_map_pass15_round17` 3 pass | owed |
| 18 | FIXED test-only | `test_map_pass15_round18` 3 pass | owed |
| 19 | FIXED test-only | `test_map_pass15_round19` 3 pass | owed |
| 20 | FIXED test-only | `test_map_pass15_round20` 3 pass | owed |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/HoleGrid.luau`

- **Roasted:** HoleGrid.start set started = true before destroying and rebuilding HG_HoleGrid, so a throw during the build locked the module permanently.

- **Fixed:** Moved started = true to after the rebuild, before return #holes, filled; a failed build leaves started false and can retry.

- **Verified:** `test_map_pass15_round1` 3 tests: source pins the guard before the lookup and started after the rebuild; simulation throws with an old folder, keeps the guard open, then builds once and skips a third call. Studio Play frame owed.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/FloorPatch.luau`

- **Roasted:** FloorPatch.start set started = true before the old-folder destroy and patch loop, so a throw during the build locked retry.

- **Fixed:** Moved started = true to after the rebuild and print, before the function end.

- **Verified:** `test_map_pass15_round2` 3 tests: source pins the guard before the lookup and started after the print; simulation throws during the rebuild, then retries once and skips a third call. Studio Play frame owed.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/FindGround.luau`

- **Roasted:** Ground.start set started = true before clearing and rebuilding HG_FindGround, so a throw during the ground survey locked retry.

- **Fixed:** Moved started = true to after the survey and _ = IN, before the function end.

- **Verified:** `test_map_pass15_round3` 3 tests: source pins the guard before the lookup and started after _ = IN; simulation throws during the build, retries once and skips a third call. Studio Play frame owed.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/server/SeamFloor.luau`

- **Roasted:** SeamFloor.start set started = true before the old-folder destroy and floor build, so a throw during the build locked retry.

- **Fixed:** Moved started = true to after the build and print; the no-seam early return still leaves started false.

- **Verified:** `test_map_pass15_round4` 3 tests: source pins the guard before the lookup and started after the print; simulation keeps the no-seam refusal, survives a throw, then builds once. Studio Play frame owed.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/server/Hoverboard.luau`

- **Roasted:** Board.start set started = true before replacing the HGBoard remote and wiring players, so a throw during wiring locked retry.

- **Fixed:** Moved started = true to after the PlayerRemoving connection at the end of Board.start.

- **Verified:** `test_map_pass15_round5` 3 tests: source pins the guard before the old remote and started after PlayerRemoving; simulation throws while connecting, retries and wires once. Studio Play frame owed.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/server/DayCycle.luau`

- **Roasted:** DayCycle.apply passed a NaN or infinite hour from Heartbeat HG_HoldHour into preset(hour) and a NaN ClockTime write.

- **Fixed:** Added a tonumber and finite guard at the top of DayCycle.apply after the dark-zone test; invalid hours return false before preset.

- **Verified:** `test_map_pass15_round6` 3 tests: source pins the guard before DayCycle.preset(hour); refusal returns false inside that branch; simulation rejects NaN and +/-inf and keeps a valid apply. Studio Play frame owed.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/GirlUltimate.luau`

- **Roasted:** GirlUltimate.fire returned false, no character without updating HG_UltReason, leaving a stale earlier reason on the player.

- **Fixed:** Set player HG_UltReason to no character in the missing-root branch before returning.

- **Verified:** `test_map_pass15_round7` 3 tests: source pins the reason set in the missing-root branch and before the return; simulation replaces a stale reason and clears on a successful fire. Studio Play frame owed.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/GirlUltimate.luau`

- **Roasted:** GirlUltimate.watchWorld read a NaN HG_Fled into seen, so later valid increases never paid because now > NaN was always false.

- **Fixed:** Normalised the initial HG_Fled with a finite guard and made the watcher ignore non-finite values before updating seen.

- **Verified:** `test_map_pass15_round8` 3 tests: source pins the finite initial and the early return before seen = now; simulation ignores NaN/infinity and pays only real increases. Studio Play frame owed.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/client/SprintBar.luau`

- **Roasted:** SprintBar.update passed NaN stamina or NaN seconds into math.clamp, the fill size and the seconds label format.

- **Fixed:** Added finite checks after the nil-default reads: bad stamina falls back to 1 and bad seconds to value * MAX_SECONDS.

- **Verified:** `test_map_pass15_round9` 3 tests: source pins both finite checks before clamp and format; simulation renders NaN stamina as full and uses fallback seconds for NaN/inf. Studio Play frame owed.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/client/RushHud.luau`

- **Roasted:** RushHud.drawLine treated any number Rush_Left, including NaN or infinity, as valid and passed math.floor(left) into %d.

- **Fixed:** Added a finite check for left before math.max and math.floor; non-finite values show 0 seconds.

- **Verified:** `test_map_pass15_round10` 3 tests: source pins the finite guard before the floor and the guarded secs expression; simulation turns NaN, infinity and strings into 0 and keeps 45.9 as 45. Studio Play frame owed.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/NpcTalk.luau`

- **Roasted:** NpcTalk.dressModel skipped any model carrying the copied HG_TalkDressed attribute, so a cloned person kept an unwired prompt.

- **Fixed:** Replaced the attribute-only guard with a weak instance-keyed wired table, set before the mark and prompt creation; the attribute stays for compatibility.

- **Verified:** `test_map_pass15_round11` 3 tests: source pins the weak table and instance guard; the dressed mark and prompt order stay; simulation wires a clone once and still skips the original twice. Studio Play frame owed.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/SeamRush.luau`

- **Roasted:** SeamRush.openNow accepted an unknown forced tier, consumed FIRST_SPOT and built a vein with a missing tier row.

- **Fixed:** Validated tierById(tierId) before freeSpot and return nil with a no-such-tier print when the tier is unknown; removed the dead tier check after freeSpot.

- **Verified:** `test_map_pass15_round12` 3 tests: source pins tier validation before freeSpot and buildVein; unknown tier returns nil; simulation keeps FIRST_SPOT for a bad tier and consumes it for a valid tier. Studio Play frame owed.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/shared/Ultimate.luau`

- **Roasted:** Ultimate.canFire accepted NaN or infinite charge and NaN now, and an infinite readyAt reached string.format with %d.

- **Fixed:** Added finite charge and readyAt checks in canFire, refused NaN/infinite now while cooling, and kept the normal cooling message for finite clocks.

- **Verified:** `test_map_pass15_round13` 3 tests: source pins the charge and clock guards before the format; simulation refuses NaN charge, NaN now and infinite readyAt and keeps ready and 45 s cooldown. Studio Play frame owed.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/shared/WalletLogic.luau`

- **Roasted:** WalletLogic.add accepted a positive amount below one, floored it to zero and returned true with no balance change.

- **Fixed:** Floored amount into gain and refused gain <= 0 before adding, matching spend.

- **Verified:** `test_map_pass15_round14` 3 tests: source pins gain and the refusal before the add; simulation refuses 0.5 and 0.999 without changing balance and adds whole amounts. Studio Play frame owed.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/shared/GradeLabel.luau`

- **Roasted:** GradeLabel.number returned NaN for a NaN grade and a NaN index for the letter lookup.

- **Fixed:** Added a finite guard in the number branch returning 1 before the floor and clamp.

- **Verified:** `test_map_pass15_round15` 3 tests: source pins the finite guard before clamp; simulation maps NaN and +/-infinity to 1 and keeps 3 and III as 3. Studio Play frame owed.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/TravelDoors.luau`

- **Roasted:** TravelDoors.joinSource kept NaN from tele.from or SourcePlaceId as the arrival source because NaN is truthy and not equal to zero.

- **Fixed:** Sanitised tele.from and the SourcePlaceId fallback with finite checks that reset bad values to 0.

- **Verified:** `test_map_pass15_round16` 3 tests: source pins both finite resets after their reads; simulation falls back from NaN tele.from to a finite SourcePlaceId and turns both NaN/infinity to 0. Studio Play frame owed.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/client/UndergroundLight.luau`

- **Roasted:** UndergroundLight.freshAreas accepted published Vector3 boxes with NaN or infinite components and built unusable cave areas.

- **Fixed:** Added finiteBoxPoint and used it for both box corners; a bad published corner marks allThere false and falls back to CaveLight.measure.

- **Verified:** `test_map_pass15_round17` 3 tests: source pins the helper and the finite corner condition; simulation rejects NaN and infinity boxes and accepts a finite box. Studio Play frame owed.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/client/UndergroundLight.luau`

- **Roasted:** UndergroundLight.leave copied a NaN or infinite HG_Hour attribute into Lighting.ClockTime when leaving a cave.

- **Fixed:** Extended the hour type check with NaN and +/-infinity guards before writing ClockTime.

- **Verified:** `test_map_pass15_round18` 3 tests: source pins the finite condition before the ClockTime write; simulation leaves the clock untouched for NaN/infinity and restores a valid 14; HG_CaveArea still clears. Studio Play frame owed.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/server/AreaLight.luau`
- **Roasted:** AreaLight.start set started = true before the old-folder destroy and rig build, so a throw during the build locked retry.
- **Fixed:** Moved started = true to after Light.check() at the end of Light.start; the guard stays before the lights reset and rebuild.
- **Verified:** `test_map_pass15_round19` 3 tests: source pins started after the old lookup, the total lights print and Light.check(); simulation throws during the rig build, keeps the guard open, then builds once with 19 lights and skips a third call. Studio Play frame owed.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/shared/GradeLabel.luau`

- **Roasted:** GradeLabel.of returned the text nan or inf for a non-finite numeric core grade instead of the I fallback.

- **Fixed:** Added a finite guard in the numeric branch of of that returns I for NaN or +/-infinity.

- **Verified:** `test_map_pass15_round20` 3 tests: source pins the finite guard before tostring(math.floor(number)); simulation maps NaN/infinity grades to I and keeps gradeName and finite numeric/string grades. Studio Play frame owed.

## Stale spec cleanup and map parity

- Eight older source-pin specs were updated to match the fixed source, not weakened: `test_map_pass12_round3`, `round4`, `round5` and `round6` now pin `started = true` after the old-folder lookup because pass 15 moved it there so a failed build can retry; `test_map_pass9_round9` pins the Hoverboard guard block before the old remote and started after PlayerRemoving; `test_map_pass9_round3` and `test_map_pass10_round3` pin the NpcTalk instance-identity `wired[model]` guard while keeping the `HG_TalkDressed` mark. All affected focused specs pass (13 skipped where a headless helper or font is missing), including `test_map_pass9_round7` updated to the new `gain` expression.

- HL/LM parity: pass 15 mirrored the 14 unpatched BETA files it changed into `projects/hidden-gems/Server`, `Shared` and `Client`, and applied the same targeted fixes to the patched map copies of `Server/HoleGrid.luau`, `Server/SeamFloor.luau` and `Client/UndergroundLight.luau` while keeping their map-specific guards. `test_hl_lm_parity` still fails only on the pre-existing movement `MovePoseRunner.luau` mismatch, which is left for the movement stream.

- Pickaxe stream note: the 3 `test_map_pass3_round20` stale pins and 1 `test_round17_audit` popFlash pin were not fixed here; they are noted on `BOARD-BUFFY.md` for the pickaxe stream.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.

- **Failing first:** all 20 test files ran against the old source as 60 tests; 60 failed. After the fixes all 60 pass, 0 fail, 0 skip.

- **Checks:** `test_all_luau_parse.py` 145 BETA src files, 0 syntax errors; beta Rojo build ok; `maintain.py --check --tests 3072`, `day_page.py --check`, `queue_check.py`, `baseline.py verify`, `proof_ledger.py --check` pass (547 TEST ONLY rows). Full suite on the final rebased tree (`2d146dd3` + pass 15) with `.tools/luau`: 3072 tests, 8 skipped, 21 failures + 1 error, 0 pass 15.

- **Outside-pass failures (full suite, rebased onto `2d146dd3`):** 1 error `test_card_render` (missing DejaVu font); 1 HL/LM parity `MovePoseRunner.luau` mismatch from the parallel movement stream; 2 `test_map_pass3_round20` stale pickaxe pins (upstream pickaxe pass 9 closed the third and `test_round17_audit` popFlash during the rebase; the remaining 2 are pickaxe side and noted on `BOARD-BUFFY.md`); 1 `test_movement_pass14` count mirror (its report records 2936, map pass 15 raises the suite to 3072; movement owns it and it was left untouched); 6 `test_movement_pass4` to `test_movement_pass9` pins moved by upstream pass 16 `MovePoseRunner` changes (movement side); 1 `test_pickaxe_pass337` report count pin; 8 `test_proof_contract` old hashes; 1 `test_save_gap` old hash; 1 `test_standing_rules` BOARD-BOOFY silent. None is in pass 15.

- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement or pickaxe source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched.

- **Needs:** Master's PC Studio Play frames for all 20 pass 15 rounds (and all earlier TEST ONLY rounds); Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.
