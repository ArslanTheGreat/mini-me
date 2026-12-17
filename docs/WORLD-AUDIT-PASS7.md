# WORLD-AUDIT-PASS7 - world / walk-around lane, Pass 7

Pass 7 of the world / walk-around lane, starting from current main after pass 6 close-out. All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, too-bright white lights (spawn and seams), prompts, travel doors and FallSave. Each round writes a failing test first, makes a real fix, runs the focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - BETA VillageCavern MoodLight boot

- **Fault / gap:** BETA VillageCavern boot started RusticLook and the matte seam pass but never started MoodLight, while the module exists in both places and the map starts it. The finished BETA town kept bright white map surfaces and uncapped lights.
- **Fix:** BETA VillageCavern now requires MoodLight after RusticLook and calls MoodLight.start() before the matte seam pass, matching the map.
- **Test:** `scripts/test/test_world_pass7_round1.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - FindGround lips and seam ledge touch flags

- **Fault / gap:** FindGround set CanCollide and CanQuery on its generated rock lips and seam ledge but left CanTouch at the default true, unlike its steps, so touch probes and touch events could still fire on the trim.
- **Fix:** Set CanTouch = false on both generated Find lip parts and the Seam ledge in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass7_round2.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - FloorPatch ground check overlap fallback

- **Fault / gap:** FloorPatch.hasGround relied only on a raycast, which ignores CanQuery=false floors, so it could add unnecessary slabs on top of real shipped ground.
- **Fix:** Kept the collision-filtered ray and added a RespectCanCollide overlap fallback that excludes the new patch folder, and passed the folder into hasGround.
- **Test:** `scripts/test/test_world_pass7_round3.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - FallSave non-finite root guard

- **Fault / gap:** FallSave.step read root.Position without checking finiteness. A NaN or infinite physics position made every comparison false and poisoned prevPos, so the ground net could not rescue the player.
- **Fix:** Added finitePosition and skip the frame (clearing last and prevPos for that player) before the pinned position block in BETA and map FallSave.
- **Test:** `scripts/test/test_world_pass7_round4.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - HoleGrid walkOnly does not mark started

- **Fault / gap:** HoleGrid.start(walkOnly) created an empty grid folder and set started = true even though it filled no slabs, so a later real fill call returned early and the holes stayed open.
- **Fix:** Return #holes, filled before started = true when walkOnly is true, keeping the started guard for real fills in BETA and map copies.
- **Test:** `scripts/test/test_world_pass7_round5.py` failed first (1 error (substring not found)), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - RushHud finite countdown

- **Fault / gap:** RushHud.drawLine passed Rush_Left straight to math.floor and string.format %d. A NaN or infinite attribute crashed the HUD refresh instead of showing a safe countdown.
- **Fix:** Added secondsLeft that rejects non-numeric, NaN and infinite values, then clamps floor to 0..86400 in BETA and map RushHud.
- **Test:** `scripts/test/test_world_pass7_round6.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - QualityClient LOW keeps disabled lights off

- **Fault / gap:** QualityClient.lowLight saved a light's enabled state but then set Enabled purely from its index parity, so entering LOW could turn on lights that were already disabled.
- **Fix:** lowLight now saves the original Enabled state once and only enables a light in LOW when it was originally on and its index is even, in BETA and map copies.
- **Test:** `scripts/test/test_world_pass7_round7.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - QualityClient settings camera rebind

- **Fault / gap:** The QualityClient settings panel connected only the camera present when openSettings first ran. If CurrentCamera appeared later or was swapped, the panel never reconnected and stopped following viewport changes.
- **Fix:** Added placePanel and bindCamera that disconnect the old ViewportSize connection, follow workspace CurrentCamera changes, and resize the settings panel; kept the pinned 1280 finite fallback and map copy in sync.
- **Test:** `scripts/test/test_world_pass7_round8.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - VillageReveal single card-open listener

