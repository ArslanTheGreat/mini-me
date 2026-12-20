# Map audit pass 62 proofs (TEST ONLY)

Pass 62 is 20 fresh TEST ONLY rounds for the map lanes on main `8fec5f88b`, claimed with a Central-time `FROM: BUCK` heading before edits. Fix/tests commit `1c3100dc6`. Targets: (1) death in the middle of a travel leaves no pending pass, no stuck cooldown and the door works first try after respawn; (2) a refused pass and an immediate real retry does not lock the player out longer than the 8 second cooldown and the accepted retry plays its cue once; (3) travelling while the zone bed is loud stops the old zone bed before the travel and the new place starts its own bed once; (4) five return trips between two places leave no leaked sounds, no extra folders and one clean bed in the standing place. Scope: map lanes only. Mine, mine mouth, seams, colours and payout were not touched. Movement stayed closed; `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` parse errors are reported only and were not edited. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

Pairs: `projects/hidden-gems/Server/TravelDoors.luau` and `projects/hidden-gems-beta/src/server/TravelDoors.luau` are byte-identical after the same pass 62 death reset and Flooded wait cap in both copies; there is no origin BETA-only mine block in this file, so no BETA/map difference applies. `ZoneSoundscape.luau` is map-only with no BETA copy. `PickaxeCarry.luau` and `ToolOwn.luau` were not edited.

Checks:
- Failing first: `fail-first.log` -> `Ran 20 tests in 0.007s FAILED (errors=20)`; all 20 new tests failed before the proof logs.
- Focused pass 62: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Real TravelDoors death proof: `traveldoors-death-proof.log` -> `PASS62 TRAVELDOORS DEATH PROOF OK`; first pass refused, delayed retry and pending cue waiting, death CharacterRemoving and respawn CharacterAdded clear state, first press at once works (`travelsAfterRespawn=1`, `respawnSoundPlays=1`), old delayed retry later does not travel or play (`staleRetryTravels=0`, `staleRetrySounds=0`).
- Real TravelDoors refusal proof: `traveldoors-refusal-proof.log` -> `PASS62 TRAVELDOORS REFUSAL PROOF OK`; first pass refused with no sound (`refusedSoundPlays=0`), 1 s retry accepted and plays cue once (`retrySoundPlays=1`), Flooded refusal schedules wait 8 with cooldown 8 (`floodWait=8`, `maxLock=8`), retry accepted and cue once (`floodRetrySoundPlays=1`).
- Real ZoneSoundscape travel proof: `zone-bed-travel-proof.log` -> `PASS62 ZONE BED TRAVEL PROOF OK`; cinder bed loud (3 beds), travel state trying stops all 3 before travel (`activeBedsAtTravel=0`, `oldBedStops=3`), refused restores cinder beds once (`refusedRestorePlays=1`, `refusedRestoreActiveBeds=3`), accepted trip leaves old sounds destroyed and new street place plays one bed once (`newBedPlays=1`, `folders=1`).
- Real ZoneSoundscape five-trips proof: `zone-five-trips-proof.log` -> `PASS62 FIVE RETURN TRIPS PROOF OK`; five return trips (10 legs) between street place A and cinder place B; every leg stops old bed before teleport (`TRIPS_OLD_STOPPED=5`, `TRIPS_OLD_STOPPED_BEFORE_TELEPORT=5`), new place bed plays once (`TRIPS_NEW_ONCE=5`), ends standing in place A with `LEAKED SOUNDS: 0`, `EXTRA FOLDERS: 0`, `activeBedsAtEnd=1`, `folders=1`, `bedsInFolder=1`, `leakedSounds=0`, `extraFolders=0`.
- Combined proof log: `real-proof.log` holds all four real headless runs. Proof scripts are the `*.luau` files in this folder.
- Pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `map-suite.log` -> `Ran 1981 tests in 0.946s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited TravelDoors and ZoneSoundscape files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported only.
- Count mirror: 10575 (origin 10555 + 20) after origin `0596b8e77` merged keeping both sides in `4b3d27e10` before any late origin merge.
- Proof rounds `round-01` to `round-20` each hold `report.md`, `evidence.json` and `checks.log`; 20 `map pass 62` TEST ONLY ledger rows; doc `docs/MAP-AUDIT-PASS62.md`.
- Real Studio Play proof on TahaLaptop is owed: 0 Studio Play frames in this cloud chat.


## Merged checks after fresh origin `0596b8e77`

- Fresh origin `main` advanced to `0596b8e77` (pickaxe feel pass 104, NPC audit pass 59 and their merges) before push; merged keeping both sides in `4b3d27e10`.
- `merged-focused.log`: `Ran 20 tests in 0.002s OK`.
- `merged-map-suite.log`: `Ran 1981 tests in 0.879s OK (skipped=825)`.
- `merged-pickaxe104-focused.log`, `merged-npc59-focused.log`: each `Ran 20 tests ... OK`.
- Final count mirror 10575 (origin 10555 + 20); README has one clean count line 10555; TravelDoors map/BETA byte-identical; ZoneSoundscape map-only; PickaxeCarry and ToolOwn unchanged from origin.


## Second merge after fresh origin `d6f338283` (card audit pass 70)

- Merged origin `d6f338283` keeping both sides in `670a30b71`; merged pass 62 focused and map suite stayed green; card 70 focused 20 OK.
- `merged2-focused.log`: `Ran 20 tests in 0.002s OK`; `merged2-map-suite.log`: `Ran 1981 tests in 0.857s OK (skipped=825)`; `merged-card70-focused.log`: `Ran 20 tests in 0.003s OK`.
- Final count mirror 10575 (origin 10555 + 20); README single count line 10575.
