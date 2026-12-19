# Map audit pass 39 (TEST ONLY)

Pass 39 is a 20-round map-side audit on newest main `30a0a22b3` after pass 38 closed. Pass 39 was free on newest fetched main (no map pass 39 doc, test, board claim or ledger row) and was claimed with a Central-time `FROM: BUCK` heading before source edits. World, NPC, card, pickaxe and other active lanes were not started or changed. Scope is map-side modules only: `DeepGates`, `GemkinGuidebook`, `GradeLabel`, `RigPart`, `Claim`, `CuttingHouse`, `GemkinPools`, `TravelDoors`, `Wallet`, `VaultDress` and `Chibi`. Each round adds a test that fails first, then a small guard in BETA source and the matching byte-identical map copy.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light, HUD, lighting and other lanes' active files were not touched. The count mirror was left to the board lane.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | DeepGates.saveToast: non-Player Instance passes the typeof guard and reaches Save.toast and SetAttribute | Reject a non-Player Instance in saveToast before the Save lookup. | `test_map_pass39_round1` failed first then OK; `captures/map-audit-pass39/round-01/`. Studio Play owed. |
| 2 | DeepGates.travel: non-Instance character reaches FindFirstChild on Character | Return when Character is non-nil and not an Instance before reading HumanoidRootPart. | `test_map_pass39_round2` failed first then OK; `captures/map-audit-pass39/round-02/`. Studio Play owed. |
| 3 | GemkinGuidebook rules: non-table guidebook rules or freeFloors reaches ipairs and rules.price lookup | Normalise non-table rules and freeFloors to the safe defaults before the floor loop. | `test_map_pass39_round3` failed first then OK; `captures/map-audit-pass39/round-03/`. Studio Play owed. |
| 4 | GemkinGuidebook pageFor price: non-table price reaches rules.price[floor] indexing | Normalise a non-table price to an empty table before pageFor. | `test_map_pass39_round4` failed first then OK; `captures/map-audit-pass39/round-04/`. Studio Play owed. |
| 5 | GradeLabel.number: non-finite number shown reaches math.floor and math.clamp | Return 1 for NaN or infinite numbers before the clamp. | `test_map_pass39_round5` failed first then OK; `captures/map-audit-pass39/round-05/`. Studio Play owed. |
| 6 | GradeLabel.of: non-finite grade number reaches math.floor and tostring | Return I for a NaN or infinite grade before the number branch. | `test_map_pass39_round6` failed first then OK; `captures/map-audit-pass39/round-06/`. Studio Play owed. |
| 7 | RigPart.part: empty name reaches FindFirstChild | Return nil for an empty part name before FindFirstChild. | `test_map_pass39_round7` failed first then OK; `captures/map-audit-pass39/round-07/`. Studio Play owed. |
| 8 | RigPart.joint: empty key reaches JOINT fallback and FindFirstChild | Return nil for an empty joint key before lookup. | `test_map_pass39_round8` failed first then OK; `captures/map-audit-pass39/round-08/`. Studio Play owed. |
| 9 | Claim.part: bad parent, name, size, CFrame, colour, material or extra reaches Instance.new and property writes | Return nil for bad part input and non-finite vectors before making the part. | `test_map_pass39_round9` failed first then OK; `captures/map-audit-pass39/round-09/`. Studio Play owed. |
| 10 | Claim.setLine: non-Instance board, bad index or non-string text reaches GetDescendants and concat | Return unless the sign is an Instance, index is finite and text is a string. | `test_map_pass39_round10` failed first then OK; `captures/map-audit-pass39/round-10/`. Studio Play owed. |
| 11 | Claim.claim plot index: bad plot.index reaches string.format %d and attributes | Return false unless plot.index is a finite number. | `test_map_pass39_round11` failed first then OK; `captures/map-audit-pass39/round-11/`. Studio Play owed. |
| 12 | CuttingHouse.cut core: non-table core reaches core.label, core.tier and core.gradeName | Treat a non-table taken core as uncuttable and return before use. | `test_map_pass39_round12` failed first then OK; `captures/map-audit-pass39/round-12/`. Studio Play owed. |
| 13 | CuttingHouse.rateFor glimmer: bad seam glimmer from Config reaches Wallet.add and string.format %d | Normalise non-number, non-finite or negative glimmer to 0 and floor valid values. | `test_map_pass39_round13` failed first then OK; `captures/map-audit-pass39/round-13/`. Studio Play owed. |
| 14 | Pools.keyFor: non-string map, kind or zone reaches string.format %s | Normalise non-string map and zone to * and kind to empty before formatting the key. | `test_map_pass39_round14` failed first then OK; `captures/map-audit-pass39/round-14/`. Studio Play owed. |
| 15 | Pools.find: non-finite floor or tier passes type checks and finds a row as floor 0 | Return nil for NaN or infinite floor and tier before key lookup. | `test_map_pass39_round15` failed first then OK; `captures/map-audit-pass39/round-15/`. Studio Play owed. |
| 16 | TravelDoors arrived: non-Instance character reaches FindFirstChild and WaitForChild | Return from arrived when char is not an Instance before reading HumanoidRootPart. | `test_map_pass39_round16` failed first then OK; `captures/map-audit-pass39/round-16/`. Studio Play owed. |
| 17 | TravelDoors.watchArrival: non-Player Instance reaches joinSource and CharacterAdded | Return unless player is a Player before joinSource and attribute writes. | `test_map_pass39_round17` failed first then OK; `captures/map-audit-pass39/round-17/`. Studio Play owed. |
| 18 | Wallet.start watch: non-Player input reaches seen table and CharacterAdded connect | Return unless player is a Player before the seen table and CharacterAdded connect. | `test_map_pass39_round18` failed first then OK; `captures/map-audit-pass39/round-18/`. Studio Play owed. |
| 19 | VaultDress.part: bad name, CFrame, size, colour or material reaches Instance.new and property writes | Return nil for bad part input and non-finite vectors before making the part. | `test_map_pass39_round19` failed first then OK; `captures/map-audit-pass39/round-19/`. Studio Play owed. |
| 20 | Chibi.checkAll girl id: girl table without a string id reaches string concat with msg | Skip a girl row whose id is missing or empty before counting and concat. | `test_map_pass39_round20` failed first then OK; `captures/map-audit-pass39/round-20/`. Studio Play owed. |

