# Map audit pass 59 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `e81b33ed3` after a fresh origin fetch (origin unchanged at `e81b33ed3`).
- **Fix/tests commit:** `6b6ad54f2`.
- **Status:** repo side closed; fresh origin/main `12aa81c6b` (card audit pass 65, Pickaxe Feel pass 101, NPC pass 57) merged keeping both sides in `d39671d8f`; final count mirror 10294 (origin 10274 + 20); push pending final fresh origin fetch.
- **Scope:** map sound lanes only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Wildlife headless proof (pass 58 gap):** added `captures/map-audit-pass58/wildlife-headless-proof.log` and a pass 59 copy. `.tools/luau` loads the real `Wildlife.luau` with real Wildlife data and `SoundAssets`; checks in-range plays 1, out-of-range never plays 0, no arrival burst 1, arrival clean set 1.
2. **Two players in different zones:** map-only `projects/hidden-gems/src/server/Wildlife.luau` now uses `make_listener_router` and one `HiddenGemsWildlifeAudio` folder per listener's `PlayerGui`. `router:Play()` loops players, computes each listener's own distance and plays only inside `self.range`; the outside branch never plays and stops a stale cue; `Sync` stops a listener that leaves the zone. Proof: player C near Sky Ray hears only `WildlifeCue_sky_ray`; player D near Pine Stag hears only `WildlifeCue_pine_stag`; outside count 0.
3. **Travel door at the edge of hearing range:** already correct; no source edit. `TravelDoors.luau` keeps one world-positioned `PassSound` on the rift, `PASS_SOUND.rollOff = 48`, `RollOffMinDistance = 12`, `RollOffMaxDistance = 48`, no player or PlayerGui parent. Check log `captures/map-audit-pass59/travel-hearing.log`: near gain 1.000 at 0, edge 0.000 at 48, far silent 0.000 at 60; related pass 57 checks 6 OK.
4. **Respawn at the spawn point:** map-only `projects/hidden-gems/src/client/ZoneSoundscape.luau` `ensure_bed` now cleans duplicate `CinderBed_<name>` children to one keep before returning; `PartyTrail` teardown and `CharacterIK` clear already run before rebuild on `CharacterAdded`, and pass 58 respawn hold/hooks stay. Real headless proof `captures/map-audit-pass59/respawn-proof.log`: `duplicateBeds=0`, `streetPlaying=1`, `ONE CLEAN SET: 1`, `PASS59 RESPAWN PROOF OK: spawn one clean bed, no duplicate effects or beds`.

## Checks

- Failing first: `captures/map-audit-pass59/fail-first.log` -> `Ran 20 tests in 0.004s FAILED (failures=8, errors=12)`; all 20 tests failed on the base tree before source edits and proof logs.
- Focused pass 59: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real Wildlife headless proof: `PASS59 WILDLIFE HEADLESS PROOF OK: in range plays, out of range never plays, no arrival burst, two players own zone` (`wildlife-headless-proof.log`; saved also under pass 58 captures).
- Real respawn headless proof: `PASS59 RESPAWN PROOF OK: spawn one clean bed, no duplicate effects or beds` (`respawn-proof.log`).
- Travel door per-listener check: `PASS59 TRAVEL PER-LISTENER OK` (`travel-hearing.log`).
- Pass 57 ZoneSoundscape: `Ran 5 tests in 0.000s OK` (`pass57-zs.log`).
- Related checks: `Ran 6 tests in 0.001s OK` (`related.log`).
- Map suite: `Ran 1921 tests in 0.844s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors.
- Luau parse check on edited files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10209 (origin 10189 + 20 pass 59 tests) before any late origin merge.
- 20 `map pass 59` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Remaining map-suite failures

None on this tree. Map suite is green at 1921 tests OK (skipped=825).

## Open items for owner in Studio Play

1. **Wildlife proof and two-player zones:** check the real headless proof log, then in Studio Play stand in one biome with a second player in another biome and confirm each hears only their own creature cue.
2. **Travel door edge:** walk through a travel door far from another player and confirm the pass sound plays at the door for the walker only and not near the far player.
3. **Spawn respawn:** die in Cinder and respawn at the spawn point; confirm one clean street bed set, no duplicate beds or character effects, and no restart gap.
4. **Owed:** pass 58 and earlier Studio Play checklists plus one real TahaLaptop Studio Play proof.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. TravelDoors target 3 was already correct; it was checked by source assertions and distance-gain log, not by a separate full TravelDoors headless run. No save, no publish. TEST ONLY.
