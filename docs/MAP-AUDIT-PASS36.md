# Map audit pass 36 (TEST ONLY)

Pass 36 is a 20-round map-side audit on current main after pass 35 closed and world pass 17 closed. Pass 36 was free on newest main at claim time (no map pass 36 doc, test or board claim) and was claimed with a Central-time `FROM: BUCK` heading before source edits. World pass 17 had just closed on other files; it was not started or changed here. Scope is map-side modules only: DeepGates, RouteScan, Claim, CuttingHouse, Wallet, GemkinPools, GemkinGuidebook, GradeLabel and RigPart. Each round adds a test that fails first, then a small input guard in BETA source and the matching byte-identical map copy.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light, HUD, lighting and other lanes' active files were not touched. The count mirror was left to the board lane.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | DeepGates.saveToast accepts bad input: bad player or non-string toast text | Add an Instance/string guard at the top of saveToast before Save.toast or SetAttribute. | `test_map_pass36_round1` failed first then OK; `captures/map-audit-pass36/round-01/`. Studio Play owed. |
| 2 | DeepGates Triggered handler accepts bad input: non-Instance player reaches the cooldown table | Guard the Triggered handler before reading last[player] and os.clock(). | `test_map_pass36_round2` failed first then OK; `captures/map-audit-pass36/round-02/`. Studio Play owed. |
| 3 | RouteScan.part accepts bad input: bad coordinates reach Vector3/Instance creation | Guard local part coordinates for type and finiteness before creating a Part. | `test_map_pass36_round3` failed first then OK; `captures/map-audit-pass36/round-03/`. Studio Play owed. |
| 4 | Claim.claim accepts bad input: non-Player Instance reaches player.UserId | Reject an Instance that is not a Player before reading UserId. | `test_map_pass36_round4` failed first then OK; `captures/map-audit-pass36/round-04/`. Studio Play owed. |
| 5 | Claim.collect accepts bad input: non-Player Instance reaches player.UserId and Name | Reject an Instance that is not a Player before reading UserId and Name. | `test_map_pass36_round5` failed first then OK; `captures/map-audit-pass36/round-05/`. Studio Play owed. |
| 6 | Claim.payNow accepts bad input: NaN, infinite or non-number index silently returns paid | Validate optional index as a finite integer and return bad index otherwise. | `test_map_pass36_round6` failed first then OK; `captures/map-audit-pass36/round-06/`. Studio Play owed. |
| 7 | CuttingHouse.cut accepts bad input: non-Player Instance reaches Mining.cores and Save.profile | Reject an Instance that is not a Player before Mining and Save calls. | `test_map_pass36_round7` failed first then OK; `captures/map-audit-pass36/round-07/`. Studio Play owed. |
| 8 | Wallet.ensure accepts bad input: non-Player Instance reaches Save.profile | Reject an Instance that is not a Player before Save.profile. | `test_map_pass36_round8` failed first then OK; `captures/map-audit-pass36/round-08/`. Studio Play owed. |
| 9 | Wallet.add accepts bad input: non-Player Instance reaches Save.profile through ensure | Reject an Instance that is not a Player before ensure and wallet math. | `test_map_pass36_round9` failed first then OK; `captures/map-audit-pass36/round-09/`. Studio Play owed. |
| 10 | Wallet.spend accepts bad input: non-Player Instance reaches Save.profile through ensure | Reject an Instance that is not a Player before ensure and wallet math. | `test_map_pass36_round10` failed first then OK; `captures/map-audit-pass36/round-10/`. Studio Play owed. |
| 11 | Wallet.push accepts bad input: non-Player Instance reaches Save.profile through ensure | Reject an Instance that is not a Player before pushing wallet attributes. | `test_map_pass36_round11` failed first then OK; `captures/map-audit-pass36/round-11/`. Studio Play owed. |
| 12 | GemkinPools.areaOf accepts bad input: truthy non-Instance node reaches GetAttribute | Require an Instance node before GetAttribute and floorOf. | `test_map_pass36_round12` failed first then OK; `captures/map-audit-pass36/round-12/`. Studio Play owed. |
| 13 | GemkinPools.floorOf accepts bad input: truthy non-Instance node reaches GetAttribute | Require an Instance node before GetAttribute and GetPivot. | `test_map_pass36_round13` failed first then OK; `captures/map-audit-pass36/round-13/`. Studio Play owed. |
| 14 | GemkinPools.kindOf accepts bad input: non-Instance node reaches node.Name and string.match | Require an Instance node before reading node.Name. | `test_map_pass36_round14` failed first then OK; `captures/map-audit-pass36/round-14/`. Studio Play owed. |
| 15 | GemkinPools.rowFor accepts bad input: non-Instance node reaches kindOf and floorOf | Require an Instance node before kindOf and floorOf. | `test_map_pass36_round15` failed first then OK; `captures/map-audit-pass36/round-15/`. Studio Play owed. |
| 16 | GemkinGuidebook.priceOf accepts bad input: NaN or non-number floor reaches the floors table index | Validate finite number floor before indexing Guidebook.floors. | `test_map_pass36_round16` failed first then OK; `captures/map-audit-pass36/round-16/`. Studio Play owed. |
| 17 | GemkinGuidebook.isFree accepts bad input: NaN or non-number floor reaches the floors table index | Validate finite number floor before indexing Guidebook.floors. | `test_map_pass36_round17` failed first then OK; `captures/map-audit-pass36/round-17/`. Studio Play owed. |
| 18 | GradeLabel.letter accepts bad input: non-number, NaN or infinite number reaches math.floor and the letter table | Validate finite number before math.floor and LETTERS lookup, fallback I. | `test_map_pass36_round18` failed first then OK; `captures/map-audit-pass36/round-18/`. Studio Play owed. |
| 19 | RigPart.part accepts bad input: truthy non-Instance model or non-string name reaches FindFirstChild | Require an Instance model and string name before FindFirstChild. | `test_map_pass36_round19` failed first then OK; `captures/map-audit-pass36/round-19/`. Studio Play owed. |
| 20 | RigPart.joint accepts bad input: truthy non-Instance model or non-string key reaches FindFirstChild | Require an Instance model and string key before joint lookup. | `test_map_pass36_round20` failed first then OK; `captures/map-audit-pass36/round-20/`. Studio Play owed. |

