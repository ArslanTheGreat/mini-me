# WORLD-AUDIT-PASS3 - world / walk-around lane, Pass 3

Pass 3 of the world / walk-around lane, starting from current `main` after the pass 2 close-out
(`c10719f4`) and the pass 3 prep sync (`3208dd28`).
Master's order of 17 Dec 2026: keep going with pass 3 of the world / walk-around lane; focus on
on-screen HUD and readouts, buttons that do nothing or misbehave, spots where the character can
clip through or get stuck when jumping and moving, remaining overly bright lights or glare, and
travel doors and prompts. All passes stay TEST ONLY; the Studio Play checklist stays owed on
TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - Hole grid BETA started guard stops duplicate rebuilds

- **Fault / gap:** BETA `server/HoleGrid.luau` had no `started` guard, so a second `HoleGrid.start()` destroyed and rebuilt `HG_HoleGrid`, replacing slabs with new geometry and causing flicker or duplicated work instead of keeping the first grid.
- **Fix:** Added `local started = false` and an early `if started then return end` before the old-grid lookup in BETA, and set `started = true` after the successful build before return, matching the map copy. Map-only `HG_Beta_PlaceInfo` guard stays map-only.
- **Test:** `scripts/test/test_world_pass3_round1.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - FallSave BETA checks only the floor band under the feet

- **Fault / gap:** BETA `server/FallSave.luau` `hasGround` used a 20-stud tall overlap box starting 9 studs below the feet, so rock overhead or deep void could count as floor and keep a bad remembered rescue spot. The map copy had already narrowed it to the floor band.
- **Fix:** Ported the map copy's floor band to BETA `hasGround`: box starts at `cf.Position.Y - 3` and is `Vector3.new(2.5, 4, 2.5)`, still with `overlapParams.RespectCanCollide = true` and the character excluded. No map change needed.
- **Test:** `scripts/test/test_world_pass3_round2.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - FallSave BETA vault rescue spot uses safe ground

- **Fault / gap:** BETA `server/FallSave.luau` named the vault rescue spot at `4376, -113, 1135`, the old ledge point that could drop the player again. The map copy already used the checked `4354, -113, 1112` spot.
- **Fix:** Changed BETA's `the vault` rescue spot to `Vector3.new(4354, -113, 1112)` in both the map and BETA copies now match; spots are still checked with `hasGround` before use.
- **Test:** `scripts/test/test_world_pass3_round3.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - ServerGuard BETA delayed spawn fix stops when the player leaves

- **Fault / gap:** BETA `server/ServerGuard.luau` delayed spawn-death fix checked `if player.Parent and player.Character ~= char then`, which is false when a player has already left (`player.Parent` is nil), so it still called `player:LoadCharacter()` on a departed player instead of returning.
- **Fix:** Changed the BETA guard to `if not player.Parent or player.Character ~= char then return end`, matching the map copy, so a gone player or replaced character stops the delayed fix safely. LoadCharacter stays wrapped in pcall.
- **Test:** `scripts/test/test_world_pass3_round4.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - ServerGuard BETA clears death and fix records on leave

- **Fault / gap:** BETA `server/ServerGuard.luau` kept `deaths[player]` and `fixes[player]` forever after a player left, so a returning or new player key could inherit old spawn-death counts and repair limits. The map copy already cleared both on PlayerRemoving.
- **Fix:** Added `Players.PlayerRemoving` cleanup in BETA `Guard.start()` to set `deaths[player] = nil` and `fixes[player] = nil`, matching the map copy; no other start behavior changed.
- **Test:** `scripts/test/test_world_pass3_round5.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - VillageCavern BETA started guard stops village rebuilds

- **Fault / gap:** BETA `server/VillageCavern.luau` had no `started` guard, so a second `Cavern.start()` destroyed and rebuilt the whole village and cavern instead of keeping the first build. The map copy already guarded start.
- **Fix:** Added `local started = false` before `Cavern.start()`, an early return when already started, and `started = true` after the guard before the existing-village lookup in BETA, matching the map copy. Map-only `HG_Beta_PlaceInfo` guard stays map-only.
- **Test:** `scripts/test/test_world_pass3_round6.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - Guidance BETA restore rejects non-finite quest counters

