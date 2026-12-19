# Map audit pass 43 round 10 (TEST ONLY)

- **Fault:** The Collect pad at x 4.2 was 4 wide, so it overlapped the 8 wide Claim pad ending at x 4 by 1.8 studs at the same height.
- **Fix:** Move the Collect pad to x 6.0 so its inner edge meets the Claim pad edge at x 4 with no overlap.
- **Guard:** `base + Vector3.new(6.0, 0.5, -half - 3)`
- **Focused test:** `test_map_pass43_round10` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
