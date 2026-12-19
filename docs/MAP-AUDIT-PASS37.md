# Map audit pass 37 (TEST ONLY)

Pass 37 is a 20-round map-side audit on current main after pass 36 closed. Pass 37 was free on newest main `755664c38` (no map pass 37 doc, test or board claim) and was claimed with a Central-time `FROM: BUCK` heading before source edits. World, NPC, card, pickaxe and other active lanes were not started or changed. Scope is map-side modules only: `GirlGear`, `Chibi`, `Hoverboard`, `Save`, `TravelDoors` and `CloseButton`. Each round adds a test that fails first, then a small input guard in BETA source and the matching byte-identical map copy.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light, HUD, lighting and other lanes' active files were not touched. The count mirror was left to the board lane.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
| 1 | GirlGear.girlModel: non-string girlId reaches string concatenation and FindFirstChild | Return nil when girlId is not a string before building the model name. | `test_map_pass37_round1` failed first then OK; `captures/map-audit-pass37/round-01/`. Studio Play owed. |
| 2 | GirlGear.dropFromSeam: non-Player player reaches bagOf, push and player.Name | Reject bad player before random roll and inventory insert. | `test_map_pass37_round2` failed first then OK; `captures/map-audit-pass37/round-02/`. Studio Play owed. |
| 3 | GirlGear.dropFromBank: non-Player player reaches bagOf, push and player.Name | Reject bad player before building the charm drop. | `test_map_pass37_round3` failed first then OK; `captures/map-audit-pass37/round-03/`. Studio Play owed. |
| 4 | GirlGear.dropFromCreature: non-Player player reaches bagOf, push and player.Name | Reject bad player before building the helmet drop. | `test_map_pass37_round4` failed first then OK; `captures/map-audit-pass37/round-04/`. Studio Play owed. |
| 5 | GirlGear.dressAll: non-Player player reaches outfitOf and player.Name | Reject bad player before reading the outfit set. | `test_map_pass37_round5` failed first then OK; `captures/map-audit-pass37/round-05/`. Studio Play owed. |
| 6 | GirlGear.dustPerHit: non-number, NaN or infinite perSeam and hits reach math.max and division | Normalise bad perSeam to 0 and bad hits to 1 before math.max and division. | `test_map_pass37_round6` failed first then OK; `captures/map-audit-pass37/round-06/`. Studio Play owed. |
| 7 | GirlGear.fit: bad player, non-string girlId or unknown socket reaches string.upper, table keys and ipairs | Reject bad player, non-string girl id and unknown socket before bestIn. | `test_map_pass37_round7` failed first then OK; `captures/map-audit-pass37/round-07/`. Studio Play owed. |
| 8 | GirlGear.clear: bad player or non-string/empty girlId reaches outfitOf and table key assignment | Reject bad player and bad girl id before clearing the outfit. | `test_map_pass37_round8` failed first then OK; `captures/map-audit-pass37/round-08/`. Studio Play owed. |
| 9 | Chibi.build parent: non-Instance parent reaches part parenting | Return nil for a non-Instance parent before building any part. | `test_map_pass37_round9` failed first then OK; `captures/map-audit-pass37/round-09/`. Studio Play owed. |
| 10 | Chibi.build girl: non-table girl reaches girl.id concatenation | Return nil for a non-table girl before reading girl.id. | `test_map_pass37_round10` failed first then OK; `captures/map-audit-pass37/round-10/`. Studio Play owed. |
| 11 | Chibi.build cf: non-CFrame cf reaches CFrame arithmetic | Return nil for a non-CFrame ground point before building parts. | `test_map_pass37_round11` failed first then OK; `captures/map-audit-pass37/round-11/`. Studio Play owed. |
| 12 | Chibi.measure: non-number, NaN, infinite or non-positive scale reaches size math | Use scale 1 unless scale is a finite positive number. | `test_map_pass37_round12` failed first then OK; `captures/map-audit-pass37/round-12/`. Studio Play owed. |
| 13 | Board.isOwner: non-Player Instance reaches player.UserId | Reject a non-Player Instance before reading UserId while keeping the old Instance guard. | `test_map_pass37_round13` failed first then OK; `captures/map-audit-pass37/round-13/`. Studio Play owed. |
| 14 | Board.equip: non-Player Instance passes the old Instance guard and reaches isOwner and Character | Reject a non-Player Instance before isOwner while keeping the old guard. | `test_map_pass37_round14` failed first then OK; `captures/map-audit-pass37/round-14/`. Studio Play owed. |
| 15 | Board.unequip: non-Player Instance reaches riding table and Character | Reject a non-Player Instance before reading the riding entry while keeping the old guard. | `test_map_pass37_round15` failed first then OK; `captures/map-audit-pass37/round-15/`. Studio Play owed. |
| 16 | Save.load: non-Player or non-Instance player reaches Parent, session table and UserId | Return blank profile for bad player before session lookup and key build. | `test_map_pass37_round16` failed first then OK; `captures/map-audit-pass37/round-16/`. Studio Play owed. |
| 17 | Save.toast: bad player or non-string text reaches SetAttribute | Return on bad player or non-string toast text before SetAttribute. | `test_map_pass37_round17` failed first then OK; `captures/map-audit-pass37/round-17/`. Studio Play owed. |
| 18 | Doors.start nil model: bad door data makes buildDoor return nil and start reads model:GetDescendants | Skip the door with a print when buildDoor returns nil before reading prompts. | `test_map_pass37_round18` failed first then OK; `captures/map-audit-pass37/round-18/`. Studio Play owed. |
| 19 | TeleportInitFailed handler: non-Instance player reaches print, player.Name and SetAttribute | Return on non-Instance player before logging or writing attributes. | `test_map_pass37_round19` failed first then OK; `captures/map-audit-pass37/round-19/`. Studio Play owed. |
| 20 | CloseButton.make: non-Instance parent reaches button Parent assignment | Return nil for a non-Instance parent before making the button. | `test_map_pass37_round20` failed first then OK; `captures/map-audit-pass37/round-20/`. Studio Play owed. |