- **Fault / gap:** BETA `server/Guidance.luau` `restore` used raw `tonumber(...) or fallback` for the quest step, breaks and counters; NaN or infinite values in a save reached `math.clamp`/`math.floor` and poisoned quest progress and readouts. The map copy already used `finiteNumber`.
- **Fix:** Ported `finiteNumber(value, fallback)` to BETA and used it for saved step, breaks, stepBreaks, taken, cut, dark, earned, pulls, kills, lastDust and daily win/have fields, matching the map copy. Bad non-tables still return blank state.
- **Test:** `scripts/test/test_world_pass3_round7.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - Guidance BETA preserves partial quest awards

- **Fault / gap:** BETA `server/Guidance.luau` marked a quest step awarded before paying its rewards and never saved partial payment state. A failed Shards or Glimmer payout lost the reward and could not retry, while the map copy had partial-award tracking.
- **Fix:** Ported the map copy's partial-award handling to BETA: snapshot writes `awardPartial`, restore accepts only valid dust/glimmer boolean parts, award pays each part once and pauses advance without marking awarded if payment fails, and clears the partial entry after full payment. Advance breaks when reward is pending.
- **Test:** `scripts/test/test_world_pass3_round8.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - UndergroundLight BETA rejects non-finite cave zone attributes

- **Fault / gap:** BETA `client/UndergroundLight.luau` accepted any Vector3 `HG_*_Min/Max` cave-zone attribute, including NaN or infinite components, so bad server-published boxes could produce invalid cave areas and broken light transitions. The map copy already checked finite points.
- **Fix:** Ported `finiteBoxPoint` from the map copy to BETA and used it for both Min and Max cave-zone attributes before building `CaveLight.box`; valid boxes and fallback measure behavior stay the same.
- **Test:** `scripts/test/test_world_pass3_round9.py` failed first (2 tests, 1 error), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - UndergroundLight BETA restores surface Atmosphere on cave exit

- **Fault / gap:** BETA `client/UndergroundLight.luau` saved only light/fog/exposure before a cave and tweened Atmosphere Density, Haze and Color back to the current values, which were still the cave preset. Leaving a cave could keep the cave haze and tint instead of the surface atmosphere.
- **Fix:** Ported the map copy's Atmosphere save/restore to BETA: readSurface saves the current Atmosphere Density, Haze and Color; leaving a cave restores those saved values when present, with the existing current-value fallback when no Atmosphere was saved. Cave presets unchanged.
- **Test:** `scripts/test/test_world_pass3_round10.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Forge glow brightness lowered below glare

- **Fault / gap:** `client/WorldMotion.luau` created a `ForgeGlow` PointLight at Range 30 and Brightness 1.3 in both BETA and map copies, making the forge bloom too hot next to the rustic palette and other capped lights.
- **Fix:** Lowered the ForgeGlow Brightness to 1.15 in both BETA and map WorldMotion copies; kept Range 30, warm colour `255,146,62`, shadows off and the existing lantern/crystal handling unchanged.
- **Test:** `scripts/test/test_world_pass3_round11.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Travel door lamp brightness lowered below glare

- **Fault / gap:** `server/TravelDoors.luau` set every door lintel gem PointLight to Brightness 1.4 at Range 20 in both BETA and map copies, making the door gem bloom hot at night instead of reading as a quiet rift-coloured marker.
- **Fix:** Lowered the travel door lamp Brightness to 1.15 in both BETA and map copies; kept Range 20, `Cfg.code.gem` colour, shadows off, non-colliding/non-touch gem and the TravelPrompt contract unchanged.
- **Test:** `scripts/test/test_world_pass3_round12.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Deep Well portal lights lowered below glare

- **Fault / gap:** `server/DeepWell.luau` ran the portal face PointLight at Brightness 2.4 and the beam PointLight at Brightness 1.6 in both BETA and map copies, well above the rest of the night palette, so the Deep Well portal bloomed white and washed out the violet stone frame and glass beam.
- **Fix:** Lowered the portal face light to Brightness 1.25 and the beam light to Brightness 1.15 in both BETA and map copies; kept Range 30/40, violet colours, transparency and non-colliding portal geometry unchanged.
- **Test:** `scripts/test/test_world_pass3_round13.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Map Ride hover gem light lowered below glare

