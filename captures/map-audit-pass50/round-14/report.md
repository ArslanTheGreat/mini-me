# Map audit pass 50 round 14 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/TravelDoors.luau` and map copy `projects/hidden-gems/Server/TravelDoors.luau`.
- **Function:** buildDoor() Sign
- **Fault:** The door sign CanvasSize was fixed at 500x100 while the plate face is 5.8 x 1.1, distorting the door name aspect.
- **Fix:** Derive the door sign canvas from the plate face size.
- **Focused test:** `test_map_pass50_round14` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `78ae71b29`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
