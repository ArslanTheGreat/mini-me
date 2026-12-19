# Map audit pass 43 round 11 (TEST ONLY)

- **Fault:** addSlot multiplied its side argument by 1.5 again, so the callers passing -1.5 put every shelf slot at x -2.25 instead of the shelf socket at x -1.5.
- **Fix:** Use the side argument directly as the socket X offset.
- **Guard:** `plot.shelfAt + Vector3.new(side, 1.025 + (tier - 1) * 1.5, 0)`
- **Focused test:** `test_map_pass43_round11` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