## Close-out

- Fix/tests commit `1142c0800`; 20 focused tests `scripts/test/test_map_pass36_round1..20.py`.
- Fail first on pre-fix source: `Ran 20 tests in 0.003s`, `FAILED (failures=20)` (`captures/map-audit-pass36/failing-first.log`).
- Focused pass 36 after fixes: `Ran 20 tests in 0.002s`, `OK` (`captures/map-audit-pass36/focused-pass36.log`).
- Old map pins: `test_map_pass35_round1..20` + `test_world_pass13_round13` + `test_world_pass14_round15` + `test_map_pass29_round6` → `Ran 23 tests ... OK`. Wider old-module reference run: 244 tests, 6 pre-existing baseline failures (module contract/Mining, first-two-minutes Luau specs, map pass 3 round 14 Luau shim verified failing on HEAD source), 122 skipped.
- All nine BETA/map source pairs are byte-identical with `cmp`: DeepGates, RouteScan, Claim, CuttingHouse, Wallet, GemkinPools, GemkinGuidebook, GradeLabel, RigPart.
- Proofs are under `captures/map-audit-pass36/round-01..20/` with `report.md`, `evidence.json` and `checks.log`; 20 `map pass 36` TEST ONLY ledger rows; Central-time claim and close headings on `BOARD-BUFFY.md`; handoff, where-we-are and queue updated.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames here): one real proof is enough. Recheck map-side gates, claim signs, cutting house, wallet/Shards displays, guidebook pages and R6 rig helpers in Play.
- World pass 17 and other lanes are untouched by this pass; map pass 37 is next free if briefed.
- The count mirror stays with the board lane; pass 36 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.

## Round log