- **Fault / gap:** VillageReveal.show connected a fresh HG_RevealCardOpen listener on every reveal and never disconnected it, stacking duplicate handlers and repeated hide/show work with every drop.
- **Fix:** Removed the listener from show and registered one script-load listener at the end of both BETA and map VillageReveal.
- **Test:** `scripts/test/test_world_pass7_round9.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - GuidePanel page guard

- **Fault / gap:** GuidePanel.openPanel accepted any truthy floor attribute and wrote it straight into page, so a NaN or unknown floor could poison the lookup and draw path.
- **Fix:** Only assign page when the floor is a finite number and Guidebook.floors has that page, in both BETA and map copies.
- **Test:** `scripts/test/test_world_pass7_round10.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - TalkBox hides for guide, gemkin and settings panels

- **Fault / gap:** TalkBox.panelOpen only checked old bag/gems/shop ScreenGuis, so opening the guidebook, Gemkin panel or settings panel over an active talk box left the talk open and walking frozen.
- **Fix:** panelOpen now treats a non-empty EdgeMenu as an open panel and checks visible SnipeHud frames HG_Guidebook, HG_Gemkin and HG_Settings before the old ScreenGui list, in both copies.
- **Test:** `scripts/test/test_world_pass7_round11.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - TravelDoors ground ray flags

- **Fault / gap:** BETA and the map Server TravelDoors.groundAt ray had no RespectCanCollide or IgnoreWater flags, unlike the map Top copy, so arrival ground could land on water or non-colliding parts.
- **Fix:** Set ray.RespectCanCollide = true and ray.IgnoreWater = true in groundAt for BETA and map Server TravelDoors; map Top already had both.
- **Test:** `scripts/test/test_world_pass7_round12.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TravelDoors BETA save failure refusal

- **Fault / gap:** BETA TravelDoors logged a failed save before travel but still called TeleportAsync, so a player could leave the server with an unsaved profile.
- **Fix:** Store the attempt token, and when Save exists but pcall fails or returns false, call finish with a save refusal and return before attempt, matching the map Top requirement.
- **Test:** `scripts/test/test_world_pass7_round13.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - FindGround overlap ground checks

- **Fault / gap:** FindGround measured plinth and seam grounding with unfiltered rays, which ignore CanQuery=false floors, so it could undercount grounded plinths or add a redundant seam ledge over real ground.
- **Fix:** Added a folder-excluded RespectCanCollide OverlapParams GetPartBoundsInBox helper solidGroundAt and used it for plinth and seam checks in both copies; kept the ledge touch flags.
- **Test:** `scripts/test/test_world_pass7_round14.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - SeamFloor ground rays ignore water

- **Fault / gap:** SeamFloor.floorParams set RespectCanCollide and an exclude filter but not IgnoreWater, so a water part could be hit as the seam floor and suppress or misplace the slab.
- **Fix:** Added params.IgnoreWater = true to floorParams in BETA and map SeamFloor while keeping collision, exclude and pinned ray lines.
- **Test:** `scripts/test/test_world_pass7_round15.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - UltimateCinema duration guard

- **Fault / gap:** UltimateCinema.play trusted opts.seconds after tonumber, so NaN, infinity or a non-positive value could make the span NaN or divide by zero and strand the Scriptable camera until the watchdog failed.
- **Fix:** After the pinned seconds line, fall back to Cinema.SECONDS unless seconds is finite, positive and at most 20 in BETA and map copies.
- **Test:** `scripts/test/test_world_pass7_round16.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TreeDepthClient resets lastPos on root change

- **Fault / gap:** TreeDepthClient stored lastPos across respawns and root swaps, so the first tick with a new HumanoidRootPart measured a huge jump as a walk and could fire a fake canopy rustle.
- **Fix:** Track lastRoot in both copies and clear lastPos when the root is missing or changes, before the moved calculation.
- **Test:** `scripts/test/test_world_pass7_round17.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - MoodLight refresh honors HG_MoodOff

- **Fault / gap:** MoodLight.start checked HG_MoodOff, but MoodLight.refresh called scan directly and toned the map again even when the off attribute was set.
- **Fix:** refresh now checks the off attribute, prints that it is off and returns zero counts before scanning, in both identical copies.
- **Test:** `scripts/test/test_world_pass7_round18.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - GemkinPanel follows CurrentCamera swaps

