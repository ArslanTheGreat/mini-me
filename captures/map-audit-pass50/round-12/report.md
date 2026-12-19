# Map audit pass 50 round 12 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** carvedSign()
- **Fault:** The carved sign mark repeated the tilted board CFrame, so a tilt change could slide it off the board.
- **Fix:** Share one boardCF between the carved sign board and mark.
- **Focused test:** `test_map_pass50_round12` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `78ae71b29`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
