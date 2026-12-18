# Map audit pass 40 (TEST ONLY)

Pass 40 is a 20-round map-side audit on newest main `c5e69d42d` after pass 39 closed. Pass 40 was free on newest fetched main (no map pass 40 doc, test, board claim or ledger row) and was claimed with a Central-time `FROM: BUCK` heading before source edits. World, NPC, card, pickaxe and other active lanes were not started or changed. Scope is map-side modules only: `DeepGates`, `GemkinPools`, `Claim`, `CuttingHouse`, `TravelDoors`, `AreaLight`, `Chibi`, `GirlGear`, `RigPart`, `GemkinGuidebook`, `DayCycle` and `Save`. `VaultDress` and `Clutter` were left alone because the world lane touched them. Each round adds a test that fails first, then a small guard in BETA source and the matching byte-identical map copy.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light, HUD, lighting and other lanes' active files were not touched. The count mirror was left to the board lane.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | DeepGates.start max distance: non-number MaxActivationDistance from a stale prompt reaches the < 12 compare | Check that MaxActivationDistance is a finite number before the compare. | `test_map_pass40_round1` failed first then OK; `captures/map-audit-pass40/round-01/`. Studio Play owed. |
| 2 | DeepGates trigger player: non-Player Instance passes the typeof guard and enters the cooldown table and travel call | Reject a non-Player Instance before reading the clock and cooldown table. | `test_map_pass40_round2` failed first then OK; `captures/map-audit-pass40/round-02/`. Studio Play owed. |
| 3 | Pools.areaOf pivot: Instance without GetPivot, such as a Folder, reaches node:GetPivot in areaOf | Call GetPivot in pcall and return road when it fails or gives no CFrame. | `test_map_pass40_round3` failed first then OK; `captures/map-audit-pass40/round-03/`. Studio Play owed. |
| 4 | Pools.floorOf pivot: Instance without GetPivot, such as a Folder, reaches node:GetPivot in floorOf | Call GetPivot in pcall and return nil when it fails or gives no CFrame. | `test_map_pass40_round4` failed first then OK; `captures/map-audit-pass40/round-04/`. Studio Play owed. |
| 5 | Claim.onPlayerAdded: non-Player input reaches the byPlayer table and UserId reads | Return unless player is a Player at the top of onPlayerAdded. | `test_map_pass40_round5` failed first then OK; `captures/map-audit-pass40/round-05/`. Studio Play owed. |
| 6 | CuttingHouse.start repeat: second start call rebuilds the bench and rays with no started guard | Add a started guard before the start raycast and build. | `test_map_pass40_round6` failed first then OK; `captures/map-audit-pass40/round-06/`. Studio Play owed. |
| 7 | TravelDoors.piece vectors: NaN or infinite size and CFrame pass the type guard and reach part property writes | Return nil for non-finite size or CFrame before FindFirstChild. | `test_map_pass40_round7` failed first then OK; `captures/map-audit-pass40/round-07/`. Studio Play owed. |
| 8 | AreaLight.spot input: bad name, position, brightness, range, colour or angle reaches Instance.new and SpotLight writes | Return nil for bad or non-finite spot input before making the part. | `test_map_pass40_round8` failed first then OK; `captures/map-audit-pass40/round-08/`. Studio Play owed. |
| 9 | AreaLight.point input: bad position, brightness, range or colour reaches CFrame.new and PointLight writes | Return nil for bad or non-finite point input before parent handling and PointLight writes. | `test_map_pass40_round9` failed first then OK; `captures/map-audit-pass40/round-09/`. Studio Play owed. |
| 10 | Chibi.part input: bad parent, name, size, colour, CFrame, shape or material reaches Instance.new and property writes | Return nil for bad part input and non-finite vectors before making the part. | `test_map_pass40_round10` failed first then OK; `captures/map-audit-pass40/round-10/`. Studio Play owed. |
| 11 | Chibi.build girl id: girl table without a string id reaches the model name concat | Return nil unless girl.id is a non-empty string before building the model. | `test_map_pass40_round11` failed first then OK; `captures/map-audit-pass40/round-11/`. Studio Play owed. |
| 12 | Chibi.build colours: table girl without Color3 skin or cloth reaches part colour writes | Default bad skin and cloth colours to safe Color3 values before building parts. | `test_map_pass40_round12` failed first then OK; `captures/map-audit-pass40/round-12/`. Studio Play owed. |
| 13 | GirlGear.dropFromSeam tier: non-string tier reaches the seam rank table lookup and defaults to rank 1 | Return nil unless tier is a string before the rank lookup. | `test_map_pass40_round13` failed first then OK; `captures/map-audit-pass40/round-13/`. Studio Play owed. |
| 14 | GirlGear.dropFromBank tier: non-string tier reaches the bank tier compares | Return nil unless tier is a string before the grade compares. | `test_map_pass40_round14` failed first then OK; `captures/map-audit-pass40/round-14/`. Studio Play owed. |
| 15 | GirlGear.dropFromCreature kind: non-string kind reaches the creature kind compares | Return nil unless kind is a string before the grade compares. | `test_map_pass40_round15` failed first then OK; `captures/map-audit-pass40/round-15/`. Studio Play owed. |
| 16 | CuttingHouse.rateFor row: non-table shardPerCut row reaches row[gradeName] indexing | Return nil unless the rate row is a table before indexing it. | `test_map_pass40_round16` failed first then OK; `captures/map-audit-pass40/round-16/`. Studio Play owed. |
| 17 | RigPart.joint names: non-table JOINT entry reaches ipairs | Normalise a non-table JOINT entry to a one-name list before ipairs. | `test_map_pass40_round17` failed first then OK; `captures/map-audit-pass40/round-17/`. Studio Play owed. |
| 18 | GemkinGuidebook rows: non-table GemkinPools.rows reaches ipairs at load | Use an empty list when GemkinPools.rows is not a table before the row loop. | `test_map_pass40_round18` failed first then OK; `captures/map-audit-pass40/round-18/`. Studio Play owed. |
| 19 | DayCycle.colourClose tolerance: non-number, NaN, infinite or negative tolerance reaches the <= compares | Normalise a bad tolerance to 0.01 before comparing colour channels. | `test_map_pass40_round19` failed first then OK; `captures/map-audit-pass40/round-19/`. Studio Play owed. |
| 20 | Save.save player: non-Player player reaches the sessions lookup and later name and attribute writes | Return false unless player is a Player before touching sessions. | `test_map_pass40_round20` failed first then OK; `captures/map-audit-pass40/round-20/`. Studio Play owed. |

