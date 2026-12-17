# WORLD-AUDIT-PASS6 - world / walk-around lane, Pass 6

Pass 6 of the world / walk-around lane, starting from current main (`7128eefd`, after pass 5 close-out `493cc016`). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794 (`99b0e966`), R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.

## Round 1 - VillageReveal copy realign

- **Fault / gap:** BETA VillageReveal used an anonymous show assignment and the map copy lacked the card-open pending guard and show form; old copy tests failed.
- **Fix:** Changed BETA show to local function show keeping the type guard and card-open pending logic, then synced the map copy.
- **Test:** `scripts/test/test_world_pass6_round1.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - VaultFix copy realigned

- **Fault / gap:** VaultFix map copy lacked the BETA round 15 vault pocket plug and failed its copy match test.
- **Fix:** Synced the map VaultFix copy from BETA, bringing the invisible non-query pocket plug at the east pack stones.
- **Test:** `scripts/test/test_world_pass6_round2.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - RusticLook copy realigned

- **Fault / gap:** RusticLook map copy used the brighter air palette instead of BETA dim haze and failed copy match tests.
- **Fix:** Synced the map RusticLook copy from BETA with dim warm air colour 150,142,130 density 0.26 haze 2.6.
- **Test:** `scripts/test/test_world_pass6_round3.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - DayCycle copy realigned

- **Fault / gap:** DayCycle map copy used brighter noon rows and did not match BETA daylight tables.
- **Fix:** Synced the map DayCycle copy from BETA with dimmer noon row b 1.12 exposure 0.00.
- **Test:** `scripts/test/test_world_pass6_round4.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - Landing rules missing in BETA VillageCavern

- **Fault / gap:** BETA VillageCavern starts Landing for current and joining players like the map
- **Fix:** BETA VillageCavern now matches the map: BETA VillageCavern starts Landing for current and joining players like the map.
- **Test:** `scripts/test/test_world_pass6_round5.py` failed first (Local missing landingHooked/Landing.start block), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - BETA VillageCavern strict spawn and cut-piece types

- **Fault / gap:** BETA VillageCavern used untyped cut pieces and uncast spawn part fields while the map had strict annotations.
- **Fix:** Sync the map strict pieces table type and BasePart spawnX/sy/sz casts into BETA. The map-only MoodLight require is not added because v794 baseline has no MoodLight module.
- **Test:** `scripts/test/test_world_pass6_round6.py` failed first on missing strict types, then passed.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - BETA seam Cut faces stay bright instead of matte Slate

- **Fault / gap:** Keep seam Cut faces matte Slate with FaceTint like the map
- **Fix:** BETA VillageCavern now matches the map: Keep seam Cut faces matte Slate with FaceTint like the map.
- **Test:** `scripts/test/test_world_pass6_round7.py` failed first (Focused test failed on missing matte loop), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - BETA quest post placed at mine sx instead of spawnX

- **Fault / gap:** Use spawnX for the quest post like the map
- **Fix:** BETA VillageCavern now matches the map: Use spawnX for the quest post like the map.
- **Test:** `scripts/test/test_world_pass6_round8.py` failed first (Focused test failed on quest post sx), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - Guidance pick step omits price

- **Fault / gap:** BETA Guidance pick step line lacked the 250 Shards + 20 Glimmer price shown by the map.
- **Fix:** Use the map price wording on the pick step line.
- **Test:** `scripts/test/test_world_pass6_round9.py` failed first (Focused test failed on missing price), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - BETA Guidance prompts match map distance 9

- **Fault / gap:** BETA Guidance quest prompts used MaxActivationDistance 20 while the map uses 9, so prompts reached too far. The close-out also synced the map ServerGuard deep-cave dead line (-320 on Hollow Rings, HG_DeepCaverns and HG_LostMeridian).
- **Fix:** Set both BETA Guidance prompt distances to 9; sync the finite deep-cave limit into BETA ServerGuard. Current main NPC and door tests pin the round 10 and round 20 fixes.
- **Test:** `scripts/test/test_world_pass6_round10.py` covers both prompt distance and deep-cave limit and passes.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Guidance board pad and partial givers

- **Fault / gap:** BETA Guidance boardPad created a pad without a board and built givers partially; map requires a BasePart board, all three villagers, one board host and allHere gating.
- **Fix:** Sync boardPad nil guard/unconditional pad position and buildGivers allHere/boardHost gating from the map.
- **Test:** `scripts/test/test_world_pass6_round11.py` failed first (Focused test failed on board guard/givers), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Guidance seam/creature daily state not stashed

- **Fault / gap:** BETA Guidance seamBroke and creatureDown changed daily state without stash; map tracks changed and stashes.
- **Fix:** Sync seamBroke and creatureDown changed/stash blocks from the map.
- **Test:** `scripts/test/test_world_pass6_round12.py` failed first (Focused test failed on missing changed/stash), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Guidance.start not idempotent

- **Fault / gap:** BETA Guidance.start could connect duplicate loops and prompts on a second call; map uses a started guard.
- **Fix:** Add the map started guard to Guidance.start in BETA.
- **Test:** `scripts/test/test_world_pass6_round13.py` failed first (Focused test failed on missing start guard), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - FallSave pulls deep gate travelers back