- **Fault / gap:** GemkinPanel bound its ViewportSize handler once at load to the first camera, so after a camera swap or respawn the panel stopped refitting and the button stopped moving.
- **Fix:** Added bindCamera with boundCamera, hasBound and viewportConnection state, disconnect of the old connection, CurrentCamera rebind, and placeButton/fitPanel calls, in both copies.
- **Test:** `scripts/test/test_world_pass7_round19.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - FloorPatch.start is idempotent

- **Fault / gap:** FloorPatch.start destroyed and rebuilt its folder on every call, so repeated boot or reload calls could raze the patched slabs and rebuild them.
- **Fix:** Added a module started flag in both copies; start returns early after the first successful run and sets started after the folder exists.
- **Test:** `scripts/test/test_world_pass7_round20.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 7 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing-test-first focused test `scripts/test/test_world_pass7_round1.py` to `round20.py`, a real fix, proof above and a `world pass 7` ledger row 1 to 20 with commit hashes. All TEST ONLY, 0 Studio Play frames, no save or publish. `SAVE-LOCK.md`, Boofy's 13 read-only files and other lanes untouched; v794 baseline, R6/C0 only, never `Right Shoulder.Transform`, no R15.
- **Focused checks:** all 20 focused `test_world_pass7_roundN` tests pass; active pins run each round passed (`test_world_pass3_round19`, `test_travel_doors`, `test_world_pass6_round20`, `test_round15_audit`, `test_ultimate`, `test_light_mood`, `test_world_pass2_round16/17`, `test_world_pass2_round3/4`, `test_world_pass1_round18/19`, plus pass 7 R1/R2/R3 regressions).
- **Merge note:** one stale duplicate pending ledger row 2 came from an auto-merge; it was removed and all 20 rows are unique with hashes.
- **Final full suite (current main merged, 4658 tests):** `Ran 4658 tests in 67.577s`, **failures=1, skipped=1889**. The single failure is outside the world lane: `scripts/test/test_map_pass10_round14.py` pins `if hum.Health <= 0 then`, while current main `ToolUse.bandage` uses the guarded `hp <= 0` form. Left untouched per lane rules.
- **Checks:** `python3 scripts/proof_ledger.py --check` and `python3 scripts/maintain.py --check --tests 4658` pass; progress feed, docs and links are consistent; 4658 tests mirrored.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY, 0 Play frames recorded):**
  - [ ] Spawn and village lights: no too-bright white map surfaces or uncapped lights after BETA VillageCavern boot; MoodLight stays off when HG_MoodOff is set, including after refresh or respawn.
  - [ ] HUD and buttons: the talk box closes when the guidebook, Gemkin panel or settings panel opens; Gemkin button and panel follow a camera swap; RushHud countdown is finite; QualityClient LOW keeps originally disabled lights off and the settings panel follows the camera.
  - [ ] Solid ground and seams: find plinths and timber seam feel solid with no touch probes firing; seam floor lands on real ground over water; patch slabs stay after repeated starts; FallSave rescues after a bad or NaN root position.
  - [ ] Prompts and travel doors: GuidePanel opens only valid floor pages; TravelDoors arrival lands on solid ground and ignores water; BETA travel refuses when the pre-travel save fails (TEST ONLY, no save); prompt visibility still reads right.
  - [ ] Cinematic and trees: a bad hit duration falls back to 3.5 s and returns the camera; walking under trees after a respawn does not fire a fake rustle.
  - [ ] Re-check every item in Studio Play on TahaLaptop; 0 Play frames recorded in this pass.

