# WORLD-AUDIT-PASS5 - world / walk-around lane, Pass 5

Pass 5 of the world / walk-around lane, starting from current main (`8237368b`, after pass 4 close-out `fe128117`). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - RusticLook post lantern down to 1.15

- **Fault / gap:** BETA and map RusticLook kept the big lantern post at Brightness 1.25, above the 1.15 glare band lowered in pass 4 for braziers and hanging lanterns.
- **Fix:** Lowered the big post lantern to 1.15 in both RusticLook copies while keeping the range and flicker rule.
- **Test:** `scripts/test/test_world_pass5_round1.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - ToolInput lantern light down to 1.15

- **Fault / gap:** The held lantern PointLight in BETA and map ToolInput ran Brightness 1.4, above the 1.15 light band.
- **Fix:** Lowered the held lantern light and its equality guard from 1.4 to 1.15 in both ToolInput copies.
- **Test:** `scripts/test/test_world_pass5_round2.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - BETA mouth lamp muted Glass

- **Fault / gap:** BETA VillageCavern still built the mouth lamp as Neon 255,200,140 with light 255,198,140; the map copy had already muted it to Glass 185,146,96.
- **Fix:** Matched BETA mouth lamp to the map: Glass part and PointLight colour 185,146,96, keeping Brightness 1.1.
- **Test:** `scripts/test/test_world_pass5_round3.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - BETA shaft lanterns muted Glass 0.9

- **Fault / gap:** BETA VillageCavern shaft lanterns were Neon 255,204,132 with glow 1.15 and colour 255,198,132; the map copy had Glass 185,148,92 and glow 0.9.
- **Fix:** Matched BETA shaft lanterns to the map: Glass part colour 185,148,92, glow 0.9 and glow colour 185,148,96.
- **Test:** `scripts/test/test_world_pass5_round4.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - BETA beacon cap muted Glass 0.70

- **Fault / gap:** BETA beacon caps were Neon slabs at Transparency 0.45; the map copy already used muted Glass 0.70.
- **Fix:** Matched BETA beacon caps to the map: Glass, Transparency 0.70, keep CanCollide false.
- **Test:** `scripts/test/test_world_pass5_round5.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - BETA quest marker and post muted

- **Fault / gap:** BETA quest marker was near-white 250,244,230 and the post bright gold 228,178,106; the map copy had muted 160,152,136 and 180,140,84.
- **Fix:** Matched BETA quest marker and post colours to the map, keeping both parts and layout.
- **Test:** `scripts/test/test_world_pass5_round6.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - BETA arena brazier bowl and fire muted

- **Fault / gap:** BETA arena brazier bowl was Neon 255,120,60 with orange fire 255,130,70; the map copy had Glass 190,100,55 and fire 190,105,60.
- **Fix:** Matched BETA arena brazier to the map: Glass bowl colour 190,100,55 and fire colour 190,105,60, fire Brightness stays 0.9.
- **Test:** `scripts/test/test_world_pass5_round7.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - BETA seam cut face/shard/crack non-query

- **Fault / gap:** BETA seam Cut face, shards and crack strips could still answer queries and touches; the map copy set CanQuery and CanTouch false on all three.
- **Fix:** Set CanQuery = false and CanTouch = false on BETA seam Cut face, shard parts and crack strips to match the map.
- **Test:** `scripts/test/test_world_pass5_round8.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - BETA seam cut face dark formula

- **Fault / gap:** BETA seam Cut face still lerped toward white (255,255,255 at 0.45); the map copy used dark 72,74,80 at 0.70.
- **Fix:** Matched BETA seam pale formula to the map dark target, removing the white lerp.
- **Test:** `scripts/test/test_world_pass5_round9.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - BETA surface seam base rock and FloorY

- **Fault / gap:** BETA surface seams sat at y offset 2.2 with no Base rock or FloorY, so they could sink or leave a gap; the map copy raised them to 3.4 and added floor data.
- **Fix:** Matched BETA surface seams to the map: raised offset 3.4, set FloorY ground.Y, added non-blocking Base rock under each seam.
- **Test:** `scripts/test/test_world_pass5_round10.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - BETA seam nodes nil guards

- **Fault / gap:** BETA VillageCavern assumed the seam nodes folder existed when marking old nodes and moving new seams to a stash; the map copy guarded both with if nodes.
- **Fix:** Added the map nil guard around old seam marking and the seam stash block in BETA.
- **Test:** `scripts/test/test_world_pass5_round11.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - BETA Guidance accept toasts

- **Fault / gap:** BETA Guidance.accept returned silently when a step was active or accepted; the map copy set BETA_Toast for accepted quests and the already-active starter step.
- **Fix:** Ported the map accept feedback into BETA: accepted toast and already-active first_seam toast with BETA_ToastAt.
- **Test:** `scripts/test/test_world_pass5_round12.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Guidance daily pay retries without well

