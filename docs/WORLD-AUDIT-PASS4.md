# WORLD-AUDIT-PASS4 - world / walk-around lane, Pass 4

Pass 4 of the world / walk-around lane, starting from current main after the pass 3 close-out (`1af45494`) and current main sync (`319bb349`). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - Map Top travel door lamp brightness lowered below glare

- **Fault / gap:** Map-only `Server/Top/HG_TravelDoors.luau` still built its door gem PointLight at Brightness 1.4 and Range 20, so the live map top door script could bloom hot at night even after the shared TravelDoors source was lowered in pass 3.
- **Fix:** Lowered the Top HG_TravelDoors door lamp Brightness to 1.15 in the map top script; kept Range 20, Cfg.code.gem colour, shadows off, non-colliding/non-touch gem and the handle prompt contract unchanged.
- **Test:** `scripts/test/test_world_pass4_round1.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - BETA DeepWellClient bounded findWait and remotes early return

- **Fault / gap:** BETA `DeepWellClient.luau` still used an unbounded `while not found do` loop for `findWait`, so a missing `DeepWellRemotes` or remote could hang the client forever instead of leaving the rest of the HUD running.
- **Fix:** Replaced BETA `findWait` with the map's bounded `tries` loop returning nil, added the 30-try `DeepWellRemotes` early return and 5-try waits for GetState/Pull/Open, matching the map copy.
- **Test:** `scripts/test/test_world_pass4_round2.py` failed first (2 tests failed first), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - Both DeepWellClient copies guard viewport width and BETA height

- **Fault / gap:** Both DeepWellClient copies returned raw `camera.ViewportSize.X or 320` from viewportW, and BETA returned raw `ViewportSize.Y or 720` from viewportH, so a NaN or infinite viewport could break the deep well screen fit and size math.
- **Fix:** Both copies now return `finiteNumber(camera and camera.ViewportSize.X, 320)` from viewportW, and BETA viewportH returns `finiteNumber(camera and camera.ViewportSize.Y, 720)`; map still has no viewportH, helper and 320 fallback kept.
- **Test:** `scripts/test/test_world_pass4_round3.py` failed first (2 tests, 2 failures), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - BETA FallRig start guarded against double starts

- **Fault / gap:** BETA `FallRig.luau` still had an unguarded `FallRig.start()` that rebuilt and parented the rig every call, so a repeated start could destroy and recreate the fall rig under a player.
- **Fix:** Added the map's `local started = false` flag and `if started then return end` / `started = true` guard before `FallRig.build()` in BETA; kept the map-only `HG_Beta_PlaceInfo` guard map-only.
- **Test:** `scripts/test/test_world_pass4_round4.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - BETA FallSave start guarded against duplicate loops

- **Fault / gap:** BETA `FallSave.luau` had an unguarded `FallSave.start()`, so a second start would connect another Heartbeat step and duplicate fall/save work.
- **Fix:** Added the map's `local started = false` flag with `if started then return end` and `started = true` before `fixStraySpawns()` and Heartbeat connect in BETA; kept spawn cleanup and heartbeat contract.
- **Test:** `scripts/test/test_world_pass4_round5.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - BETA FallControl returns safe values when no player exists

- **Fault / gap:** BETA `FallSave.luau` FallControl used `Players:GetPlayers()[1]` without a nil check, so calling Count or Forget with no player passed nil into FallSave helpers instead of returning a safe value.
- **Fix:** Added the map's `if not who then` guard in BETA FallControl: Count returns 0 and other actions return nil before the normal Count/Forget branches.
- **Test:** `scripts/test/test_world_pass4_round6.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - BETA UndergroundLight leave rejects non-finite surface hour

- **Fault / gap:** BETA `UndergroundLight.luau` leave restored `Lighting.ClockTime` from any number `HG_Hour`, so a NaN or infinite hour attribute could set an invalid surface clock.
- **Fix:** BETA leave now requires `type(hour) == "number"` plus self-equality and finite-bounds checks before writing `Lighting.ClockTime`, matching the map copy.
- **Test:** `scripts/test/test_world_pass4_round7.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - BETA UndergroundLight remembers and holds its cave preset clock

- **Fault / gap:** BETA `UndergroundLight.luau` did not store the active cave preset or restore its clock when a surface write slipped in, so the sun and sky could drift during a cave visit on the BETA client.
- **Fix:** Added `local activePreset = nil`, set it in enter, cleared it in leave, and added the map's heart-beat clock hold restoring `activePreset.clock` when `Lighting.ClockTime` drifts by more than 0.01.
- **Test:** `scripts/test/test_world_pass4_round8.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - BETA UndergroundLight respects area list backoff

