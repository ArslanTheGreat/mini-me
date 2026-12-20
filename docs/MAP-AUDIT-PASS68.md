# Map Audit Pass 68 - Lane Close-out (TEST ONLY)

Date: 2026-12-20 (Central). Branch: `freebuff/5a745508130e183a293dc2fd`. Base origin at start: `72c25dbbf` (Pass 67). Fresh origin before push: `9632a7172` merged keeping both sides; final count mirror 11078 (origin 11058 + 20); merged map suite 2101 tests OK (skipped=825). Pass 68 is prove-only: no behavior edits, no new features, no Studio Play frames, no Studio writes/save/publish.

Rules held: TEST ONLY, 0 Studio Play frames, mine and mine mouth out of scope, movement closed (FootIK, Locomotion, PlayerMoves reported only), Boofy's 13 read-only HUD files and `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` untouched. All work is in `captures/map-audit-pass68` and the 20 pass68 test rounds.

## Target 1 - One scripted end-to-end run, in order

Already correct: the real `TravelDoors.luau` (loaded twice for the Wellmouth then Hollow Lanterns place switch) and real `ZoneSoundscape.luau` needed no source change; one scripted run `captures/map-audit-pass68/pass68_end_to_end.luau` passed with `PASS68 END TO END PROOF OK` (`captures/map-audit-pass68/end-to-end-proof.log`).

One run, each step asserted before the next:

1. Spawn in Wellmouth at the street spawn, one clean street bed (`STEP_SPAWN=1`).
2. Walk to the Wellmouth door for Hollow Lanterns, prompt enabled (`STEP_WALK_TO_DOOR=1`).
3. Travel accepted to Hollow Lanterns, one pass travel cue only, travel state asked (`STEP_TRAVEL_ACCEPTED=1`, `STEP_TRAVEL_CUE_ONCE=1`).
4. Arrive in Hollow Lanterns, one arrival cue only (`STEP_ARRIVE_FIRST=1`, `STEP_ARRIVAL_CUE_ONCE=1`).
5. Come back to Wellmouth, one return travel cue only (`STEP_COME_BACK=1`, `STEP_RETURN_CUE_ONCE=1`).
6. Stand at the Cutting House bench, indoor bed at 0.06, street bed off (`STEP_BENCH_INDOOR=1`, `STEP_BENCH_INDOOR_BED=1`, `STEP_BENCH_STREET_OFF=1`).
7. Stand exactly on the cinder and submerged border (Deepworks base plus CINDER_RADIUS 220), cinder bed set, ocean/sonar/indoor off (`STEP_BORDER_ONE_BED_SET=1`, `STEP_BORDER_CINDER_ONLY=1`, `STEP_BORDER_ABYSS_OFF=1`).
8. Die at the border and respawn at spawn, one clean street bed at 0.2, one street bed only, no old bed playing (`STEP_DEATH_RESPAWN_CLEAN=1`, `STEP_RESPAWN_ONE_BED=1`, `STEP_RESPAWN_NO_DUPLICATE=1`).

Markers also logged: `END_TO_END_ONE_RUN=1`, `NO_NEW_HUD_FILE=1`, `PROTECTED_UNTOUCHED=1`, `TEST_ONLY=1`, `PASS68 END TO END PROOF OK`.

## Target 2 - Map suite twice in a row

Already correct: no flaky test found and no source change needed. Two back-to-back runs of the map suite both reported `Ran 2101 tests` and `OK (skipped=825)`; only timing differed. Comparison log `captures/map-audit-pass68/suite-twice-compare.log`: `RUN1_RAN=2101`, `RUN2_RAN=2101`, `RUN1_SKIPPED=825`, `RUN2_SKIPPED=825`, `SUITE_TWICE_SAME=1`, `FLAKY_TEST=none`, `PASS68 SUITE TWICE OK`. Raw logs: `map-suite-run1.log`, `map-suite-run2.log`.

## Target 3 - Lane copy pairs (BETA and map)

Already correct: all 14 shared pair copies are byte-identical or differ only by the origin BETA-only mine block; 3 lane modules are map-only with no BETA copy, so no BETA/map edit was needed. Check log `captures/map-audit-pass68/copy-pairs.log`: `PASS68 COPY PAIRS OK`.

| Pair | Result | Check |
| --- | --- | --- |
| TravelDoors (server) | SAME, byte-identical | bytes equal |
| TravelDoorsClient | SAME, byte-identical | bytes equal |
| CreatureLife | SAME, byte-identical | bytes equal |
| AreaLight | BETA-only mine block | bytes differ only by origin mine guard/removal |
| DayCycle (server) | SAME, byte-identical | bytes equal |
| ZoneLight (server) | SAME, byte-identical | bytes equal |
| RusticLook | BETA-only mine block | bytes differ only by origin mine light removal |
| DeepWell | SAME, byte-identical | bytes equal |
| GreatTreeRoute | SAME, byte-identical | bytes equal |
| Hoverboard | SAME, byte-identical | bytes equal |
| Clutter | BETA-only mine block | bytes differ only by origin mine clutter removal |
| ToolOwn | SAME, byte-identical | bytes equal |
| GaleWind | SAME, byte-identical | bytes equal |
| PickaxeCarry | SAME, byte-identical | bytes equal |
| ZoneSoundscape | MAP_ONLY | map only, no BETA copy |
| Wildlife | MAP_ONLY | map only, no BETA copy |
| RideClient | MAP_ONLY | map only, no BETA copy |

## Target 4 - Lane summary for Arslan

### For Arslan

The summary covers passes 43 to 67 and what a player feels in the world and hears in sound. In the world, walking is steady on flat ground and stairs, houses do not trap you, doors take you between places, signs guide you, and you come back safely after a fall or death. Rides now work on the hoverboard, skates and bike, with a steadier handover when you get on and off. In sound, ambient sound follows where you stand: street, indoor room, and each cave zone bed, with one bed only at the cinder and submerged border. Each door has its pass cue, travel cue and arrival sound once, door cue only on the door, and a failed or cooling-down door waits or refuses cleanly. Death and respawn come back to one clean bed.

Studio checks still owed on TahaLaptop, with 0 Studio Play frames in this lane: real Studio Play checks for walking and stairs, houses and doors, travel and return cues, rides, ambient zone beds, the cinder and submerged border, and death and respawn, plus the owed checks from passes 45 to 67.

## Test rounds and proof evidence

- 20 fail-first TEST ONLY rounds: `scripts/test/test_map_pass68_round01..20.py`; baseline `captures/map-audit-pass68/fail-first.log` shows `Ran 20 tests` then `FAILED (failures=20)`.
- One real proof: `captures/map-audit-pass68/pass68_end_to_end.luau` -> `end-to-end-proof.log` (`PASS68 END TO END PROOF OK`).
- Suite twice: `suite-twice-compare.log` (`PASS68 SUITE TWICE OK`).
- Copy pairs: `copy-pairs.log` (`PASS68 COPY PAIRS OK`).
- Capture index: `captures/map-audit-pass68/README.md`.
- Close-out: 20 TEST ONLY rows in `docs/PROOF-LEDGER.md`, `plans/QUEUE-REPO.md`, `progress.json`, README count mirror, `proof_ledger --check`, `queue_check`, Central-time `FROM: BUCK` close heading, fresh origin merge, push `HEAD:main`.
- Studio: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Protected files untouched; mine and mine mouth out of scope; movement closed.