## Close-out

- Fix/tests commit `1140324d8`; 20 focused tests `scripts/test/test_map_pass37_round1..20.py`.
- Fail first on pre-fix source: `Ran 20 tests in ...`, `FAILED (failures=20)` (`captures/map-audit-pass37/failing-first.log`).
- Focused pass 37 after fixes: `Ran 20 tests in ...`, `OK` (`captures/map-audit-pass37/focused-pass37.log`).
- Old map pass pins: `Ran 1452 tests`, `FAILED (failures=63, skipped=805)`; all 63 failures are pre-existing on current main outside the six edited modules and no pass 37 test failed (`captures/map-audit-pass37/old-map-pins.log`). Hoverboard keeps the old pass 29 Instance guards before the new `IsA("Player")` guard so old pins stay green.
- All six BETA/map source pairs are byte-identical with `cmp`: `GirlGear`, `Chibi`, `Hoverboard`, `Save`, `TravelDoors`, `CloseButton`.
- Proofs are under `captures/map-audit-pass37/round-01..20/` with `report.md`, `evidence.json` and `checks.log`; 20 `map pass 37` TEST ONLY ledger rows; Central-time claim and close headings on `BOARD-BUFFY.md`; handoff, where-we-are and queue updated.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames here): one real proof is enough. Recheck map-side gear, chibi looks, hoverboard, save messages, travel doors and close buttons in Play.
- Other lanes are untouched by this pass; map pass 38 is next free if briefed.
- The count mirror stays with the board lane; pass 37 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.

## Round log

