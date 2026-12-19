# Map audit pass 49 (TEST ONLY)

Pass 49 is a 20-round non-mine spawn and respawn audit on main `804eab7f7` (pass 48 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is every way a player starts or restarts on the map: fresh join and rejoin after leaving; death respawn; ServerGuard return to the village; FallSave return; spawn during an event or at a full town; and join in the middle of a save load. Work is in `ServerGuard.luau` and `FallSave.luau`, the two server guards for spawn and fall return. No prop joint or mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault and fix | Check |
| --- | --- | --- |
| 1 | `ServerGuard.luau` villageSpawn(): villageSpawn accepted any BasePart named HG_Spawn, including a stray under-map or far part, so a fresh join could drop into the void. | Accept only a SpawnLocation above the dead line and within 60 studs of the village spawn; the map own spawn also needs a live SpawnLocation above the dead line. | `test_map_pass49_round01` failed first then OK; `captures/map-audit-pass49/round-01/`. Studio Play owed. |
| 2 | `ServerGuard.luau` fixSpawns(): Levelling the spawn pad replaced its CFrame and dropped the authored yaw, so a fresh join could face a random way. | Keep the spawn pad rotation when levelling its top to the floor. | `test_map_pass49_round02` failed first then OK; `captures/map-audit-pass49/round-02/`. Studio Play owed. |
| 3 | `ServerGuard.luau` fixSpawns()/measureFloor(): The floor under the spawn was found with a ray, which misses CanQuery=false floors. | Measure the floor with a GetPartBoundsInBox overlap column and RespectCanCollide. | `test_map_pass49_round03` failed first then OK; `captures/map-audit-pass49/round-03/`. Studio Play owed. |
| 4 | `ServerGuard.luau` fixSpawns(): With no good village spawn the guard left no floor, so a join could land at 0,0,0. | Build a measured HG_SpawnFloor at VILLAGE_SPAWN when no village spawn exists. | `test_map_pass49_round04` failed first then OK; `captures/map-audit-pass49/round-04/`. Studio Play owed. |
| 5 | `ServerGuard.luau` fixSpawns()/placeSpawnFloor(): An existing HG_SpawnFloor kept its old size when the spawn pad changed size, so a leg could catch the rim. | Set the plate size to the spawn footprint on every fixSpawns call. | `test_map_pass49_round05` failed first then OK; `captures/map-audit-pass49/round-05/`. Studio Play owed. |
| 6 | `ServerGuard.luau` moveToVillage(): The no-floor fallback added 4 studs to VILLAGE_SPAWN, so the body started floating. | Use VILLAGE_SPAWN directly as the fallback root point. | `test_map_pass49_round06` failed first then OK; `captures/map-audit-pass49/round-06/`. Studio Play owed. |
| 7 | `ServerGuard.luau` moveToVillage(): A return to the village zeroed linear velocity but left angular velocity alive. | Zero AssemblyAngularVelocity on the village return. | `test_map_pass49_round07` failed first then OK; `captures/map-audit-pass49/round-07/`. Studio Play owed. |
| 8 | `ServerGuard.luau` moveToVillage(): The return used CFrame.new(target) and ignored the authored spawn facing. | Apply the spawn pad rotation through facingFor to the return CFrame. | `test_map_pass49_round08` failed first then OK; `captures/map-audit-pass49/round-08/`. Studio Play owed. |
| 9 | `ServerGuard.luau` onCharacter()/needsSpawnFix(): A character that appeared at 0,0,0 or floating never got fixed until it fell below the dead line. | Repair off-floor and origin spawns at once with needsSpawnFix. | `test_map_pass49_round09` failed first then OK; `captures/map-audit-pass49/round-09/`. Studio Play owed. |
| 10 | `ServerGuard.luau` needsSpawnFix(): A join in the middle of a save load could float while HG_SaveState was nil or loading. | Check HG_SaveState nil or loading and move a floating body to the measured floor. | `test_map_pass49_round10` failed first then OK; `captures/map-audit-pass49/round-10/`. Studio Play owed. |
| 11 | `ServerGuard.luau` clearSpawnSpot(): A spawn at a full town or an event NPC placed the player inside the NPC or a prop. | Scan nearby offsets and pick a clear column with clearSpawnSpot. | `test_map_pass49_round11` failed first then OK; `captures/map-audit-pass49/round-11/`. Studio Play owed. |
| 12 | `ServerGuard.luau` spotIsClear(): Spawn clearance checked only the floor, not head height or a roof over the pad. | Add spotIsClear with a body-width, head-height overlap box. | `test_map_pass49_round12` failed first then OK; `captures/map-audit-pass49/round-12/`. Studio Play owed. |
| 13 | `ServerGuard.luau` Guard.start(): Spawn parts built after PlayerAdded stayed at the old height for that join. | Run fixSpawns again one second after a player joins. | `test_map_pass49_round13` failed first then OK; `captures/map-audit-pass49/round-13/`. Studio Play owed. |
| 14 | `FallSave.luau` safeCfAt(): A named safe spot under a roof passed the floor check and trapped the player. | Require headroom above the floor in safeCfAt with hasHeadroom. | `test_map_pass49_round14` failed first then OK; `captures/map-audit-pass49/round-14/`. Studio Play owed. |
| 15 | `FallSave.luau` rescue(): When no named safe ground was found, rescue kept the bad ground and dropped the player again. | Fall back to the first named spot, the village spawn, before keeping old ground. | `test_map_pass49_round15` failed first then OK; `captures/map-audit-pass49/round-15/`. Studio Play owed. |
| 16 | `FallSave.luau` rescue(): The rescue zeroed linear velocity but left angular velocity running. | Zero AssemblyAngularVelocity before the rescue move. | `test_map_pass49_round16` failed first then OK; `captures/map-audit-pass49/round-16/`. Studio Play owed. |
| 17 | `FallSave.luau` fixStraySpawns()/spawnUsable(): Only spawns under y -60 were disabled; a floating or blocked spawn above that stayed on. | Disable every enabled spawn with no grounded, headroom-clear spot. | `test_map_pass49_round17` failed first then OK; `captures/map-audit-pass49/round-17/`. Studio Play owed. |
| 18 | `FallSave.luau` step()/inWorldBounds(): An off-map spot such as 0,0,0 during a save load was remembered as ground. | Remember only ground inside the map bounds with inWorldBounds. | `test_map_pass49_round18` failed first then OK; `captures/map-audit-pass49/round-18/`. Studio Play owed. |
| 19 | `FallSave.luau` watchPlayer(): A character that came in at 0,0,0 or floating during a save load was not repaired after the one second wait. | Place an off-floor join on the village spawn floor with its velocities cleared. | `test_map_pass49_round19` failed first then OK; `captures/map-audit-pass49/round-19/`. Studio Play owed. |
| 20 | `FallSave.luau` rescue()/spotUsable(): rescue checked only ground and could move a player into a spot whose headroom was blocked. | Revalidate the rescue spot with spotUsable, ground plus headroom. | `test_map_pass49_round20` failed first then OK; `captures/map-audit-pass49/round-20/`. Studio Play owed. |

## Checks

- Failing first: `Ran 20 tests in 0.006s FAILED (failures=20)` (`captures/map-audit-pass49/fail-first.log`).
- Focused pass 49: `Ran 20 tests in 0.003s OK` (`focused.log`); `ServerGuard.luau` and `FallSave.luau` BETA/map pairs byte-identical (`cmp` OK).
- Own-lane pins: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.026s OK` (`own-lane.log`).
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1721 tests in 1.011s FAILED (failures=66, errors=1, skipped=825)`; all failures and the error are pre-existing outside-lane pins and no pass 41-49 or edited-module test failed (`map-suite.log`).
- Fix/tests commit `ec55ee5bc`; proof `captures/map-audit-pass49/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 49` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **Fresh join and rejoin:** press Play in BETA and in both map places; confirm the character lands on the measured village or map-arrival floor, not inside a prop and not on a roof, and faces the authored spawn direction. Leave and rejoin; confirm the same.
2. **Death respawns:** die in town, plaza, Cutting House, terrace, tree decks, hollow, lookout and Wellmouth; confirm each respawn lands grounded and clear, with no body inside collision and no roof trap.
3. **ServerGuard and FallSave returns:** fall out of the world at several named spots and force a ServerGuard return; confirm each lands on the floor at a named safe spot with headroom above the head, no spin and no immediate second fall.
4. **Event or full town spawn:** fill the spawn area with NPCs or start an event; join and respawn; confirm the player is not placed inside an NPC or prop and shifts to a clear spot on the floor.
5. **Join during save load:** join on a slow or refused DataStore load; confirm the character never sits at 0,0,0 or floats, and waits on the village floor until the profile is ready. Check the map spawn (Wellmouth) and both map own spawns, and confirm the mine was untouched with zero red Output on a fresh Play boot.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `8a595f820` (NPC audit pass 49, pickaxe feel pass 85) was merged keeping both sides in `6d6532d75`; pass 49 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9309 in `README.md` and `projects/hidden-gems/progress.json`; after the merge focused pass 49 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.025s OK`, map suite `Ran 1721 tests in 0.901s FAILED (failures=66, errors=1, skipped=825)` all pre-existing outside-lane, proof ledger clean, `QUEUE OK`.

## Final origin merge 2

Origin/main `63e930868` (card audit pass 50) was merged keeping both sides in `ea8f01ba8`; pass 49 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9329; after merge focused pass 49 `Ran 20 tests in 0.003s OK`, own-lane pins `Ran 180 tests in 0.039s OK`, map suite `Ran 1721 tests in 0.994s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus 2 new ones from origin card pass 50 changing `GirlCompanions` against `test_map_pass19_round12` and `test_map_pass19_round13`; no pass 49 or edited-module failure. Proof ledger clean, `QUEUE OK`.
