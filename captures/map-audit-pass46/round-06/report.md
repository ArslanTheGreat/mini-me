# Map audit pass 46 round 06 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RouteScan.luau` and map copy `projects/hidden-gems/Server/RouteScan.luau`.
- **Function:** RouteScan.run()
- **Fault:** The fill share was checked per cell as gaps grew, so a region with a wrong floor guess still filled its first cells before the share crossed the 0.34 limit.
- **Fix:** Count all cells and gaps for the region first, then fill only when the final gap share is within FILL_SHARE_LIMIT.
- **Guard:** `local gapsAt = {}`
- **Focused test:** `test_map_pass46_round06` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
