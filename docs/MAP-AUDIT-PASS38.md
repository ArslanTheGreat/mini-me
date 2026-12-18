# Map audit pass 38 (TEST ONLY)

Pass 38 is a 20-round map-side audit on current main after pass 37 closed. Pass 38 was free on newest main `f81482546` (no map pass 38 doc, test or board claim) and was claimed with a Central-time `FROM: BUCK` heading before source edits. World, NPC, card, pickaxe and other active lanes were not started or changed. Scope is map-side modules only: `GirlGear`, `Chibi`, `Save`, `TravelDoors`, `GemkinPools`, `MoodLight`, `BibleSweep`, `DayCycle`, `AreaLight` and `VaultDress`. Each round adds a test that fails first, then a small input guard in BETA source and the matching byte-identical map copy.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light, HUD, lighting and other lanes' active files were not touched. The count mirror was left to the board lane.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | GirlGear.health: bad player or non-string girl id reaches outfitOf and player.Name | Return base health for bad player or girl id before outfit lookup. | `test_map_pass38_round1` failed first then OK; `captures/map-audit-pass38/round-01/`. Studio Play owed. |
| 2 | GirlGear.charge: bad player or non-string girl id reaches outfitOf and player.Name | Return base charge for bad player or girl id before outfit lookup. | `test_map_pass38_round2` failed first then OK; `captures/map-audit-pass38/round-02/`. Studio Play owed. |
| 3 | GirlGear.dustOnHit: non-Player player reaches outfitOf and table key write | Return 0 for bad player before outfit lookup. | `test_map_pass38_round3` failed first then OK; `captures/map-audit-pass38/round-03/`. Studio Play owed. |
| 4 | GirlGear.state: non-Player player reaches outfitOf and bagOf | Return an empty girls list for bad player before outfit lookup. | `test_map_pass38_round4` failed first then OK; `captures/map-audit-pass38/round-04/`. Studio Play owed. |
| 5 | Chibi.checkAll: non-table roster reaches roster.all and girl.id | Return 0 and an empty list for bad roster; skip non-table girl rows. | `test_map_pass38_round5` failed first then OK; `captures/map-audit-pass38/round-05/`. Studio Play owed. |
| 6 | Chibi.animate model: non-Instance model reaches model.PrimaryPart | Return nil for non-Instance model before reading PrimaryPart. | `test_map_pass38_round6` failed first then OK; `captures/map-audit-pass38/round-06/`. Studio Play owed. |
| 7 | Chibi.animate seed: non-number, NaN or infinite seed reaches phase math | Use seed 0 unless seed is a finite number. | `test_map_pass38_round7` failed first then OK; `captures/map-audit-pass38/round-07/`. Studio Play owed. |
| 8 | Chibi.lighten: non-Color3 colour or bad amount reaches c.R and math.clamp | Return colour for non-Color3; normalise bad amount to 0. | `test_map_pass38_round8` failed first then OK; `captures/map-audit-pass38/round-08/`. Studio Play owed. |
| 9 | Save.push: non-Player player reaches pushProfile SetAttribute | Return for bad player before pushProfile. | `test_map_pass38_round9` failed first then OK; `captures/map-audit-pass38/round-09/`. Studio Play owed. |
| 10 | attempt door key: door table without known place key reaches TeleportAsync and string.format %d | Return unless door.key is a string with a numeric Places entry. | `test_map_pass38_round10` failed first then OK; `captures/map-audit-pass38/round-10/`. Studio Play owed. |
| 11 | succeed door data: door without name or place key reaches string.format %s and %d | Return unless door.name is a string and Places[door.key] is a number. | `test_map_pass38_round11` failed first then OK; `captures/map-audit-pass38/round-11/`. Studio Play owed. |
| 12 | finish door data: door without name or place key reaches string.format %s and %d | Return unless door.name is a string and Places[door.key] is a number. | `test_map_pass38_round12` failed first then OK; `captures/map-audit-pass38/round-12/`. Studio Play owed. |
| 13 | Pools.keyFor: non-number floor or tier reaches string.format %d | Normalise bad floor and tier to 0 before string.format. | `test_map_pass38_round13` failed first then OK; `captures/map-audit-pass38/round-13/`. Studio Play owed. |
| 14 | wordFor: non-number or NaN share reaches comparisons | Return exceptional for non-number, NaN or infinite share. | `test_map_pass38_round14` failed first then OK; `captures/map-audit-pass38/round-14/`. Studio Play owed. |
| 15 | MoodLight.skipped: non-Instance input reaches node.Name and IsA | Return true for non-Instance input before walking parents. | `test_map_pass38_round15` failed first then OK; `captures/map-audit-pass38/round-15/`. Studio Play owed. |
| 16 | BibleSweep.addRim: non-Instance input reaches FindFirstChild and Parent assignment | Return false for non-Instance input before rim work. | `test_map_pass38_round16` failed first then OK; `captures/map-audit-pass38/round-16/`. Studio Play owed. |
| 17 | DayCycle.colourClose: non-Color3 input reaches .R .G .B reads | Return false for non-Color3 inputs before colour compare. | `test_map_pass38_round17` failed first then OK; `captures/map-audit-pass38/round-17/`. Studio Play owed. |
| 18 | AreaLight.point parent: non-Instance parent reaches PointLight Parent assignment | Treat a non-Instance parent as nil so a new host part is made. | `test_map_pass38_round18` failed first then OK; `captures/map-audit-pass38/round-18/`. Studio Play owed. |
| 19 | AreaLight.mist: non-Vector3 or non-finite pos and size reach CFrame.new and Part.Size | Normalise bad pos to zero and bad size to one before making the mist part. | `test_map_pass38_round19` failed first then OK; `captures/map-audit-pass38/round-19/`. Studio Play owed. |
| 20 | VaultDress.gather: non-Instance input reaches GetDescendants | Return for non-Instance input before walking descendants. | `test_map_pass38_round20` failed first then OK; `captures/map-audit-pass38/round-20/`. Studio Play owed. |

