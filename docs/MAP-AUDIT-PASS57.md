# Map audit pass 57 (TEST ONLY)

Pass 57 is a 20-round non-mine map sound audit started on main `d9f534ebd` after a fresh origin fetch (origin `d9f534ebd`, no merge needed before start). It was claimed with a Central-time `FROM: BUCK` heading before source edits. Fix/tests commit `78ae80b5c`. Final count mirror 10109 after origin/main `aec4891d8` was merged keeping both sides in `PASS57_MERGE2` (origin 10089 + 20 pass 57 tests); origin brought card audit pass 61, Pickaxe Feel pass 98, map audit pass 56 and NPC audit pass 56 landings.

Scope is non-mine map sound lanes: BETA/map `GaleWind.luau`, BETA/map `TravelDoors.luau`, map-only `projects/hidden-gems/src/client/ZoneSoundscape.luau` and BETA/map `DayCycle.luau`. Mine, mine mouth, seams, seam colours and payout were not touched. Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` and movement were not touched. All rounds are TEST ONLY with **0 Studio Play frames**; real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish.

## Targets

1. **GaleWind stray end:** `projects/hidden-gems-beta/src/client/GaleWind.luau:44` had `payload = if ... else {} end`; the if-expression has no `end`. Fix BETA, copy byte-identically to `projects/hidden-gems/Client/GaleWind.luau`, prove with tests and a headless Luau proof. This is map-lane client work.
2. **Travel door pass sound:** `TravelDoors.luau` now makes one reusable `PassSound` per rift, plays once on an accepted pass after guards and save succeed, picks the ride cue and pitch when `HG_Ride` is set on the player or character and the walk cue and pitch otherwise, rewinds one slot before one Play, and never plays from build/start or on a door that did not open.
3. **Weather or wind loop across a zone change:** `projects/hidden-gems/src/client/ZoneSoundscape.luau` now has cinder (`wind`, `drip`, `rumble`) and abyss (`ocean`, `sonar`) beds with one active zone. A zone change stops the old zone's beds synchronously, then starts each bed in the new zone once; repeated refreshes reuse the same Sound and never stack loops or go silent.
4. **Day cycle transition sound:** `DayCycle.luau` now has named phases (`dawn` 5-8, `day` 8-18, `dusk` 18-21, `night` otherwise), one reusable `DayPhaseSound`, one Play on a phase change, `HG_DayPhase` and `HG_DayPhasePlays` attributes. First apply at start or rejoin seeds the current phase silently; stop clears the phase seed for a silent next start, so a changed phase never replays on rejoin.

## Round table

| Round | Fault | Fix and check |
| --- | --- | --- |
| 1 | GaleWind.luau BETA stray end: BETA GaleWind line 44 had a stray `end` after the payload if-expression, so BETA failed to parse and differed from the map copy. | Remove the stray `end`; BETA and map GaleWind are byte-identical valid Luau; headless BETA proof `GALE BETA HEADLESS PROOF OK`. `test_map_pass57_round01` failed first then OK; `captures/map-audit-pass57/round-01/`. Studio Play owed. |
| 2 | GaleWind BETA/map parity: BETA GaleWind had the stray end while the map copy was valid, so the pair differed. | Sync BETA fix to map; both copies byte-identical with the valid payload expression. `test_map_pass57_round02` failed first then OK; `captures/map-audit-pass57/round-02/`. Studio Play owed. |
| 3 | GaleWind play guards kept: Fix must keep seconds, Health and BasePart root guards while removing the bad `end`. | Keep all guards; BETA headless proof accepts 6 s and refuses zero or infinite seconds. `test_map_pass57_round03` failed first then OK; `captures/map-audit-pass57/round-03/`. Studio Play owed. |
| 4 | TravelDoors pass sound config: TravelDoors had only the portal hum and no one-shot pass sound with separate ride and walk cues. | Add PASS_SOUND with walkId, rideId, walkSpeed, rideSpeed, volume and rollOff. `test_map_pass57_round04` failed first then OK; `captures/map-audit-pass57/round-04/`. Studio Play owed. |
| 5 | TravelDoors PassSound slot: No reusable PassSound slot existed on the door rift. | Create or adopt one PassSound Sound on the rift with Looped false, PlayOnRemove false, volume and rollOff; retire legacy slots. `test_map_pass57_round05` failed first then OK; `captures/map-audit-pass57/round-05/`. Studio Play owed. |
| 6 | TravelDoors ride vs walk cue: isRiding and playPassSound did not exist, so ride and walk passes had no cue selection. | isRiding reads HG_Ride on player or character; playPassSound picks rideId/rideSpeed for ride and walkId/walkSpeed for walk, stops and rewinds the one slot and plays once. `test_map_pass57_round06` failed first then OK; `captures/map-audit-pass57/round-06/`. Studio Play owed. |
| 7 | TravelDoors sound only on accepted pass: Travel needed to play the pass sound only after all guards and save succeed, not on blocked or refused passes. | Play playPassSound(door.rift, isRiding(player)) after the save failure return and before attempt; busy guard stays earlier. `test_map_pass57_round07` failed first then OK; `captures/map-audit-pass57/round-07/`. Studio Play owed. |
| 8 | TravelDoors no double sound: One pass must make one sound with no stacking. | One reusable slot, stop if playing, TimePosition 0 then one Play; busy guard blocks a second trigger before the sound. `test_map_pass57_round08` failed first then OK; `captures/map-audit-pass57/round-08/`. Studio Play owed. |
| 9 | TravelDoors no sound on unopened door: The sound must not fire from build/start or on a door with no enabled prompt or missing sound slot. | No playPassSound in buildDoor or Doors.start; playPassSound returns false for a bad rift or missing Sound; prompt.Enabled gates the door. `test_map_pass57_round09` failed first then OK; `captures/map-audit-pass57/round-09/`. Studio Play owed. |
| 10 | ZoneSoundscape zone beds and order: ZoneSoundscape had no zone bed table and no stop of the old zone before the new zone started. | Add ZONE_BEDS for cinder and abyss; refresh calls stop_zone(activeZone) before start_zone(zone) on a zone change. `test_map_pass57_round10` failed first then OK; `captures/map-audit-pass57/round-10/`. Studio Play owed. |
| 11 | ZoneSoundscape start new zone once: Starting a zone did not track one Play per bed. | start_zone plays a bed only when not already playing and increments plays[name] once; refresh calls start_zone once on the zone change. `test_map_pass57_round11` failed first then OK; `captures/map-audit-pass57/round-11/`. Studio Play owed. |
| 12 | ZoneSoundscape no loop stacking: Repeated refresh checks must reuse the existing bed Sound and not create or Play a second loop. | ensure_bed returns the existing Sound; start_zone checks not sound.IsPlaying before one Play. `test_map_pass57_round12` failed first then OK; `captures/map-audit-pass57/round-12/`. Studio Play owed. |
| 13 | ZoneSoundscape stop old zone loop: Old zone beds could keep playing and delayed stops could silence a newly started zone. | stop_sound sets Volume 0 and calls Stop synchronously; no delayed 0.65 s stop; stop() stops the active zone and clears activeZone. `test_map_pass57_round13` failed first then OK; `captures/map-audit-pass57/round-13/`. Studio Play owed. |
| 14 | ZoneSoundscape zone priority and cleanup: Zone choice and stop lifecycle needed explicit cinder/abyss/none handling and bed cleanup. | Zone is cinder, else abyss for Submerged, else nil; no zone returns after stopping; stop destroys beds, clears beds and resets started. `test_map_pass57_round14` failed first then OK; `captures/map-audit-pass57/round-14/`. Studio Play owed. |
| 15 | DayCycle named phases: DayCycle had hours only and no named phase or phase attribute. | Add DayCycle.PHASE_ATTRIBUTE HG_DayPhase and phaseFor with dawn 5-8, day 8-18, dusk 18-21 and night otherwise. `test_map_pass57_round15` failed first then OK; `captures/map-audit-pass57/round-15/`. Studio Play owed. |
| 16 | DayCycle one phase transition Sound: No reusable DayPhaseSound slot existed. | PHASE_SOUND config and ensurePhaseSound create or adopt one DayPhaseSound in pcall with Looped false, PlayOnRemove false, volume and rollOff. `test_map_pass57_round16` failed first then OK; `captures/map-audit-pass57/round-16/`. Studio Play owed. |
| 17 | DayCycle play once per phase change: Phase change sound did not exist. | playPhaseSound sets cue and speed, stops if playing, rewinds TimePosition 0, calls Play once, increments phasePlays and publishes HG_DayPhasePlays; apply calls announcePhase(p.hour, true). `test_map_pass57_round17` failed first then OK; `captures/map-audit-pass57/round-17/`. Studio Play owed. |
| 18 | DayCycle no replay on rejoin or start: A phase sound could replay on first apply, start or rejoin into an already changed phase. | announcePhase seeds lastPhase silently and sets HG_DayPhase on first apply, returns false for the same phase, and stop clears lastPhase for a silent next start. `test_map_pass57_round18` failed first then OK; `captures/map-audit-pass57/round-18/`. Studio Play owed. |
| 19 | DayCycle announcement order: The phase sound must follow the hour write and fire only after a real phase change. | announcePhase(p.hour, true) runs after HOUR_ATTRIBUTE write and before return true; announcePhase has one playPhaseSound call after the same-phase return. `test_map_pass57_round19` failed first then OK; `captures/map-audit-pass57/round-19/`. Studio Play owed. |
| 20 | DayCycle parity and guarded phase input: DayCycle phase input and phase Sound creation need finite guards and BETA/map parity. | phaseFor rejects non-number/string, NaN and infinite hours and wraps h % 24; ensurePhaseSound uses pcall; BETA and map DayCycle byte-identical. `test_map_pass57_round20` failed first then OK; `captures/map-audit-pass57/round-20/`. Studio Play owed. |

## Modules and checks

- **`GaleWind.luau`:** BETA stray `end` removed; BETA and map byte-identical. Headless proof `GALE BETA HEADLESS PROOF OK` runs with `.tools/luau` and calls `Gale.play` with valid, zero and infinite seconds.
- **`TravelDoors.luau`:** `PASS_SOUND` config; `isRiding(player)` reads `HG_Ride` on player or character; `playPassSound(rift, riding)` uses one `PassSound` slot, stop/rewind then one Play; call in `travel` after save success and before `attempt`.
- **`ZoneSoundscape.luau`:** map-only module (no BETA copy); `ZONE_BEDS`, `ensure_bed` reuse, `stop_sound`/`stop_zone`, `start_zone` one Play per bed, `activeZone` switch order, `stop()` cleanup and `plays()`/`zone()` read helpers.
- **`DayCycle.luau`:** `phaseFor`, `PHASE_SOUND`, `ensurePhaseSound`, `playPhaseSound`, `announcePhase`; apply announces after hour attribute, stop clears phase seed. BETA and map byte-identical.

## Checks

- Failing first: `captures/map-audit-pass57/fail-first.log` -> `Ran 20 tests in 0.005s FAILED (failures=14, errors=6)`; all 20 new tests failed before fixes.
- Focused pass 57: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real Luau proof: `GALE BETA HEADLESS PROOF OK` (`gale-headless-proof.log`).
- Refreshed pin: `scripts/test/test_movement_pass29_round18.py` tests only -> `Ran 2 tests in 0.120s OK` (`pins-refreshed.log`).
- Own-lane pins: `Ran 180 tests in 0.027s OK` (`own-lane.log`).
- Map suite: `Ran 1881 tests in 1.029s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors.
- Related files: `Ran 63 tests in 0.622s OK (skipped=14)` (`related.log`).
- Luau parse check on the four edited files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only).
- Existing outside-lane parse errors reported not edited: `projects/hidden-gems-beta/src/client/FootIK.luau:226`, `Locomotion.luau:50`, `PlayerMoves.luau:611` (`test_all_luau_parse`).
- Fix/tests commit `78ae80b5c`; captures `captures/map-audit-pass57/round-01..20/` with `report.md`, `evidence.json`, `checks.log`; 20 `map pass 57` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`.

## Remaining map-suite failures

None on this tree. The map suite is green at 1881 tests OK (skipped=825).

## Open items for Master in Studio Play

1. **GaleWind:** trigger Long Wind on the map and confirm the client prints the wind on and shows SprintWind emitters with no syntax error in Output.
2. **TravelDoors:** walk through a door and ride through a door; confirm one pass sound each, the ride cue is distinct, no double sound on a fast second press, and no sound when a door is disabled or a pass is refused.
3. **ZoneSoundscape:** cross Cinder, surface and submerged zones; confirm the old wind/ocean loop stops, the new loop starts once, no loop stacks and no zone is silent.
4. **DayCycle:** cross a phase boundary; confirm one transition sound per phase, and confirm a start or rejoin into a phase that already changed does not replay it.
5. **Mine untouched:** confirm the mine, mouth, seams, colours and payout were not changed, and no red Output in normal play.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Owed pass 45-56 Studio Play items also stay owed. No save, no publish. TEST ONLY.
