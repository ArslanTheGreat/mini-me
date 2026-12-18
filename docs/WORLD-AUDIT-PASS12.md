# WORLD-AUDIT-PASS12 - world / walk-around lane, Pass 12

Pass 12 of the world / walk-around lane, starting from the newest fetched main (`6dcb7344`, pass 11 closed on main and pass 12 was free). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, prompts, travel doors, seam floor and rush, lighting, guide/cards, talk/photo mode, bag/gear, wallet and claim. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical (map-only branches kept), records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass12/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 12 vs passes 1 to 11:** every round names a fresh fault and source line not fixed by passes 1 to 11. Pass 12 covers raw wallet list values, SeamWalk non-finite start home, UltimateBar payload seconds type, PhotoHelper shot range clamps, FindGround plinth self-ground, DayCycle dark-zone attribute type, MoodLight negative light caps, RusticFinish folder guard, HudClient panel line entries, TalkBox UTF-8 truncation, GearPanel stale tabs, BagClient SnipeHud type, AreaLight light counter reset, SeamRush forced tier validation, TravelDoors sourceId type guard, WorldPaint paint-off attribute type, Claim collect pending finiteness, RusticLook repaint counters, HoleGrid inclusive mine bounds and Claim simulateReturn hours finiteness.

## Round 1 - WalletLogic.held sanitizes raw wallet values

- **Fault / gap:** `held()` passed `wallet[kind]` straight into `math.floor` and a positive test, so a string or table value errored the HUD list and a non-finite number printed inf.
- **Fix:** read `raw` and accept only a finite positive number before `math.floor`, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass12_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 5 only guarded wallet and kind types in `add` and `spend`; neither pass touched `held`.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `c5d2dd43`.

## Round 2 - SeamWalk.next returns home for a non-finite start point

- **Fault / gap:** next() returned 0, 0, "hold", 0 when px or pz was NaN or infinite, pulling a body to the origin instead of holding it at home.
- **Fix:** next() returns hx, hz, "hold", SeamWalk.clearance(hx, hz, seams) when home is finite, then falls back to 0, 0, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 1 fixed pullOut only; next kept the 0, 0 fallback and no pass touched it.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `9946316f`.

## Round 3 - UltimateBar guards payload seconds type

- **Fault / gap:** the HG_Ultimate handler called tonumber(payload.seconds) directly, so a table or boolean seconds errored before Cinema.play could use its default.
- **Fix:** clear rawSeconds to nil unless it is a number or string before tonumber, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 10 guarded Cinema.play seconds; UltimateBar's payload read was never touched.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `85030c26`.

## Round 4 - PhotoHelper clamps shot distance and height

- **Fault / gap:** shoot() accepted any finite distance and height, so a negative distance put the camera behind the target and a huge height put it out of the map.
- **Fix:** clamp distance to 2..200 and height to 0.5..50 after finiteNumber, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 10 round 9 only set IgnoreWater on the shoot rays; no pass clamped the shot range.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `4e143368`.

## Round 5 - FindGround plinth check excludes the plinth itself

- **Fault / gap:** solidGroundAt for each find plinth excluded only the new folder, so the plinth part counted as ground and every plinth reported grounded over open air.
- **Fix:** probe below the plinth at Y - 0.4 for 1.0 and exclude both folder and plinth, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** passes 1 to 11 never changed the FindGround ground probe.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `cd45ec1b`.

## Round 6 - DayCycle.apply requires boolean true for HG_DarkZone

- **Fault / gap:** apply() stopped the surface clock on any truthy HG_DarkZone attribute, so a saved string or number attribute froze the surface light.
- **Fix:** require the attribute to be boolean true, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 14 fixed heartbeat dt and pass 10 round 1 fixed fill values; neither checked the dark-zone attribute type.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `34dbf0ae`.

## Round 7 - MoodLight.capLight clamps negative brightness and range

- **Fault / gap:** capLight sent NaN and negative infinity to 0 but let an ordinary negative Brightness or Range through, leaving a light in a negative state.
- **Fix:** treat b < 0 and r < 0 like the bad values and set Brightness and Range to 0, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 15 only sent negative infinity to zero; an ordinary negative value was never checked.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `d88a2dce`.

## Round 8 - RusticFinish public passes guard a missing folder

- **Fault / gap:** domes(), sweep() and climb() are public and used folder without a guard, so a call before start() built parts with no parent.
- **Fix:** return early from each pass when folder is nil, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 4 guarded start() only; the three public passes had no folder check.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `b5ca8e18`.

## Round 9 - HudClient panel drops non-string line entries

- **Fault / gap:** panel() accepted a table of lines but table.concat errored when one entry was a boolean or table, so a bad line broke the whole panel.
- **Fix:** copy only string and number entries into safeLines before table.concat, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 20 guarded the lines table itself; individual entries were never filtered.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `bac83c7b`.

