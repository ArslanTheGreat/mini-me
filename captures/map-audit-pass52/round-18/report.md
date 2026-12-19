# Map audit pass 52 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/BlockyBody.luau` and map copy `projects/hidden-gems/Server/BlockyBody.luau`.
- **Function:** swapBody R6 warn
- **Fault:** BlockyBody warned in Output when an R6 swap failed instead of failing quietly.
- **Fix:** Remove the warn; swapBody already returns nil.
- **Focused test:** `test_map_pass52_round18` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `145476651`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