## Close-out

- Fix/tests commit `588d2f3ec`; 20 focused tests `scripts/test/test_map_pass38_round1..20.py`.
- Fail first on pre-fix source: `Ran 20 tests ...`, `FAILED (failures=20)` (`captures/map-audit-pass38/failing-first.log`).
- Focused pass 38 after fixes: `Ran 20 tests ...`, `OK` (`captures/map-audit-pass38/focused-pass38.log`).
- Old map pass pins: `Ran 1472 tests`, `FAILED (failures=63, errors=1, skipped=805)`; all 63 failures and the one stale DeepWell pin error are pre-existing on current main outside the ten edited modules and no pass 38 test failed (`captures/map-audit-pass38/old-map-pins.log`).
- All ten BETA/map source pairs are byte-identical with `cmp`: `GirlGear`, `Chibi`, `Save`, `TravelDoors`, `GemkinPools`, `MoodLight`, `BibleSweep`, `DayCycle`, `AreaLight`, `VaultDress`.
- Proofs are under `captures/map-audit-pass38/round-01..20/` with `report.md`, `evidence.json` and `checks.log`; 20 `map pass 38` TEST ONLY ledger rows; Central-time claim and close headings on `BOARD-BUFFY.md`; handoff, where-we-are and queue updated.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames here): one real proof is enough. Recheck map-side gear stats, chibi check and animation, save push, travel door data, pool keys, light, rim sweep, day cycle and vault dressing in Play.
- Other lanes are untouched by this pass; map pass 39 is next free if briefed.
- The count mirror stays with the board lane; pass 38 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.

## Round log