## Close-out

- Fix/tests commit `2afb5a3d0`; 20 focused tests `scripts/test/test_map_pass40_round1..20.py`.
- Fail first on pre-fix source: `Ran 20 tests ...`, `FAILED (failures=20)` (`captures/map-audit-pass40/failing-first.log`).
- Focused pass 40 after fixes: `Ran 20 tests ...`, `OK` (`captures/map-audit-pass40/focused-pass40.log`).
- Old map pass pins: `Ran 1512 tests`, `FAILED (failures=63, errors=1, skipped=805)`; all 63 failures and the one stale DeepWell pin error are pre-existing on current main outside the twelve edited modules and no pass 40 test failed (`captures/map-audit-pass40/old-map-pins.log`).
- All twelve BETA/map source pairs are byte-identical with `cmp`: `DeepGates`, `GemkinPools`, `Claim`, `CuttingHouse`, `TravelDoors`, `AreaLight`, `Chibi`, `GirlGear`, `RigPart`, `GemkinGuidebook`, `DayCycle`, `Save`.
- Proofs are under `captures/map-audit-pass40/round-01..20/` with `report.md`, `evidence.json` and `checks.log`; 20 `map pass 40` TEST ONLY ledger rows; Central-time claim and close headings on `BOARD-BUFFY.md`; handoff, where-we-are and queue updated.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames here): one real proof is enough. Recheck map-side gates, pool pivot paths, claim player add, cutting start and rates, travel door pieces, area lights, chibi parts and colours, gear drop tiers, rig names, guidebook rows, day tolerance and save player in Play.
- Other lanes are untouched by this pass; map pass 41 is next free if briefed.
- The count mirror stays with the board lane; pass 40 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.

## Round log