- **Fault / gap:** BETA FallSave only forgot ground on a jump or large move, not a recent HG_DeepGateAt deep gate teleport; map checks finite recent gate time and logs deep gate.
- **Fix:** Sync the map deep gate guard into BETA FallSave.
- **Test:** `scripts/test/test_world_pass6_round14.py` failed first (Focused test failed on missing gate guard), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - FallSave stuck rescue uses unchecked nearest spot

- **Fault / gap:** BETA FallSave stuck rescue picked the nearest SPOTS entry without checking ground and cleared st.n only when a spot existed; map uses checked nearestSafeGround and always clears st.n.
- **Fix:** Sync the map stuck rescue checked safe ground and unconditional st.n clear into BETA FallSave.
- **Test:** `scripts/test/test_world_pass6_round15.py` failed first (Focused test failed on old stuck rescue), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - ServerGuard far spawn measured from fixed village point

- **Fault / gap:** BETA ServerGuard measured far SpawnLocations from VILLAGE_SPAWN instead of the actual good spawn used on map places.
- **Fix:** Use good.Position with VILLAGE_SPAWN fallback for farAway like the map.
- **Test:** `scripts/test/test_world_pass6_round16.py` failed first (Focused test failed on fixed VILLAGE_SPAWN distance), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Guidance canAccept creates state for missing player

- **Fault / gap:** BETA Guidance.canAccept called record(player), creating state during prompt checks; map reads state[player] and returns false when missing.
- **Fix:** Use the map nil-safe state lookup in Guidance.canAccept.
- **Test:** `scripts/test/test_world_pass6_round17.py` failed first (Focused test failed on record(player)), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - VillageCavern second seam cut casts transparent shadows

- **Fault / gap:** BETA VillageCavern second seam cut copied CastShadow directly from transparent source parts; map disables shadows when transparency exceeds 0.05.
- **Fix:** Apply the map transparency CastShadow rule to the second seam cut.
- **Test:** `scripts/test/test_world_pass6_round18.py` failed first (Focused test failed on plain CastShadow), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - VillageCavern never binds Save shutdown

- **Fault / gap:** BETA VillageCavern did not bind Save.bindShutdown during start; map binds it before Landing so refused saves retry before close.
- **Fix:** Add the map Save.bindShutdown pcall to BETA VillageCavern start.
- **Test:** `scripts/test/test_world_pass6_round19.py` failed first (Focused test failed on missing Save.bindShutdown), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Travel door prompts stay enabled without a valid other-place destination

- **Fault / gap:** Shared TravelDoors and map Top doors set TravelPrompt Enabled true even when Places has no destination or points at the current place.
- **Fix:** Enable the prompt only when Places[door.key] exists and differs from game.PlaceId, matching warp pad guards.
- **Test:** `scripts/test/test_world_pass6_round20.py` failed first (Focused test failed on prompt.Enabled = true), then passed (Focused test passed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 6 rounds fixed

- **Status:** 20 of 20 rounds done, each with a focused test, a fix and a `world pass 6` ledger row. All TEST ONLY, 0 Studio Play frames, no save or publish.
- **Close-out repairs:** R6 now matches the v794 baseline: the invalid BETA MoodLight require is removed because v794 has no MoodLight module, and BETA covers the map strict cut-piece table type and BasePart spawn casts. R10 keeps BETA Guidance prompt distance 9 per current main NPC pin and also syncs the ServerGuard deep-cave -320 dead line. R20 keeps the direct travel prompt destination guard expression pinned by current main TravelDoors test. The map Guidance copy also got BETA's guarded prompt inserts and reverse prompt-prune loop required by current main NPC pins. `test_map_pass3_round15`, `test_npc_pass4_round19`, `test_project_tree`, `test_map_pass17_round2` and all focused pass 6 rounds pass.
- **Final full suite:** merged current main gate: **4547 tests in 65.526s, failures=0, skipped 1871** (`maintain.py --check` passes with progress feed, docs and links consistent). Focused pass 6 rounds R1-R20 all pass; map Guidance prompt guards/prune pass current main NPC pins.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Walk the village and mine: seam Cut faces stay matte, no white glare, no transparent cut shadows.
  - [ ] Talk to quest givers and walk the quest board: giver prompts trigger at distance 9, board pad appears only with a board, all givers gate on allHere.
  - [ ] Read Guidance pick step: price shows 250 Shards + 20 Glimmer; accept a starter quest to see the already-active toast.
  - [ ] Walk VillageCavern: Landing fall rules, quest post at spawn, seam matte faces, Save shutdown bound.
  - [ ] Fall and teleport in the deep gate: FallSave does not pull the teleporter back; stuck rescue uses checked safe ground and clears its counter; ServerGuard uses the real spawn and deep-cave limit.
  - [ ] Stand at a travel door: prompt appears only for a real other-place destination; refused attempt shows the line.
  - [ ] Re-check all items in Studio Play on TahaLaptop; 0 Play frames recorded here.