- **Round 1:** DeepGates.saveToast accepts bad input: bad player or non-string toast text. Fixed: Add an Instance/string guard at the top of saveToast before Save.toast or SetAttribute. `test_map_pass36_round1` failed first then passed; Play owed.
- **Round 2:** DeepGates Triggered handler accepts bad input: non-Instance player reaches the cooldown table. Fixed: Guard the Triggered handler before reading last[player] and os.clock(). `test_map_pass36_round2` failed first then passed; Play owed.
- **Round 3:** RouteScan.part accepts bad input: bad coordinates reach Vector3/Instance creation. Fixed: Guard local part coordinates for type and finiteness before creating a Part. `test_map_pass36_round3` failed first then passed; Play owed.
- **Round 4:** Claim.claim accepts bad input: non-Player Instance reaches player.UserId. Fixed: Reject an Instance that is not a Player before reading UserId. `test_map_pass36_round4` failed first then passed; Play owed.
- **Round 5:** Claim.collect accepts bad input: non-Player Instance reaches player.UserId and Name. Fixed: Reject an Instance that is not a Player before reading UserId and Name. `test_map_pass36_round5` failed first then passed; Play owed.
- **Round 6:** Claim.payNow accepts bad input: NaN, infinite or non-number index silently returns paid. Fixed: Validate optional index as a finite integer and return bad index otherwise. `test_map_pass36_round6` failed first then passed; Play owed.
- **Round 7:** CuttingHouse.cut accepts bad input: non-Player Instance reaches Mining.cores and Save.profile. Fixed: Reject an Instance that is not a Player before Mining and Save calls. `test_map_pass36_round7` failed first then passed; Play owed.
- **Round 8:** Wallet.ensure accepts bad input: non-Player Instance reaches Save.profile. Fixed: Reject an Instance that is not a Player before Save.profile. `test_map_pass36_round8` failed first then passed; Play owed.
- **Round 9:** Wallet.add accepts bad input: non-Player Instance reaches Save.profile through ensure. Fixed: Reject an Instance that is not a Player before ensure and wallet math. `test_map_pass36_round9` failed first then passed; Play owed.
- **Round 10:** Wallet.spend accepts bad input: non-Player Instance reaches Save.profile through ensure. Fixed: Reject an Instance that is not a Player before ensure and wallet math. `test_map_pass36_round10` failed first then passed; Play owed.
- **Round 11:** Wallet.push accepts bad input: non-Player Instance reaches Save.profile through ensure. Fixed: Reject an Instance that is not a Player before pushing wallet attributes. `test_map_pass36_round11` failed first then passed; Play owed.
- **Round 12:** GemkinPools.areaOf accepts bad input: truthy non-Instance node reaches GetAttribute. Fixed: Require an Instance node before GetAttribute and floorOf. `test_map_pass36_round12` failed first then passed; Play owed.
- **Round 13:** GemkinPools.floorOf accepts bad input: truthy non-Instance node reaches GetAttribute. Fixed: Require an Instance node before GetAttribute and GetPivot. `test_map_pass36_round13` failed first then passed; Play owed.
- **Round 14:** GemkinPools.kindOf accepts bad input: non-Instance node reaches node.Name and string.match. Fixed: Require an Instance node before reading node.Name. `test_map_pass36_round14` failed first then passed; Play owed.
- **Round 15:** GemkinPools.rowFor accepts bad input: non-Instance node reaches kindOf and floorOf. Fixed: Require an Instance node before kindOf and floorOf. `test_map_pass36_round15` failed first then passed; Play owed.
- **Round 16:** GemkinGuidebook.priceOf accepts bad input: NaN or non-number floor reaches the floors table index. Fixed: Validate finite number floor before indexing Guidebook.floors. `test_map_pass36_round16` failed first then passed; Play owed.
- **Round 17:** GemkinGuidebook.isFree accepts bad input: NaN or non-number floor reaches the floors table index. Fixed: Validate finite number floor before indexing Guidebook.floors. `test_map_pass36_round17` failed first then passed; Play owed.
- **Round 18:** GradeLabel.letter accepts bad input: non-number, NaN or infinite number reaches math.floor and the letter table. Fixed: Validate finite number before math.floor and LETTERS lookup, fallback I. `test_map_pass36_round18` failed first then passed; Play owed.
- **Round 19:** RigPart.part accepts bad input: truthy non-Instance model or non-string name reaches FindFirstChild. Fixed: Require an Instance model and string name before FindFirstChild. `test_map_pass36_round19` failed first then passed; Play owed.
- **Round 20:** RigPart.joint accepts bad input: truthy non-Instance model or non-string key reaches FindFirstChild. Fixed: Require an Instance model and string key before joint lookup. `test_map_pass36_round20` failed first then passed; Play owed.