- **Round 1:** DeepGates.start max distance: non-number MaxActivationDistance from a stale prompt reaches the < 12 compare. Fixed: Check that MaxActivationDistance is a finite number before the compare. `test_map_pass40_round1` failed first then passed; Play owed.
- **Round 2:** DeepGates trigger player: non-Player Instance passes the typeof guard and enters the cooldown table and travel call. Fixed: Reject a non-Player Instance before reading the clock and cooldown table. `test_map_pass40_round2` failed first then passed; Play owed.
- **Round 3:** Pools.areaOf pivot: Instance without GetPivot, such as a Folder, reaches node:GetPivot in areaOf. Fixed: Call GetPivot in pcall and return road when it fails or gives no CFrame. `test_map_pass40_round3` failed first then passed; Play owed.
- **Round 4:** Pools.floorOf pivot: Instance without GetPivot, such as a Folder, reaches node:GetPivot in floorOf. Fixed: Call GetPivot in pcall and return nil when it fails or gives no CFrame. `test_map_pass40_round4` failed first then passed; Play owed.
- **Round 5:** Claim.onPlayerAdded: non-Player input reaches the byPlayer table and UserId reads. Fixed: Return unless player is a Player at the top of onPlayerAdded. `test_map_pass40_round5` failed first then passed; Play owed.
- **Round 6:** CuttingHouse.start repeat: second start call rebuilds the bench and rays with no started guard. Fixed: Add a started guard before the start raycast and build. `test_map_pass40_round6` failed first then passed; Play owed.
- **Round 7:** TravelDoors.piece vectors: NaN or infinite size and CFrame pass the type guard and reach part property writes. Fixed: Return nil for non-finite size or CFrame before FindFirstChild. `test_map_pass40_round7` failed first then passed; Play owed.
- **Round 8:** AreaLight.spot input: bad name, position, brightness, range, colour or angle reaches Instance.new and SpotLight writes. Fixed: Return nil for bad or non-finite spot input before making the part. `test_map_pass40_round8` failed first then passed; Play owed.
- **Round 9:** AreaLight.point input: bad position, brightness, range or colour reaches CFrame.new and PointLight writes. Fixed: Return nil for bad or non-finite point input before parent handling and PointLight writes. `test_map_pass40_round9` failed first then passed; Play owed.
- **Round 10:** Chibi.part input: bad parent, name, size, colour, CFrame, shape or material reaches Instance.new and property writes. Fixed: Return nil for bad part input and non-finite vectors before making the part. `test_map_pass40_round10` failed first then passed; Play owed.
- **Round 11:** Chibi.build girl id: girl table without a string id reaches the model name concat. Fixed: Return nil unless girl.id is a non-empty string before building the model. `test_map_pass40_round11` failed first then passed; Play owed.
- **Round 12:** Chibi.build colours: table girl without Color3 skin or cloth reaches part colour writes. Fixed: Default bad skin and cloth colours to safe Color3 values before building parts. `test_map_pass40_round12` failed first then passed; Play owed.
- **Round 13:** GirlGear.dropFromSeam tier: non-string tier reaches the seam rank table lookup and defaults to rank 1. Fixed: Return nil unless tier is a string before the rank lookup. `test_map_pass40_round13` failed first then passed; Play owed.
- **Round 14:** GirlGear.dropFromBank tier: non-string tier reaches the bank tier compares. Fixed: Return nil unless tier is a string before the grade compares. `test_map_pass40_round14` failed first then passed; Play owed.
- **Round 15:** GirlGear.dropFromCreature kind: non-string kind reaches the creature kind compares. Fixed: Return nil unless kind is a string before the grade compares. `test_map_pass40_round15` failed first then passed; Play owed.
- **Round 16:** CuttingHouse.rateFor row: non-table shardPerCut row reaches row[gradeName] indexing. Fixed: Return nil unless the rate row is a table before indexing it. `test_map_pass40_round16` failed first then passed; Play owed.
- **Round 17:** RigPart.joint names: non-table JOINT entry reaches ipairs. Fixed: Normalise a non-table JOINT entry to a one-name list before ipairs. `test_map_pass40_round17` failed first then passed; Play owed.
- **Round 18:** GemkinGuidebook rows: non-table GemkinPools.rows reaches ipairs at load. Fixed: Use an empty list when GemkinPools.rows is not a table before the row loop. `test_map_pass40_round18` failed first then passed; Play owed.
- **Round 19:** DayCycle.colourClose tolerance: non-number, NaN, infinite or negative tolerance reaches the <= compares. Fixed: Normalise a bad tolerance to 0.01 before comparing colour channels. `test_map_pass40_round19` failed first then passed; Play owed.
- **Round 20:** Save.save player: non-Player player reaches the sessions lookup and later name and attribute writes. Fixed: Return false unless player is a Player before touching sessions. `test_map_pass40_round20` failed first then passed; Play owed.