- **Fault / gap:** BETA Guidance payDaily marked a daily slot paid before checking the Deep Well and ignored addDust failures; the map copy returned without a well and only marked paid after dust rose.
- **Fix:** Ported the map payDaily retry: return when no well, keep slots unpaid, pay inside pcall, mark paid only when dust rises, stash only when paid.
- **Test:** `scripts/test/test_world_pass5_round13.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Guidance sweep reads all seams

- **Fault / gap:** BETA Guidance sweepCheck only read BETA_Nodes and skipped when that folder was missing; the map copy also reads Shared.Seams.all and stashes changed daily state.
- **Fix:** Ported the map sweepCheck: Seams.all with BETA_Nodes fallback, seen dedupe, changed flag and stash.
- **Test:** `scripts/test/test_world_pass5_round14.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Guidance dark tier only counts accepted step

- **Fault / gap:** BETA Guidance set s.dark to 1 whenever a player went below y -55, even before the dark_tier step was accepted; the map copy required the accepted dark_tier step.
- **Fix:** Ported the map guard: only set s.dark when STEPS[s.step].key is dark_tier and s.accepted is true.
- **Test:** `scripts/test/test_world_pass5_round15.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - FallSave watches connections and clears on leave

- **Fault / gap:** BETA FallSave left CharacterAdded connections attached after a player left and did not ignore a stale character callback; the map copy stored and disconnected each watch connection.
- **Fix:** Ported the map watchConns table, stale character guard, and disconnect cleanup on PlayerRemoving to BETA FallSave.
- **Test:** `scripts/test/test_world_pass5_round16.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - FallSave teleport jump guard

- **Fault / gap:** BETA FallSave only forgot ground after a 60-stud move when Y stayed above the drop line, so a fast one-frame teleport could be pulled back; the map copy tracked per-frame jump over 45 studs.
- **Fix:** Ported map prevPos tracking: measure one-frame jump, treat jump > 45 as teleport to forget old ground, and clear prevPos on forget, respawn, and leave.
- **Test:** `scripts/test/test_world_pass5_round17.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Deep Well SHARDS chip parented

- **Fault / gap:** BETA DeepWellClient created the DustChip frame and children but never parented the chip to gui, so the SHARDS readout could not show.
- **Fix:** Added the map dustChip.Parent = gui line to BETA DeepWellClient.
- **Test:** `scripts/test/test_world_pass5_round18.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - MineLife pickup hint finite width

- **Fault / gap:** MineLifeClient screenWidth accepted NaN and infinite viewport widths in both copies because only type and <= 0 were checked.
- **Fix:** Added finiteNumber and used it in screenWidth in both copies, rejecting NaN and +/-infinity before the 320 fallback.
- **Test:** `scripts/test/test_world_pass5_round19.py` failed first (1 error (finiteNumber missing)), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TravelDoors prompt cleanup

- **Fault / gap:** TravelDoorsClient kept its custom travel prompt button visible when a door prompt was disabled or destroyed without a normal PromptHidden; prompt guard connections were absent.
- **Fix:** Added enabled/parent check that clears selectedPrompt in refreshPrompt, and one-time AncestryChanged and Enabled listeners that drop the button when a door prompt is removed or disabled, in both copies.
- **Test:** `scripts/test/test_world_pass5_round20.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 5 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first, a real fix, a passing focused test, a proof section and a `world pass 5` ledger row. All TEST ONLY, 0 Studio Play frames, no save or publish.
- **Final full suite:** run on merged main `f6c3a339`: **4403 tests in 67.524s, failures=8, errors=4, skipped=1845**. Pass 5 focused tests `test_world_pass5_round1.py` to `round20.py` pass; `test_map_pass6_round8.py` MineLife pin passes after the round 19 regression fix.
- **Remaining failures and errors are not pass 5 changes:** 3 errors in `test_map_pass3_round5` touch the cards client `GirlCardsClient` (card lane or guardian, not edited here); 1 error and 6 copy-mismatch failures on `VillageReveal`, `VaultFix`, `RusticLook` and `DayCycle` come from existing BETA/map differences after map audit round 15; 1 failure `test_map_pass8_round10` targets read-only `GuidanceHud` (Boofy's file, not edited here). No pass 5 source file or pin remains failing.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Walk the village at day and night: post lanterns, held lantern and seam faces no longer glare.
  - [ ] Walk the mine mouth and shaft: mouth lamp and shaft lanterns read soft; no bloom.
  - [ ] Walk the arena and beacons: brazier, beacon caps and quest board read muted.
  - [ ] Jump and move at surface seams: no sink or snag; veins/fragments do not catch queries or touches.
  - [ ] Break seams and open Guidance: sweep counts every seam; dark tier only counts after accepting; accept toasts show; daily Shards pay once when a well exists.
  - [ ] Fall, teleport and respawn: FallSave does not pull a teleported player back; respawn watch connections are clean.
  - [ ] Open the Deep Well: SHARDS chip shows at top right; close it; check refusal line.
  - [ ] Pick up a core on a narrow phone: pickup hint fits 320 px and does not corrupt on resize.
  - [ ] Stand at a travel door: prompt button appears; leave, disable or rebuild the door and the button hides; refusal line fits.
  - [ ] Re-check all items in Studio Play on TahaLaptop; 0 Play frames recorded here.
