# Map audit pass 52 round 13 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Function:** card GirlCards waits
- **Fault:** CuttingHouse bond and card handlers waited for the GirlCards sibling with no timeout, so a missing sibling hung the handler.
- **Fix:** Add a 5 s timeout to all three GirlCards sibling waits.
- **Focused test:** `test_map_pass52_round13` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `145476651`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