## Close-out

- Fix/tests commit `8ef1c5cd5`; 20 focused tests `scripts/test/test_map_pass39_round1..20.py`.
- Fail first on pre-fix source: `Ran 20 tests ...`, `FAILED (failures=20)` (`captures/map-audit-pass39/failing-first.log`).
- Focused pass 39 after fixes: `Ran 20 tests ...`, `OK` (`captures/map-audit-pass39/focused-pass39.log`).
- Old map pass pins: `Ran 1492 tests`, `FAILED (failures=63, errors=1, skipped=805)`; all 63 failures and the one stale DeepWell pin error are pre-existing on current main outside the eleven edited modules and no pass 39 test failed (`captures/map-audit-pass39/old-map-pins.log`).
- All eleven BETA/map source pairs are byte-identical with `cmp`: `DeepGates`, `GemkinGuidebook`, `GradeLabel`, `RigPart`, `Claim`, `CuttingHouse`, `GemkinPools`, `TravelDoors`, `Wallet`, `VaultDress`, `Chibi`.
- Proofs are under `captures/map-audit-pass39/round-01..20/` with `report.md`, `evidence.json` and `checks.log`; 20 `map pass 39` TEST ONLY ledger rows; Central-time claim and close headings on `BOARD-BUFFY.md`; handoff, where-we-are and queue updated.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames here): one real proof is enough. Recheck map-side gates, guidebook rules, grade labels, rig lookup, claim parts and lines, cutting cores and glimmer, pool keys and finds, arrival handling, wallet watch, vault parts and chibi roster rows in Play.
- Other lanes are untouched by this pass; map pass 40 is next free if briefed.
- The count mirror stays with the board lane; pass 39 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.

## Round log