## Round 10 - TalkBox short and shortName clip by UTF-8 characters

- **Fault / gap:** short() and shortName() measured and cut with # and string.sub, so a line with multi-byte letters could split a glyph and exceed the letter limit.
- **Fix:** add tooLong and clipChars using utf8.len and utf8.offset with a byte fallback, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 12 round 11 from the NPC lane fixed viewport; no pass changed the short text limits for UTF-8.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `008a5412`.

## Round 11 - GearPanel.applyState removes stale girl tabs

- **Fault / gap:** applyState added tabs for new girls but never removed a tab whose girl left the state, so an old tab could select a missing girl.
- **Fix:** build a keep set, destroy stale tabs, clear their tab entries and reset activeGirl to the first girl when missing, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 13 only checked string girl ids; tab pruning and active girl repair were absent.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `b8a9db26`.

## Round 12 - BagClient requires SnipeHud to be a GuiObject

- **Fault / gap:** BagClient only checked that SnipeHud existed, then read AbsoluteSize and parented frames to it; a non-GUI named SnipeHud errored the bag setup.
- **Fix:** require snipe:IsA("GuiObject") before using it, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** no pass checked the SnipeHud type in BagClient; pass 10 round 8 only fixed CloseButton names.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `c55456a4`.

## Round 13 - AreaLight Light.start resets the light counter

- **Fault / gap:** Light.start reset hosts but never reset lights, so after a failed or repeated start the total lights printed was the running sum.
- **Fix:** set lights = 0 before hosts = {} at the top of Light.start, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 10 round 6 only changed the checked host list; the lights counter was never reset.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `5a14ec71`.

## Round 14 - SeamRush.openNow rejects unknown or non-string forced tiers

- **Fault / gap:** openNow trusted forcedTier, so an unknown string or a number built a vein with no known name and fell through lookup tables.
- **Fix:** clear tierId to nil unless it is a string listed in SeamRush.NAMES before picking a tier, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 10 round 12 made start idempotent and pass 11 round 8 guarded paid; openNow's forced tier was never validated.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `3125fd34`.

## Round 15 - TravelDoors sourceId checks type before tonumber

- **Fault / gap:** sourceId called tonumber directly while safeTonumber checked the type first, so a table or boolean teleport source value could error the arrival read.
- **Fix:** return 0 for any non-number, non-string value before tonumber, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 9 fixed portal loop dt and pass 10 round 13 start duplication; sourceId had no type guard.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `2be74ecb`.

## Round 16 - WorldPaint.start requires boolean true for HG_PaintOff

- **Fault / gap:** Paint.start skipped the whole paint pass on any truthy HG_PaintOff attribute, so a saved string or number left the world unpainted.
- **Fix:** require the attribute to be boolean true, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 19 made start idempotent; the paint-off attribute type was never checked.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `b1a7fe1a`.

## Round 17 - Claim.collect requires finite pending amount

- **Fault / gap:** collect() tested plot.pending < 0.5, so a NaN pending passed the test and errored math.floor, and an infinite pending paid an infinite amount.
- **Fix:** require plot.pending to be a finite number before the 0.5 test and math.floor, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 12 guarded saved owner and last types in restorePlots; collect pending was never checked.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `f6f863b1`.

## Round 18 - RusticLook.repaint resets skipped and pale counters

- **Fault / gap:** repaint() reset repainted and matched but not skipped or pale, so a second repaint carried the previous counts and printed a running total.
- **Fix:** reset repainted, matched, skipped and pale together at the top of repaint, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 11 only made Look.start idempotent; repaint counters were never reset.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `e7798021`.

## Round 19 - HoleGrid.insideMine includes the mine boundary edges

- **Fault / gap:** insideMine used strict > and <, so grid columns exactly on x 4300 or z 884 were not treated as mine and a slab could land on the boundary.
- **Fix:** use inclusive >= and <= bounds in both copies; the map copy keeps its HG_Beta_PlaceInfo skip branch.
- **Test:** `scripts/test/test_world_pass12_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 10 round 5 fixed the grid ray self-block and pass 11 round 6 fixed walkOnly; the mine bounds were never inclusive.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `17407c11`.

## Round 20 - Claim.simulateReturn rejects non-finite or negative hours

- **Fault / gap:** simulateReturn passed hours straight to math.min, so NaN flipped pending to NaN and infinite or negative hours broke the offline cap.
- **Fix:** return "bad hours" unless hours is a finite non-negative number before math.min, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass12_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-11:** pass 11 round 12 only guarded restorePlots; the simulateReturn test hook had no hour check.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit `a7a7dee6`.

