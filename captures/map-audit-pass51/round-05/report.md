# Map audit pass 51 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticForms.luau` and map copy `projects/hidden-gems/Server/RusticForms.luau`.
- **Function:** hide() hidden old look
- **Fault:** Hidden old trunks and canopies in RusticForms kept CanCollide, CanQuery and CanTouch on, leaving invisible colliders, query hits and touch handlers.
- **Fix:** hide() now sets CanCollide=false, CanQuery=false and CanTouch=false when it hides a part.
- **Focused test:** `test_map_pass51_round05` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