- **Round 1:** GirlGear.girlModel: non-string girlId reaches string concatenation and FindFirstChild. Fixed: Return nil when girlId is not a string before building the model name. `test_map_pass37_round1` failed first then passed; Play owed.
- **Round 2:** GirlGear.dropFromSeam: non-Player player reaches bagOf, push and player.Name. Fixed: Reject bad player before random roll and inventory insert. `test_map_pass37_round2` failed first then passed; Play owed.
- **Round 3:** GirlGear.dropFromBank: non-Player player reaches bagOf, push and player.Name. Fixed: Reject bad player before building the charm drop. `test_map_pass37_round3` failed first then passed; Play owed.
- **Round 4:** GirlGear.dropFromCreature: non-Player player reaches bagOf, push and player.Name. Fixed: Reject bad player before building the helmet drop. `test_map_pass37_round4` failed first then passed; Play owed.
- **Round 5:** GirlGear.dressAll: non-Player player reaches outfitOf and player.Name. Fixed: Reject bad player before reading the outfit set. `test_map_pass37_round5` failed first then passed; Play owed.
- **Round 6:** GirlGear.dustPerHit: non-number, NaN or infinite perSeam and hits reach math.max and division. Fixed: Normalise bad perSeam to 0 and bad hits to 1 before math.max and division. `test_map_pass37_round6` failed first then passed; Play owed.
- **Round 7:** GirlGear.fit: bad player, non-string girlId or unknown socket reaches string.upper, table keys and ipairs. Fixed: Reject bad player, non-string girl id and unknown socket before bestIn. `test_map_pass37_round7` failed first then passed; Play owed.
- **Round 8:** GirlGear.clear: bad player or non-string/empty girlId reaches outfitOf and table key assignment. Fixed: Reject bad player and bad girl id before clearing the outfit. `test_map_pass37_round8` failed first then passed; Play owed.
- **Round 9:** Chibi.build parent: non-Instance parent reaches part parenting. Fixed: Return nil for a non-Instance parent before building any part. `test_map_pass37_round9` failed first then passed; Play owed.
- **Round 10:** Chibi.build girl: non-table girl reaches girl.id concatenation. Fixed: Return nil for a non-table girl before reading girl.id. `test_map_pass37_round10` failed first then passed; Play owed.
- **Round 11:** Chibi.build cf: non-CFrame cf reaches CFrame arithmetic. Fixed: Return nil for a non-CFrame ground point before building parts. `test_map_pass37_round11` failed first then passed; Play owed.
- **Round 12:** Chibi.measure: non-number, NaN, infinite or non-positive scale reaches size math. Fixed: Use scale 1 unless scale is a finite positive number. `test_map_pass37_round12` failed first then passed; Play owed.
- **Round 13:** Board.isOwner: non-Player Instance reaches player.UserId. Fixed: Reject a non-Player Instance before reading UserId while keeping the old Instance guard. `test_map_pass37_round13` failed first then passed; Play owed.
- **Round 14:** Board.equip: non-Player Instance passes the old Instance guard and reaches isOwner and Character. Fixed: Reject a non-Player Instance before isOwner while keeping the old guard. `test_map_pass37_round14` failed first then passed; Play owed.
- **Round 15:** Board.unequip: non-Player Instance reaches riding table and Character. Fixed: Reject a non-Player Instance before reading the riding entry while keeping the old guard. `test_map_pass37_round15` failed first then passed; Play owed.
- **Round 16:** Save.load: non-Player or non-Instance player reaches Parent, session table and UserId. Fixed: Return blank profile for bad player before session lookup and key build. `test_map_pass37_round16` failed first then passed; Play owed.
- **Round 17:** Save.toast: bad player or non-string text reaches SetAttribute. Fixed: Return on bad player or non-string toast text before SetAttribute. `test_map_pass37_round17` failed first then passed; Play owed.
- **Round 18:** Doors.start nil model: bad door data makes buildDoor return nil and start reads model:GetDescendants. Fixed: Skip the door with a print when buildDoor returns nil before reading prompts. `test_map_pass37_round18` failed first then passed; Play owed.
- **Round 19:** TeleportInitFailed handler: non-Instance player reaches print, player.Name and SetAttribute. Fixed: Return on non-Instance player before logging or writing attributes. `test_map_pass37_round19` failed first then passed; Play owed.
- **Round 20:** CloseButton.make: non-Instance parent reaches button Parent assignment. Fixed: Return nil for a non-Instance parent before making the button. `test_map_pass37_round20` failed first then passed; Play owed.