- **Round 1:** DeepGates.saveToast: non-Player Instance passes the typeof guard and reaches Save.toast and SetAttribute. Fixed: Reject a non-Player Instance in saveToast before the Save lookup. `test_map_pass39_round1` failed first then passed; Play owed.
- **Round 2:** DeepGates.travel: non-Instance character reaches FindFirstChild on Character. Fixed: Return when Character is non-nil and not an Instance before reading HumanoidRootPart. `test_map_pass39_round2` failed first then passed; Play owed.
- **Round 3:** GemkinGuidebook rules: non-table guidebook rules or freeFloors reaches ipairs and rules.price lookup. Fixed: Normalise non-table rules and freeFloors to the safe defaults before the floor loop. `test_map_pass39_round3` failed first then passed; Play owed.
- **Round 4:** GemkinGuidebook pageFor price: non-table price reaches rules.price[floor] indexing. Fixed: Normalise a non-table price to an empty table before pageFor. `test_map_pass39_round4` failed first then passed; Play owed.
- **Round 5:** GradeLabel.number: non-finite number shown reaches math.floor and math.clamp. Fixed: Return 1 for NaN or infinite numbers before the clamp. `test_map_pass39_round5` failed first then passed; Play owed.
- **Round 6:** GradeLabel.of: non-finite grade number reaches math.floor and tostring. Fixed: Return I for a NaN or infinite grade before the number branch. `test_map_pass39_round6` failed first then passed; Play owed.
- **Round 7:** RigPart.part: empty name reaches FindFirstChild. Fixed: Return nil for an empty part name before FindFirstChild. `test_map_pass39_round7` failed first then passed; Play owed.
- **Round 8:** RigPart.joint: empty key reaches JOINT fallback and FindFirstChild. Fixed: Return nil for an empty joint key before lookup. `test_map_pass39_round8` failed first then passed; Play owed.
- **Round 9:** Claim.part: bad parent, name, size, CFrame, colour, material or extra reaches Instance.new and property writes. Fixed: Return nil for bad part input and non-finite vectors before making the part. `test_map_pass39_round9` failed first then passed; Play owed.
- **Round 10:** Claim.setLine: non-Instance board, bad index or non-string text reaches GetDescendants and concat. Fixed: Return unless the sign is an Instance, index is finite and text is a string. `test_map_pass39_round10` failed first then passed; Play owed.
- **Round 11:** Claim.claim plot index: bad plot.index reaches string.format %d and attributes. Fixed: Return false unless plot.index is a finite number. `test_map_pass39_round11` failed first then passed; Play owed.
- **Round 12:** CuttingHouse.cut core: non-table core reaches core.label, core.tier and core.gradeName. Fixed: Treat a non-table taken core as uncuttable and return before use. `test_map_pass39_round12` failed first then passed; Play owed.
- **Round 13:** CuttingHouse.rateFor glimmer: bad seam glimmer from Config reaches Wallet.add and string.format %d. Fixed: Normalise non-number, non-finite or negative glimmer to 0 and floor valid values. `test_map_pass39_round13` failed first then passed; Play owed.
- **Round 14:** Pools.keyFor: non-string map, kind or zone reaches string.format %s. Fixed: Normalise non-string map and zone to * and kind to empty before formatting the key. `test_map_pass39_round14` failed first then passed; Play owed.
- **Round 15:** Pools.find: non-finite floor or tier passes type checks and finds a row as floor 0. Fixed: Return nil for NaN or infinite floor and tier before key lookup. `test_map_pass39_round15` failed first then passed; Play owed.
- **Round 16:** TravelDoors arrived: non-Instance character reaches FindFirstChild and WaitForChild. Fixed: Return from arrived when char is not an Instance before reading HumanoidRootPart. `test_map_pass39_round16` failed first then passed; Play owed.
- **Round 17:** TravelDoors.watchArrival: non-Player Instance reaches joinSource and CharacterAdded. Fixed: Return unless player is a Player before joinSource and attribute writes. `test_map_pass39_round17` failed first then passed; Play owed.
- **Round 18:** Wallet.start watch: non-Player input reaches seen table and CharacterAdded connect. Fixed: Return unless player is a Player before the seen table and CharacterAdded connect. `test_map_pass39_round18` failed first then passed; Play owed.
- **Round 19:** VaultDress.part: bad name, CFrame, size, colour or material reaches Instance.new and property writes. Fixed: Return nil for bad part input and non-finite vectors before making the part. `test_map_pass39_round19` failed first then passed; Play owed.
- **Round 20:** Chibi.checkAll girl id: girl table without a string id reaches string concat with msg. Fixed: Skip a girl row whose id is missing or empty before counting and concat. `test_map_pass39_round20` failed first then passed; Play owed.
