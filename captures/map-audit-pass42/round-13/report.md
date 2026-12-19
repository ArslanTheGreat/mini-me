# Map audit pass 42 round 13 (TEST ONLY)

- **Fault:** The windlass crank bar sat at x 1.9 while the drum end is at x 1.6, leaving the crank floating 0.19 studs off the drum.
- **Fix:** Move the crank to x 1.72 so its hub meets the drum end.
- **Guard:** `part("Windlass crank", cf * CFrame.new(1.72, 3.1, 0)`
- **Focused test:** `test_map_pass42_round13` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
