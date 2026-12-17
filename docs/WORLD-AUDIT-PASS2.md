# WORLD-AUDIT-PASS2 - world / walk-around lane, Pass 2

Pass 2 of the world / walk-around lane, starting from current `main` after the pass 1 close-out
(`ca67bb53`) and the card pass 2 pushes on `main` (`48dc4d1f` at round 1 fetch).
Master's order of 17 Dec 2026: keep going with pass 2 of the world / walk-around lane; focus on
HUD and on-screen buttons and readouts, characters not passing through solid things while jumping
and moving, stuck spots, and remaining overly bright white lights or glare. All passes stay
TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - Deep Well pull buttons respond to touch

- **Fault / gap:** `client/DeepWellClient.luau` `makeButton` bound the press and release scale feedback only to `MouseButton1Down` and `MouseButton1Up`, so tapping `PULL x1` or `PULL x10` on a phone or tablet gave no button press feedback.
- **Fix:** Replaced both mouse-only handlers with `InputBegan` and `InputEnded`, filtered to `Enum.UserInputType.Touch` and `Enum.UserInputType.MouseButton1`, keeping the 0.06 s press and 0.1 s release scale tweens. Applied to BETA and the map copy, preserving the map copy's existing layout and findWait differences.
- **Test:** `scripts/test/test_world_pass2_round1.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - Deep Well readouts reject non-finite state and malformed collections

- **Fault / gap:** `client/DeepWellClient.luau` `applyState` trusted raw `s.dust`, `s.pityA`, `s.pityS` and `s.collection`: a NaN or infinite shard count could poison the chip, balance and pity readouts, and a non-table collection crashed `pairs`. The `DW_Shards` attribute handler also accepted NaN and infinite numbers.
- **Fix:** Added a `finiteNumber(value, fallback)` helper and normalized `dust`, `pityA` and `pityS`; both balance/dust labels and the chip now use the sanitized dust, the collection is only read when it is a table with string ids and finite positive counts (floored for `%d`), and `DW_Shards` ignores non-finite values. Applied to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round2.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - Gemkin panel height rejects non-finite viewport height

- **Fault / gap:** `client/GemkinPanel.luau` `fitPanel` computed `panel.Size` from raw `camera.ViewportSize.Y`; a NaN or infinite viewport height produced an invalid panel height instead of the 720 px fallback.
- **Fix:** Added a shared `finiteNumber(value, fallback)` helper and changed `fitPanel` to use `finiteNumber(camera and camera.ViewportSize.Y, 720)` before clamping the panel height to `PANEL_H` and 220 px. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round3.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - Gemkin draw guards malformed answers, non-finite percents and stale labels

- **Fault / gap:** `client/GemkinPanel.luau` `draw` trusted `answer.gemkin` to be an array of tables and used raw entry fields, so a malformed answer or NaN share/cost could crash the list or print invalid numbers. It also destroyed only Frame and TextButton children, leaving a stale `Empty` TextLabel above the rows after a redraw.
- **Fix:** Added `gemkinRows(answer)` to accept only a table answer with a table `gemkin` list and table entries; `draw` returns on a non-table answer, clears every child except the UIListLayout, floors finite copies/level/maxLevel/cost, uses `percent` through `finiteNumber`, titles rows with `tostring(entry.id or "")`, requires a finite cost before upgrade, and guards `answer2.line`; the open summary uses `#gemkinRows(answer)`. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round4.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - Quality settings width rejects non-finite viewport width

- **Fault / gap:** `client/QualityClient.luau` `panelWidth` used raw `camera.ViewportSize.X`; a NaN or infinite width skipped the intended 1280 fallback and could produce an invalid settings panel width.
- **Fix:** Added a `finiteNumber(value, fallback)` helper and changed `panelWidth` to `finiteNumber(camera and camera.ViewportSize.X, 1280)` before the existing 320/240 width clamp. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round5.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - Travel-door prompt hold ends on touch release