- **Fault / gap:** BETA `UndergroundLight.luau` passed `freshAreas()` straight into `CaveLight.pick`, so while the shared area list was on its 10 s backoff nil looked like the surface and could make the client leave the cave lighting early.
- **Fix:** Added the map's `local areasNow = freshAreas()` with `if not areasNow then return end` before `CaveLight.pick(position, areasNow)`, keeping the current area during backoff.
- **Test:** `scripts/test/test_world_pass4_round9.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - BETA cavern lantern cage and core no longer block movement

- **Fault / gap:** BETA `VillageCavern.luau` built the lantern cage and seam core without collision/query/touch flags, so players could bump or snag on decorative cave lanterns and cores while jumping and moving.
- **Fix:** Added `{ CanCollide = false, CanQuery = false, CanTouch = false }` to the BETA lantern cage and kept the core's Transparency 0.1 with the same non-blocking flags, matching the map copy.
- **Test:** `scripts/test/test_world_pass4_round10.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - BETA cavern rail, sleeper and ore heap no longer block movement

- **Fault / gap:** BETA `VillageCavern.luau` left the timber rail, sleepers and ore heap collidable/queryable, so decorative mine-cart pieces could snag players walking and jumping through the cavern.
- **Fix:** Added `{ CanCollide = false, CanQuery = false, CanTouch = false }` to BETA Rail, Sleeper and Ore heap lines, keeping Ore heap Transparency 0.1 and the cart parts, matching the map copy.
- **Test:** `scripts/test/test_world_pass4_round11.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - BETA cavern arena matches the map muted floor, inset and rim

- **Fault / gap:** BETA `VillageCavern.luau` still built the vault boss arena with bright floor/inset colours, a neon violet rim at Transparency 0.35 and colliding inset/rim parts, so the live BETA arena glared and could snag movement unlike the muted map arena.
- **Fix:** Changed BETA Arena floor to RGB 112/116/122 Slate, Arena inset to 132/136/142 Cobblestone with non-blocking flags, and Arena rims to 110/92/160 Glass Transparency 0.55 with non-blocking flags, matching the map copy; stage light kept.
- **Test:** `scripts/test/test_world_pass4_round12.py` failed first (2 tests, 2 failures), then passed (2 tests OK; map floor/light mood tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - BETA Guidance legacyKind detects string-keyed cores

- **Fault / gap:** BETA `Guidance.luau` legacyKind only checked `#profile.cores > 0`, so an old save whose core keys became strings after a round trip looked empty and restarted the player at TAKE THE CORE.
- **Fix:** Added the map's `pairs(profile.cores)` fallback returning `took` for any non-empty core table before the wallet check, keeping existing tutorial/pick/#cores evidence.
- **Test:** `scripts/test/test_world_pass4_round13.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - BETA Guidance saves a reset daily window once

- **Fault / gap:** BETA `Guidance.luau` publishDaily reset daily slots in memory but never saved the reset, so a new daily window could be lost until some other save happened.
- **Fix:** Added the map's `local reset = false` flag, set it when a daily window changes, and called `stash(player, s, true)` once after the loop when reset.
- **Test:** `scripts/test/test_world_pass4_round14.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - BETA Guidance tick ignores non-finite dust and pulls

- **Fault / gap:** BETA `Guidance.luau` tick accepted any number dust or pulls attribute, so NaN or infinite attributes could poison earned totals or pull counts.
- **Fix:** Added self-equality and finite-bounds checks to BETA tick's dust and pulls guards, matching the map copy and keeping dust earning/lastDust/pulls updates.
- **Test:** `scripts/test/test_world_pass4_round15.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - BETA Guidance ignores non-finite pick counts for the buy step

- **Fault / gap:** BETA `Guidance.luau` tick accepted any BETA_Pick number at 2 or more, so an infinite pick attribute could mark s.bought and complete the buy-pick step without a real purchase.
- **Fix:** Added the map's inner finite guard for pick before `s.bought = true` and the buy_pick acceptance/stash block, keeping the numeric >=2 guard and Pass 3 round 10 comment.
- **Test:** `scripts/test/test_world_pass4_round16.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - RusticLook brazier light lowered below glare in both copies