- **Round 1:** GirlGear.health: bad player or non-string girl id reaches outfitOf and player.Name. Fixed: Return base health for bad player or girl id before outfit lookup. `test_map_pass38_round1` failed first then passed; Play owed.
- **Round 2:** GirlGear.charge: bad player or non-string girl id reaches outfitOf and player.Name. Fixed: Return base charge for bad player or girl id before outfit lookup. `test_map_pass38_round2` failed first then passed; Play owed.
- **Round 3:** GirlGear.dustOnHit: non-Player player reaches outfitOf and table key write. Fixed: Return 0 for bad player before outfit lookup. `test_map_pass38_round3` failed first then passed; Play owed.
- **Round 4:** GirlGear.state: non-Player player reaches outfitOf and bagOf. Fixed: Return an empty girls list for bad player before outfit lookup. `test_map_pass38_round4` failed first then passed; Play owed.
- **Round 5:** Chibi.checkAll: non-table roster reaches roster.all and girl.id. Fixed: Return 0 and an empty list for bad roster; skip non-table girl rows. `test_map_pass38_round5` failed first then passed; Play owed.
- **Round 6:** Chibi.animate model: non-Instance model reaches model.PrimaryPart. Fixed: Return nil for non-Instance model before reading PrimaryPart. `test_map_pass38_round6` failed first then passed; Play owed.
- **Round 7:** Chibi.animate seed: non-number, NaN or infinite seed reaches phase math. Fixed: Use seed 0 unless seed is a finite number. `test_map_pass38_round7` failed first then passed; Play owed.
- **Round 8:** Chibi.lighten: non-Color3 colour or bad amount reaches c.R and math.clamp. Fixed: Return colour for non-Color3; normalise bad amount to 0. `test_map_pass38_round8` failed first then passed; Play owed.
- **Round 9:** Save.push: non-Player player reaches pushProfile SetAttribute. Fixed: Return for bad player before pushProfile. `test_map_pass38_round9` failed first then passed; Play owed.
- **Round 10:** attempt door key: door table without known place key reaches TeleportAsync and string.format %d. Fixed: Return unless door.key is a string with a numeric Places entry. `test_map_pass38_round10` failed first then passed; Play owed.
- **Round 11:** succeed door data: door without name or place key reaches string.format %s and %d. Fixed: Return unless door.name is a string and Places[door.key] is a number. `test_map_pass38_round11` failed first then passed; Play owed.
- **Round 12:** finish door data: door without name or place key reaches string.format %s and %d. Fixed: Return unless door.name is a string and Places[door.key] is a number. `test_map_pass38_round12` failed first then passed; Play owed.
- **Round 13:** Pools.keyFor: non-number floor or tier reaches string.format %d. Fixed: Normalise bad floor and tier to 0 before string.format. `test_map_pass38_round13` failed first then passed; Play owed.
- **Round 14:** wordFor: non-number or NaN share reaches comparisons. Fixed: Return exceptional for non-number, NaN or infinite share. `test_map_pass38_round14` failed first then passed; Play owed.
- **Round 15:** MoodLight.skipped: non-Instance input reaches node.Name and IsA. Fixed: Return true for non-Instance input before walking parents. `test_map_pass38_round15` failed first then passed; Play owed.
- **Round 16:** BibleSweep.addRim: non-Instance input reaches FindFirstChild and Parent assignment. Fixed: Return false for non-Instance input before rim work. `test_map_pass38_round16` failed first then passed; Play owed.
- **Round 17:** DayCycle.colourClose: non-Color3 input reaches .R .G .B reads. Fixed: Return false for non-Color3 inputs before colour compare. `test_map_pass38_round17` failed first then passed; Play owed.
- **Round 18:** AreaLight.point parent: non-Instance parent reaches PointLight Parent assignment. Fixed: Treat a non-Instance parent as nil so a new host part is made. `test_map_pass38_round18` failed first then passed; Play owed.
- **Round 19:** AreaLight.mist: non-Vector3 or non-finite pos and size reach CFrame.new and Part.Size. Fixed: Normalise bad pos to zero and bad size to one before making the mist part. `test_map_pass38_round19` failed first then passed; Play owed.
- **Round 20:** VaultDress.gather: non-Instance input reaches GetDescendants. Fixed: Return for non-Instance input before walking descendants. `test_map_pass38_round20` failed first then passed; Play owed.