- **Fault / gap:** `client/TravelDoorsClient.luau` ended a prompt hold only when the release event was the exact same InputObject or when both press and release were `MouseButton1` with the same type. On touch, a release with a different InputObject left `heldPrompt` and the prompt hold active, so the next prompt could be stuck.
- **Fix:** Changed the `InputEnded` match to accept the same event or any release whose `UserInputType` matches `pressEvent` and is `Touch` or `MouseButton1`, then calls `finishPrompt()`. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round6.py` failed first (2 tests, 1 failure), then passed (2 tests OK; existing travel-door tests 21 OK (skipped=7)).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - Photo helper rejects non-finite distance, height and angle

- **Fault / gap:** `client/PhotoHelper.luau` `shoot` used `tonumber(distance) or 20`, `tonumber(height) or 1.6` and `math.rad(tonumber(angle) or 0)`. NaN and infinite numbers pass `tonumber`, so a bad `_G.HG_SHOT` or attribute spec produced a non-finite camera position, floor ray or sight line.
- **Fix:** Added a `finiteNumber(value, fallback)` helper and parsed distance, height and angle through it with the existing 20, 1.6 and 0 fallbacks. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round7.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - Photo sight ray guards a target closer than 0.5 studs

- **Fault / gap:** `client/PhotoHelper.luau` `shoot` always cast the sight ray with `toTarget.Unit * (dist - 0.5)`. When the camera was at or within 0.5 studs of the target, `toTarget.Unit` was zero or the ray length was negative, giving a bogus sight result.
- **Fix:** Guarded the sight ray with `if dist > 0.5 then ... else nil`, and when the target is that close the sight label reads `too close to sight` instead of running the ray. Applied identically to BETA and the map copy; the floorUnder line pinned by movement pass 1 round 17 is unchanged.
- **Test:** `scripts/test/test_world_pass2_round8.py` failed first (2 tests, 1 failure), then passed (2 tests OK; movement pass 1 round 17 pin still passes).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - Photo floor ray ignores water

- **Fault / gap:** `client/PhotoHelper.luau` `floorUnder` set `RespectCanCollide` but not `IgnoreWater`, so a proof camera placed over water could use the water surface as its floor height and sit below the intended bank.
- **Fix:** Added `params.IgnoreWater = true` to the `floorUnder` RaycastParams while keeping `RespectCanCollide = true` and the target-Y fallback. Applied identically to BETA and the map copy; the line pinned by movement pass 1 round 17 is unchanged.
- **Test:** `scripts/test/test_world_pass2_round9.py` failed first (2 tests, 1 failure), then passed (2 tests OK; movement pass 1 round 17 pin still passes).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Village reveal core count rejects non-finite BETA_Cores

- **Fault / gap:** `client/VillageReveal.luau` `coreCount` returned raw `player:GetAttribute("BETA_Cores") or 0`; a NaN or infinite attribute was printed into the reveal running label, and a negative or fractional count was shown unchanged.
- **Fix:** Made `coreCount` read the attribute into a local, return 0 for non-number, NaN or infinite values, and floor/clamp valid values with `math.max(0, math.floor(value))`. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round10.py` failed first (2 tests, 1 failure), then passed (2 tests OK; round 2 and round 3 audit pins still pass).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Village reveal show rejects non-string text

- **Fault / gap:** `client/VillageReveal.luau` `show(text)` called `string.match(text, ...)` without checking the argument. A caller passing nil, a number or a table crashed the reveal handler instead of ignoring the bad text.
- **Fix:** Added `if type(text) ~= "string" then return end` at the top of `show` before `string.match`. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round11.py` failed first (2 tests, 1 failure), then passed (2 tests OK; round 2 and round 3 audit pins still pass).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Verdant Roots pulse light capped below glare

- **Fault / gap:** `client/VerdantRoots.luau` `pulse` tweened each Glow PointLight from 1.0 up to Brightness 2.2, producing a bright white-green flash on every damage tick that clashed with the dark cave aesthetic.
- **Fix:** Lowered the pulse peak tween target to `Brightness = 1.35`, keeping the base 1.0 and the 0.12 s / 0.18 s timings. Applied identically to BETA and the map copy; no other light or root timing changed.
- **Test:** `scripts/test/test_world_pass2_round12.py` failed first (2 tests, 1 failure), then passed (2 tests OK; existing verdant roots tests pass).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Seam Rush beacon light and cap toned below glare

- **Fault / gap:** `server/SeamRush.luau` `buildBeacon` used `light.Range = 60`, `light.Brightness = 1.6` and a near-white `Color3.fromRGB(255, 236, 190)` Neon cap, so the sky beam ended in a bright white glare slab that clashed with the dark palette.
- **Fix:** Reduced the beacon light to `Range = 40` and `Brightness = 1.15`, and changed the Rush cap to muted `Color3.fromRGB(224, 204, 164)` Glass. The amber beam and sign stay unchanged. Applied identically to BETA and the map copy; no other light or rush logic changed.
- **Test:** `scripts/test/test_world_pass2_round13.py` failed first (2 tests, 1 failure), then passed (2 tests OK; light mood focused suite 30 OK (skipped=28)).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Great Tree lookout lantern light toned below glare

- **Fault / gap:** `server/GreatTreeRoute.luau` gave the Lookout lantern a PointLight at `Brightness = 1.6` and `Range = 22`, so the small top-of-tree lantern washed out its brass housing and nearby steps with white glare.
- **Fix:** Reduced the Lookout lantern PointLight to `Brightness = 1.15` and `Range = 18`, keeping the warm colour, position, brass part and climb mark unchanged. Applied identically to BETA and the map copy.
- **Test:** `scripts/test/test_world_pass2_round14.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Spawn guard ray and floor plate respect solidity and water