- **Fault / gap:** Map-only `Server/Ride.luau` gave the hover ride a warm `RideLight` inside the gem at Brightness 1.4 and Range 8, so the gem bloomed too hot while riding at night. The map has no BETA copy of Ride.luau.
- **Fix:** Lowered the hover ride `RideLight` Brightness to 1.15 in the map `Server/Ride.luau`; kept Range 8, warm colour, shadows off, the hover pane and the separate reli-bike light (Range 12, Brightness 1.1) unchanged.
- **Test:** `scripts/test/test_world_pass3_round14.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - VaultDress seam and fill-gap lights lowered below glare

- **Fault / gap:** `server/VaultDress.luau` ran the vault seam lantern PointLight at Brightness 1.3 and the fill-gap PointLight at Brightness 1.3 in both BETA and map copies, making the vault walls bloom and flatten the fill/shelf layering.
- **Fix:** Lowered the seam lantern `ll.Brightness` and the fill-gap `l.Brightness` from 1.3 to 1.15 in both BETA and map VaultDress copies; kept their ranges 16/20 and the fill (1.1, Range 28) and shelf (0.9, Range 28) lights unchanged.
- **Test:** `scripts/test/test_world_pass3_round15.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - VaultFix shaft spotlight lowered and log readout synced

- **Fault / gap:** `server/VaultFix.luau` capped the vault shaft SpotLight at Brightness 1.3 (Range 28) in both BETA and map copies, so the narrow-room shaft still bloomed; its server log also printed the stale `1.3` value.
- **Fix:** Lowered `sl.Brightness` to 1.15 in both BETA and map VaultFix copies, kept Angle 26 and Range 28, and updated the shaft log line to print `1.15, range 28`; kept the small prop lights (0.9, Range 14), shaft size and chamber positioning unchanged.
- **Test:** `scripts/test/test_world_pass3_round16.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - VillageReveal card width rejects non-finite viewport values

- **Fault / gap:** `client/VillageReveal.luau` computed the reveal card width from raw `camera.ViewportSize.X`; a NaN or infinite viewport value made `screen - 24` non-finite and could collapse or break the card layout. Both BETA and map copies had the raw read.
- **Fix:** Added the standard `finiteNumber` helper to both BETA and map VillageReveal copies and wrapped the `camera and camera.ViewportSize.X or 320` read so non-numbers, NaN and +/-huge fall back to 320 before the existing 240-320 clamp and `screen - 24` inset stay unchanged.
- **Test:** `scripts/test/test_world_pass3_round17.py` failed first (2 tests, 1 error), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - GearPanel screen width rejects non-finite viewport values

- **Fault / gap:** `client/GearPanel.luau` returned raw `camera.ViewportSize.X` from `screenWidth()`, so a NaN or infinite viewport width propagated into `panelWidth`, `innerWidth` and `rightOffset`, collapsing or pushing the gear panel off-screen. Both BETA and map copies had the raw read.
- **Fix:** Added the standard `finiteNumber` helper to both BETA and map GearPanel copies and wrapped `screenWidth()` as `finiteNumber(camera and camera.ViewportSize.X or 320, 320)`, keeping the 320 missing-camera fallback, 352/240 clamp, 24 px inset and camera ViewportSize rebinding unchanged.
- **Test:** `scripts/test/test_world_pass3_round18.py` failed first (2 tests, 1 error), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox viewport rejects non-finite width and height

- **Fault / gap:** `client/TalkBox.luau` passed raw `size.X, size.Y` from `camera.ViewportSize` straight into `HudLayout.viewport`; a NaN or infinite viewport dimension made the talk box layout calculations non-finite, so the box could misplace or fail the HUD collision checks. Both BETA and map copies had the raw read.
- **Fix:** Added the standard `finiteNumber` helper to both BETA and map TalkBox copies and guarded width and height as `finiteNumber(size.X, 1280)` and `finiteNumber(size.Y, 720)` before `HudLayout.viewport(w, h)`; kept the existing Vector2 1280x720 missing-camera fallback and placement logic unchanged.
- **Test:** `scripts/test/test_world_pass3_round19.py` failed first (2 tests, 1 error), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TravelDoorsClient screen width rejects non-finite viewport values

- **Fault / gap:** `client/TravelDoorsClient.luau` returned raw `camera.ViewportSize.X` from `screenWidth()`, so a NaN or infinite viewport width reached `panelWidth()` and could collapse or overrun the custom travel prompt button and refusal line. Both BETA and map copies had the raw read.
- **Fix:** Split `screenWidth()` in both BETA and map TravelDoorsClient copies into a missing-camera 320 return, an explicit `local screen = camera.ViewportSize.X` read with a non-number/NaN/+/-huge guard returning 320, then `return screen`; kept the 320 fallback text, 340/160 clamp, 24 px inset and camera ViewportSize rebinding unchanged.
- **Test:** `scripts/test/test_world_pass3_round20.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 3 close-out