- **Fault / gap:** Both `RusticLook.luau` copies built brazier PointLights at Brightness 1.25 and flickered from base 1.25 with Range 22, leaving one of the brightest walk-around lights at the plaza braziers.
- **Fix:** Lowered brazier `light.Brightness` and its flicker base from 1.25 to 1.15 in BETA and map copies; kept Range 22, flame colour, shadows off and brazier count unchanged.
- **Test:** `scripts/test/test_world_pass4_round17.py` failed first (2 tests, 1 failure), then passed (2 tests OK plus pass1 round9 OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - RusticLook hanging lantern light lowered to 1.15 in both copies

- **Fault / gap:** Both `RusticLook.luau` copies built string-mounted hanging lantern PointLights at Brightness 1.2 and flickered from base 1.2, keeping extra glare along festival strings.
- **Fix:** Lowered hanging lantern `light.Brightness` and flicker base from 1.2 to 1.15 in BETA and map copies; kept Range 12, shadows off, lantern geometry and count.
- **Test:** `scripts/test/test_world_pass4_round18.py` failed first (2 tests, 1 failure), then passed (2 tests OK plus pass1 round9 OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell sign light lowered to 1.15 in both copies

- **Fault / gap:** Both `DeepWell.luau` copies built the board sign SurfaceLight at Brightness 1.2 with Range 18, leaving a bright sign glow at the well approach.
- **Fix:** Lowered `signLight.Brightness` from 1.2 to 1.15 in BETA and map copies; kept Range 18, warm colour 255/214/150, front face and parent, and left the pinned seam face light unchanged.
- **Test:** `scripts/test/test_world_pass4_round19.py` failed first (2 tests, 2 failures (one test pin typo)), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - VillageCavern crest light lowered to 1.15 in both copies

- **Fault / gap:** Both `VillageCavern.luau` copies built the mouth Crest PointLight at Brightness 1.2 with Range 28, leaving a wide warm glow around the cavern entrance.
- **Fix:** Lowered `crestLight.Brightness` from 1.2 to 1.15 in BETA and map copies; kept Range 28, colour 185/148/90, shadows off, crest mesh/parent and pinned tier glowBrightness values unchanged.
- **Test:** `scripts/test/test_world_pass4_round20.py` failed first (2 tests, 1 failure), then passed (2 tests OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 4 close-out

- **Result:** 20 of 20 fresh rounds fixed, each with a failing test first, a real fix, a passing
  focused test, proof here, a `docs/PROOF-LEDGER.md` row, a Central-time `FROM: BUCK` `claim holds;`
  board heading, a commit and a push. All rows are TEST ONLY with **0 Studio Play frames**.
- **Round commit hashes:** R1 `07afbcea`, R2 `5d6e2ebe`, R3 `b4d7abbe`, R4 `d64a4952`,
  R5 `905419c9`, R6 `1597204d`, R7 `d7b0b3f9`, R8 `98d0b38c`, R9 `4602314d`, R10 `e2211a2f`,
  R11 `d4efa0dd`, R12 `6299289f`, R13 `4fbe8d4e`, R14 `38e05895`, R15 `0131e95d`, R16 `c36c00c8`,
  R17 `221e708d`, R18 `0195281e`, R19 `e5792e87`, R20 `cd44905b`.
- **Coverage:** travel doors and prompts (map Top `HG_TravelDoors` lamp 1.4 to 1.15; DeepWellClient
  bounded `findWait`, missing-remotes early return and finite viewport width/height guards); clipping
  and loops (BETA `FallRig` and `FallSave` once-only starts, `FallControl` no-player guard,
  `UndergroundLight` finite `HG_Hour`, `activePreset` clock hold and `freshAreas` backoff;
  `VillageCavern` lantern cage, core, rail, sleeper, ore heap and arena inset/rim non-blocking flags
  plus muted map arena look); readouts and saves (`Guidance` string-keyed core legacy fallback,
  daily reset save, finite dust/pulls and finite pick guard); glare cuts (`RusticLook` brazier and
  hanging lantern brightness/flicker 1.15, `DeepWell` sign light 1.15, `VillageCavern` crest light
  1.15).
- **Full suite on merged main:** On `c885a8d9` at 4326 tests ran in 63.974s with FAILED
  (errors=3, skipped=1838). The only remaining errors are outside-lane on remote main:
  `test_map_pass3_round5.MapPass3Round5` (three card-page tests) stops in setUp because the
  floating-card lane's `GirlCardsClient.luau` no longer holds the old `layoutFilters()\n\ntask.spawn`
  substring; that file is not touched by this lane. The stale old pin in
  `scripts/test/test_map_pass5_round19.py` for our DeepWellClient viewport guard was updated from
  raw `or 320` to `finiteNumber(..., 320)` and passes. The earlier movement pass 10 and pickaxe
  heading/ledger failures did not appear on this run. Optional Pillow is missing in the cloud VM;
  tests needing it stop at import and are not broken code.
- **Lock / safety:** `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; NPC,
  pickaxe/mining and floating-card lane sources untouched; no save, no publish, no Studio bridge
  write. v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.

### Studio Play checklist - owed on TahaLaptop (TEST ONLY, 0 Play frames here)

1. Map Top travel door and DeepWellClient: view the map top door gem at night and confirm no bloom
   while the prompt still opens; test the Deep Well screen with missing/late remotes and on
   narrow/wide screens with camera swaps to confirm it fits or stays off without hanging.
2. FallRig, FallSave and FallControl: trigger repeated starts, fall and respawn, leave/rejoin, and
   confirm the fall rig builds once, FallSave binds one loop, stray spawns stay disabled and
   no-player Count/Forget return cleanly.
3. UndergroundLight and Guidance: enter/exit caves and confirm the preset clock holds while inside,
   area backoff does not drop the cave look and surface lighting returns cleanly; load old saves
   with string-keyed cores, let a daily window reset and relog, and confirm finite dust/pulls and
   pick counts do not complete steps wrongly.
4. VillageCavern: walk and jump past lanterns, cores, rails, sleepers, ore heap and arena rim and
   confirm no snags; view the muted arena floor/inset/Glass rim at night with the stage light.
5. RusticLook brazier/hanging lantern, DeepWell sign and VillageCavern crest: view each at night
   and confirm lowered brightness removes glare while keeping warm colour and readable shapes.

