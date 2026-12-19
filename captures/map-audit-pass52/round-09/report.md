# Map audit pass 52 round 09 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/TownFolk.luau` and map copy `projects/hidden-gems/Server/TownFolk.luau`.
- **Function:** top-level People
- **Fault:** TownFolk required the People sibling with an unbounded top-level WaitForChild, so a late sibling hung boot.
- **Fix:** Wait for People with a 5 s timeout.
- **Focused test:** `test_map_pass52_round09` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `145476651`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