- **Result:** 20 of 20 fresh rounds fixed, each with a failing test first, a real fix, a passing
  focused test, proof here, a `docs/PROOF-LEDGER.md` row, a Central-time `FROM: BUCK` `claim holds;`
  board heading, a commit and a push. All rows are TEST ONLY with **0 Studio Play frames**.
- **Round commit hashes:** R1 `a3aa26a5`, R2 `36b4fc06`, R3 `5e8b2c80`, R4 `50a2dab0`,
  R5 `216b4e58`, R6 `67b56235`, R7 `8487119c`, R8 `584cc7c3`, R9 `6bd6bae5`, R10 `d79a57ab`,
  R11 `14342bbf`, R12 `1823bbdd`, R13 `cd1a7c59`, R14 `e0a7e6b7`, R15 `5021cf95`, R16 `d8a72dee`,
  R17 `9f374485`, R18 `15fafa70`, R19 `28dd862a`, R20 `09bcfd8e`.
- **Coverage:** BETA/map guards and save safety (HoleGrid and VillageCavern duplicate rebuilds,
  FallSave floor band and vault rescue spot, ServerGuard delayed spawn and leave cleanup, Guidance
  finite restore and partial awards, UndergroundLight finite cave boxes and surface Atmosphere
  restore); glare cuts (WorldMotion forge, TravelDoors lamp, DeepWell portal face/beam, map Ride
  hover gem, VaultDress seam/fill-gap, VaultFix shaft spotlight and synced log); HUD/viewport
  layout (VillageReveal, GearPanel, TalkBox and TravelDoorsClient finite viewport guards).
- **Full suite on merged main:** First close-out run on `8f491d4f` at 4161 tests ran in 64.129s
  with FAILED (failures=6, skipped=1825); after our pin/mirror fixes and the final merge sync,
  `d34ba49e` at 4169 tests ran in 62.690s with FAILED (failures=3, skipped=1825), the same three
  outside-lane failures below. One failure on the 4161 run was our stale pass 1 pin
  `test_world_pass1_round13.test_forge_light_is_capped` for the old `light.Brightness = 1.3`;
  updated it to 1.15 and verified green focused. Two count-mirror failures were the mirror sitting
  two behind after round 20's test was moved aside during the merge sync; refreshed with
  `maintain.py --write --tests 4161`. Remaining outside-lane failures on current main:
  `test_movement_pass10.test_round19_report_feed_queue_board_movedoc_count_mirror` expects a
  `claim holds; movement audit pass 10` board heading; `test_pickaxe_feel_pass3_round20` expects
  exactly 20 `pickaxe feel pass 3` ledger rows but remote main holds 32 (duplicate rows from
  other-lane merge conflicts); `test_pickaxe_pass335` expects a `pickaxe chop audit pass 335`
  board heading. All three are absent or duplicated on remote main `80b471d4` and are not touched
  by this lane. Optional Pillow is missing in the cloud VM; tests needing it stop at import and
  are not broken code.
- **Lock / safety:** `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; NPC,
  pickaxe/mining and floating-card lane sources untouched; no save, no publish, no Studio bridge
  write. v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.

### Studio Play checklist - owed on TahaLaptop (TEST ONLY, 0 Play frames here)

1. Hole grid, FallSave, ServerGuard and VillageCavern: trigger repeated starts, jump and fall near
   vault edges, leave/rejoin during spawn repair, and confirm one grid/village, safe vault rescue
   ground, no leaked death/fix records and no delayed spawn overwrite.
2. Guidance and UndergroundLight: reload saves with malformed counters, take partial quest awards,
   enter and exit cave zones, and confirm finite readouts, paid-once rewards, finite zone boxes and
   surface Atmosphere restored without lingering cave haze.
3. Forge, travel doors, Deep Well portal, map Ride hover gem, VaultDress and VaultFix shaft: view
   each at night and confirm the lowered brightness removes white bloom while keeping warm/violet
   colour and readable shapes, and the VaultFix log reads 1.15.
4. VillageReveal, GearPanel, TalkBox and TravelDoorsClient: resize narrow/wide windows and hold or
   tap each HUD control; confirm panels, talk box and travel prompt still fit, buttons respond and
   prompts open/close with no clipped readouts.