- **Fault / gap:** `server/ServerGuard.luau` spawn levelling used a RaycastParams without `RespectCanCollide` in BETA and without `IgnoreWater` in either copy, so the ray could choose non-colliding decor or a water surface as the spawn floor height. BETA's `HG_SpawnFloor` plate also lacked `CanQuery` and `CanTouch = false`, so other rays ignored the real floor and touches could reach it.
- **Fix:** Set `params.RespectCanCollide = true` and `params.IgnoreWater = true` on the shared spawn ray params used by both `hit` and `down` rays, and set `plate.CanQuery = true` and `plate.CanTouch = false` on the BETA floor plate (the map copy already had both). Existing BETA CastShadow and map-only patches preserved.
- **Test:** `scripts/test/test_world_pass2_round15.py` failed first (2 tests, 1 failure), then passed (2 tests OK; first-two-minutes spawn guard pin passes).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Seam floor trim no longer collides and floor is queryable

- **Fault / gap:** `server/SeamFloor.luau` in BETA made every part colliding and non-queryable, including the landing, three steps and two lips layered over the floor, so players tripped on thin decorative ledges and floor rays ignored the real slab.
- **Fix:** Ported the shared map collider contract to BETA: `part` accepts a `collide` flag, sets `CanCollide = collide ~= false` and `CanQuery = collide ~= false`; the single Seam floor slab is colliding/queryable and the landing, three steps and two lips are non-colliding trim. The map copy already had this contract; no map geometry changed.
- **Test:** `scripts/test/test_world_pass2_round16.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Seam floor uses started guard, FloorY and flush top in BETA

- **Fault / gap:** BETA `server/SeamFloor.luau` lacked the map copy's floor fixes: repeated `start()` rebuilt and destroyed HG_SeamFloor, it ignored the tier FloorY attribute, its ray ignored collision and stacked a second slab even when the real floor was already there, and its slab top sat above the floor.
- **Fix:** Ported the shared map SeamFloor logic to BETA: `floorParams` with RespectCanCollide and Exclude, `finiteNumber` FloorY attribute support, `floorTop` chosen from FloorY/existing/seam Y, early skip when the real floor is within 1 stud, top-flush geometry using floorTop, ray checks using params, and a `started` guard set only after the build/skip. The map-only `HG_Beta_PlaceInfo` guard stays map-only.
- **Test:** `scripts/test/test_world_pass2_round17.py` failed first (2 tests, 2 failures), then passed (2 tests OK; round 16 seam floor test and map parity 11 OK (skipped=7)).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Hole grid respects collision and water and its slabs are queryable

- **Fault / gap:** BETA `server/HoleGrid.luau` cast its floor scans with no RaycastParams and created slabs with `CanQuery = false`; both copies ignored water. Non-colliding set dressing blocked the scan or water stopped it, and later floor rays skipped the new slabs.
- **Fix:** Added `floorParams()` with `RespectCanCollide = true` and `IgnoreWater = true`, shared as `GRID_RAY`, in both HoleGrid copies; both the start loop and `slabAt` ray now pass `GRID_RAY`, and BETA slabs now set `CanQuery = true` like the map copy. Map copy gained `IgnoreWater = true`; map-only started/place guards unchanged.
- **Test:** `scripts/test/test_world_pass2_round18.py` failed first (2 tests, 1 failure and 1 error), then passed (2 tests OK; round 17 + map parity 11 OK (skipped=7)).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - PlayerMoves vault and climb probes ignore water

- **Fault / gap:** Shared `client/PlayerMoves.luau` `paramsFor` set `RespectCanCollide` but not `IgnoreWater`, so vault and climb probes could hit a water surface instead of the solid ledge or wall behind it and miss or shorten the probe.
- **Fix:** Added `params.IgnoreWater = true` to `paramsFor` in both BETA and map PlayerMoves copies, keeping the cached per-character params and `RespectCanCollide = true` unchanged. Copies remain byte-identical.
- **Test:** `scripts/test/test_world_pass2_round19.py` failed first (2 tests, 1 failure and 1 pass), then passed (2 tests OK; movement baseline, pass 23 and round 18 33 OK (skipped=20)).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - FallSave ground memory ray respects collision in BETA

- **Fault / gap:** BETA `server/FallSave.luau` ray params set `IgnoreWater` but not `RespectCanCollide`, unlike the map copy, so the short ground-memory ray could remember non-colliding decor as ground while the overlap check respected collision.
- **Fix:** Added `params.RespectCanCollide = true` to BETA FallSave ray params beside `IgnoreWater = true`; map copy already had it. Overlap column `RespectCanCollide` and all existing FallSave logic unchanged.
- **Test:** `scripts/test/test_world_pass2_round20.py` failed first (2 tests, 2 failures), then passed (2 tests OK; round 19 4 OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 2 close-out

- **Result:** 20 of 20 fresh rounds fixed, each with a failing test first, a real fix, a passing
  focused test, proof here, a `docs/PROOF-LEDGER.md` row, a Central-time `FROM: BUCK` `claim holds;`
  board heading, a commit and a push. All rows are TEST ONLY with **0 Studio Play frames**.
- **Round commit hashes:** R1 `593314a1`, R2 `ffb85f97`, R3 `9d2a4546`, R4 `291fbd5f`, R5 `08bf2201`,
  R6 `fde88b5e`, R7 `1ebef4a0`, R8 `f793a9ab`, R9 `8d275efe`, R10 `e88cef5f`, R11 `ecf3d5bd`,
  R12 `fc81635c`, R13 `d44c02cf`, R14 `2590a6c2`, R15 `bcae2784`, R16 `9b62735a`, R17 `3499c1d1`,
  R18 `f61f0d79`, R19 `1d37fdc9`, R20 `2ab5bc47`.
- **Coverage:** HUD touch buttons and readouts (Deep Well buttons/state, Gemkin panel height and
  rows, Quality panel width, travel door prompt hold, Village Reveal counts/show, PhotoHelper
  sight/floor rays); solidity and stuck spots (SeamRush beacon, ServerGuard spawn floor, SeamFloor
  collider/trim plus FloorY/started/top-flush/floor params, HoleGrid collision/water scans and
  queryable slabs, PlayerMoves vault/climb water params, FallSave ground-memory collision);
  glare (Verdant Roots pulse brightness, SeamRush beacon light/cap, Great Tree Route lookout
  lantern).
- **Full suite on merged main `5426a7f4` at 4054 tests:** Ran 4054 tests in 63.533s, FAILED
  (failures=3, skipped=1812). One failure was our stale map-lane pin
  `test_map_pass9_round12.test_apply_state_sets_dust_label_chip_and_memory` for the old
  `local dust = s.dust or 0` line changed by round 2; updated to
  `local dust = finiteNumber(s.dust, 0)` and verified green focused. Remaining outside-lane
  failures on that run: `test_npc_pass1_round19.test_existing_prompt_is_normalized` (NPC lane) and
  `test_pickaxe_assets.CardTest.test_the_chip_is_small_and_in_the_corner` (pickaxe/card lane stale
  `UDim2.fromOffset(196, 42)` pin). Optional Pillow is missing in the cloud VM; tests needing it stop
  at import and are not broken code.
- **Lock / safety:** `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; NPC,
  pickaxe/mining and floating-card lane sources untouched; no save, no publish, no Studio bridge
  write. v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.

### Studio Play checklist - owed on TahaLaptop (TEST ONLY, 0 Play frames here)

1. Deep Well: tap `PULL x1` and `PULL x10` on touch and confirm press/release scale feedback; give
   malformed/NaN state and confirm chip, balance and pity readouts stay finite.
2. Gemkin panel and Quality panel: shrink/resize the phone viewport and confirm panel heights and
   widths fit; redraw Gemkin rows and confirm no stale `Empty` label or malformed answer crash.
3. Travel doors, PhotoHelper and Village Reveal: hold a prompt to completion, stand close to a
   photo target, and trigger reveal with bad text; confirm no errors or wrong readouts.
4. SeamRush beacon, Verdant Roots pulse and Great Tree Route lookout lantern: confirm the muted
   light levels and caps remove white glare and match the rustic/dark-cave look.
5. Seam floor, HoleGrid, spawn floor, PlayerMoves and FallSave: walk, jump and vault across the
   seam floor, landing, steps and lips; confirm the floor is flush, solid and queryable, trim does
   not catch feet, hole-grid slabs are solid, water does not block vault/climb probes, and ground
   memory remembers only real colliding floors.

