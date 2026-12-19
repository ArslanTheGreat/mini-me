# Map audit pass 58 (TEST ONLY)

Pass 58 is a 20-round non-mine map sound audit started on main `17fee2765` after a fresh origin fetch (origin `17fee2765`, no merge needed before start). It was claimed with a Central-time `FROM: BUCK` heading before source edits. Fix/tests commit `4ec71e699`. Final count mirror 10189 after origin/main `8dce1e2d6` was merged keeping both sides in `e6d4ce2b3` (origin 10169 + 20 pass 58 tests); the merge refreshed 25 stale Ride absence pins tests only after origin landed `projects/hidden-gems-beta/src/server/Ride.luau`.

Scope is non-mine map sound lanes: map-only `projects/hidden-gems/src/client/ZoneSoundscape.luau` and map-only `projects/hidden-gems/src/server/Wildlife.luau`. Neither has a BETA copy, so no BETA/map mine-block difference applies. Mine, mine mouth, seams, seam colours and payout were not touched. Movement stayed closed: `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not touched. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. All rounds are TEST ONLY with **0 Studio Play frames**; real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish.

## Targets

1. **Zone border single bed:** when `Zone == "cinder"` and `Submerged == true` conflict at a border, `border_zone(point)` picks Cinder only when the finite player root is within 220 studs of the Deepworks base, otherwise abyss; if the root is missing it falls back to the `AbyssZone` attribute. `refresh` stops the old zone with `stop_zone(activeZone)` before it starts the one resolved zone, so only one bed set can play.
2. **Cutting House indoor ambience:** surface adds `street` (`SkyWind`, 0.35) and `indoor` (`ForestBirds`, 0.9) beds. `INDOOR_VOLUME = 0.06` is strictly quieter than `STREET_VOLUME = 0.2`. `inside_bench(point)` checks the finite root within 12 studs of the built `HG_CuttingHouse` `Cutting bench`. Entering indoor skips the hard stop and calls `fade_street_out()` to tween street volume to 0, stopping only after the tween if the active zone is no longer street; the indoor bed plays once and tweens to 0.06.
3. **Unloaded-zone creature or bird sound:** `Wildlife.luau` reads each cue's `maxDistance` with `cue_range(species)` (fallback 80) and sets `inZone = distance <= state.range`. When no player is in range the creature does not Play and stops a playing cue; `cueAt` moves forward to `now + cueInterval` so an arrival never gets a queued burst. Startle and timed cues sit inside the in-zone branch, and the timed cue checks `not state.sound.IsPlaying`.
4. **Respawn inside a zone:** `ZoneSoundscape.start()` binds `CharacterRemoving` and `CharacterAdded` once. `CharacterRemoving` sets `respawnHold = true` so the bed keeps playing while dead. `CharacterAdded` clears the hold, resets the beat timer and calls `refresh`; the same zone skips stop/start, so no bed is duplicated, no new Sound is made, and there is no restart gap. `stop()` disconnects all character and heartbeat hooks.

## Round table

| Round | Fault | Fix and check |
| --- | --- | --- |
| 1 | ZoneSoundscape border conflict: Cinder and submerged attributes could both be true at a border and no position tie-break existed. | Add border_zone(point) and call it when cinder and submerged are both true; refresh reads root_position once and starts only that zone. `test_map_pass58_round01` failed first then OK; `captures/map-audit-pass58/round-01/`. Studio Play owed. |
| 2 | ZoneSoundscape border geometry: No finite Cinder base radius test existed to tell which zone the player actually stands in. | Add CINDER_RADIUS 220 and near_cinder(point) using Deepworks.base() and finite base coordinates. `test_map_pass58_round02` failed first then OK; `captures/map-audit-pass58/round-02/`. Studio Play owed. |
| 3 | ZoneSoundscape border single zone: Border resolution and surface beds were missing; only cinder and abyss beds existed. | ZONE_BEDS adds street and indoor; border_zone returns one of cinder or abyss, never both. `test_map_pass58_round03` failed first then OK; `captures/map-audit-pass58/round-03/`. Studio Play owed. |
| 4 | ZoneSoundscape one active bed set: Refresh needed a single resolved zone path with stop before start at a border. | Keep if zone ~= activeZone then stop_zone(activeZone) before one start_zone(zone); border conflict resolves to one zone set. `test_map_pass58_round04` failed first then OK; `captures/map-audit-pass58/round-04/`. Studio Play owed. |
| 5 | ZoneSoundscape border fallback: A missing or non-finite root position had no deterministic border fallback. | border_zone falls back to AbyssZone cinder check; finite_position rejects non-BasePart, non-Vector3, NaN and infinite positions. `test_map_pass58_round05` failed first then OK; `captures/map-audit-pass58/round-05/`. Studio Play owed. |
| 6 | ZoneSoundscape street and indoor cues: Street and indoor beds had no cues or playback speeds. | Add street = SkyWind at 0.35 and indoor = ForestBirds at 0.9 in layerIds and speeds; both cues are existing looped SoundAssets entries. `test_map_pass58_round06` failed first then OK; `captures/map-audit-pass58/round-06/`. Studio Play owed. |
| 7 | ZoneSoundscape indoor quieter than street: No street/indoor mix levels existed. | Add STREET_VOLUME 0.2 and INDOOR_VOLUME 0.06 and surface_volume(zone) so indoor is strictly quieter than street. `test_map_pass58_round07` failed first then OK; `captures/map-audit-pass58/round-07/`. Studio Play owed. |
| 8 | ZoneSoundscape Cutting House bench detection: No indoor area check used the built Cutting House bench. | Add INDOOR_RADIUS 12, bench_position() reading HG_CuttingHouse Cutting bench, and inside_bench(point) with finite distance check. `test_map_pass58_round08` failed first then OK; `captures/map-audit-pass58/round-08/`. Studio Play owed. |
| 9 | ZoneSoundscape bench picks indoor: Surface refresh did not choose indoor at the bench or street outside. | When neither cinder nor abyss applies, zone = indoor if inside_bench(point) else street. `test_map_pass58_round09` failed first then OK; `captures/map-audit-pass58/round-09/`. Studio Play owed. |
| 10 | ZoneSoundscape street fade out inside: Entering the Cutting House would hard-stop the street bed instead of fading it out. | Skip hard stop on street to indoor, call fade_street_out() with tween to 0 and stop on Completed only when activeZone is no longer street; no delayed task stop. `test_map_pass58_round10` failed first then OK; `captures/map-audit-pass58/round-10/`. Studio Play owed. |
| 11 | ZoneSoundscape indoor fade in once: Surface beds had no target volume fade and start tracking. | apply_surface_volume tweens the active surface bed to surface_volume(zone); start_zone plays only when not IsPlaying and increments plays once. `test_map_pass58_round11` failed first then OK; `captures/map-audit-pass58/round-11/`. Studio Play owed. |
| 12 | Wildlife cue range: Wildlife had no per-cue audible range and played timed cues without zone range. | Add State.range and cue_range(species) reading SoundAssets.cue maxDistance in pcall with finite positive fallback 80. `test_map_pass58_round12` failed first then OK; `captures/map-audit-pass58/round-12/`. Studio Play owed. |
| 13 | Wildlife silent outside zone: Wildlife could Play a timed cue or startle when no player was in its zone. | Compute inZone = distance <= state.range; when not inZone reset cueAt, Stop a playing cue, and never Play. `test_map_pass58_round13` failed first then OK; `captures/map-audit-pass58/round-13/`. Studio Play owed. |
| 14 | Wildlife no arrival burst: cueAt could stay overdue while empty and fire immediately when a player arrived. | With no player in zone cueAt moves to now + cueInterval; timed cue runs only inside the in-zone branch and resets cueAt after one Play. `test_map_pass58_round14` failed first then OK; `captures/map-audit-pass58/round-14/`. Studio Play owed. |
| 15 | Wildlife startle in zone only: Startle Play sat outside the zone guard. | Move startle reaction inside the in-zone else branch so it never plays into a zone with no player. `test_map_pass58_round15` failed first then OK; `captures/map-audit-pass58/round-15/`. Studio Play owed. |
| 16 | Wildlife one cue at a time: Timed cue could restart a playing cue and idle-zone sound was not stopped. | Check not state.sound.IsPlaying before timed Play; stop the sound and refresh cueAt whenever the player leaves range. `test_map_pass58_round16` failed first then OK; `captures/map-audit-pass58/round-16/`. Studio Play owed. |
| 17 | ZoneSoundscape character connections: ZoneSoundscape did not bind CharacterAdded or CharacterRemoving and kept no connection list. | Add connections and heartbeat locals; start() binds attribute, CharacterRemoving and CharacterAdded signals once under the started guard. `test_map_pass58_round17` failed first then OK; `captures/map-audit-pass58/round-17/`. Studio Play owed. |
| 18 | ZoneSoundscape respawn hold: Respawn could see a transient empty character and stop or restart the active bed. | CharacterRemoving sets respawnHold true and keeps the bed playing; CharacterAdded clears respawnHold, resets the beat timer and calls refresh; refresh returns while held. `test_map_pass58_round18` failed first then OK; `captures/map-audit-pass58/round-18/`. Studio Play owed. |
| 19 | ZoneSoundscape no duplicate bed on respawn: A respawn refresh could create a second bed or stop and restart the active one. | Same-zone refresh skips stop/start; refresh creates no Sound, destroys nothing and calls Play nowhere; start_zone reuses one Sound and checks IsPlaying; a 0.2 s Heartbeat refresh tracks position. `test_map_pass58_round19` failed first then OK; `captures/map-audit-pass58/round-19/`. Studio Play owed. |
| 20 | ZoneSoundscape stop cleanup and pass 57 compatibility: Stop must disconnect the new character and heartbeat hooks and clear respawnHold without breaking pass 57 zone lines. | Stop clears respawnHold, disconnects every connection and heartbeat, destroys beds and resets started; pass 57 ZONE_BEDS and zone lines stay present; 5 pass 57 ZoneSoundscape tests still pass. `test_map_pass58_round20` failed first then OK; `captures/map-audit-pass58/round-20/`. Studio Play owed. |

## Modules and checks

- **`ZoneSoundscape.luau`:** map-only module. Adds border conflict geometry, street and indoor beds, Cutting House bench fade, heartbeat position refresh, respawn hold and complete stop cleanup. Pass 57 swap order and bed reuse are preserved.
- **`Wildlife.luau`:** map-only module. Adds cue range, in-zone silence, cueAt reset, guarded startle and non-restarting timed cues.

## Checks

- Failing first: `captures/map-audit-pass58/fail-first.log` -> `Ran 20 tests in 0.006s FAILED (failures=17, errors=3)`; all 20 new tests failed before fixes.
- Focused pass 58: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real Luau proof: `PASS58 ZONE HEADLESS PROOF OK: border single bed, bench fade/mix, respawn continuity` (`zone-headless-proof.log`).
- Pass 57 ZoneSoundscape compatibility: `Ran 5 tests in 0.000s OK` (`pass57-zs.log`).
- Related checks: `Ran 6 tests in 0.001s OK` (`related.log`).
- Own-lane pins: `Ran 180 tests in 0.026s OK` (`own-lane.log`).
- Map suite: `Ran 1901 tests in 1.085s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors.
- Real Luau proof for Wildlife added in pass 59: `captures/map-audit-pass58/wildlife-headless-proof.log` -> `PASS59 WILDLIFE HEADLESS PROOF OK: in range plays, out of range never plays, no arrival burst, two players own zone`; loads the real Wildlife module with real Wildlife data and SoundAssets.
- Stale Ride absence pins refreshed tests only: pass 54 rounds 06-17 and pass 55 rounds 01-13 (25 files) now check map `Ride.luau` keeps its fixes after origin landed BETA `Ride.luau`; `stale-pins.log` -> `Ran 40 tests in 0.004s OK`.
- Luau parse check on the two edited files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only).
- Existing outside-lane parse errors reported not edited: `projects/hidden-gems-beta/src/client/FootIK.luau:226`, `Locomotion.luau:50`, `PlayerMoves.luau:611` (`test_all_luau_parse`).
- Fix/tests commit `4ec71e699`; captures `captures/map-audit-pass58/round-01..20/` with `report.md`, `evidence.json`, `checks.log`; 20 `map pass 58` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`.

## Remaining map-suite failures

None on this tree. The map suite is green at 1901 tests OK (skipped=825).

## Open items for Master in Studio Play

1. **Border:** stand on the Cinder and abyss border and confirm only one bed set plays for the zone under the player, with no fight or doubling.
2. **Cutting House:** walk from the street to the bench; confirm the street bed fades out, the indoor ambience is quieter, and the indoor bed plays once with no duplicate on moving around the bench.
3. **Unloaded creature or bird sound:** stay away from a biome, then enter; confirm no creature cue plays into another zone and no queued cue bursts on arrival.
4. **Respawn:** respawn inside an active zone; confirm no duplicated bed and the bed keeps playing without a restart gap.
5. **Mine and movement untouched:** confirm no mine, mouth, seam, colour or payout change, no movement change, and no red Output in normal play.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. A real Wildlife headless Luau proof was added in pass 59 at `captures/map-audit-pass58/wildlife-headless-proof.log` (in-range play, out-of-range silence, no arrival burst, two players own zone); the pass 58 ZoneSoundscape proof covers the border, bench fade/mix and respawn cases. Owed pass 45-57 Studio Play items also stay owed. No save, no publish. TEST ONLY.
