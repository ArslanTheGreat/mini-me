# Map audit pass 52 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** top-level require
- **Fault:** Clutter required Roster at top level with an unbounded WaitForChild, so boot could hang if Shared/Roster arrived late.
- **Fix:** Wrap the Roster require in pcall with 5 s waits on Shared and Roster and fall back to an empty table.
- **Focused test:** `test_map_pass52_round01` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `145476651`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
