# Map audit pass 42 round 10 (TEST ONLY)

- **Fault:** A bridge span shorter than 1.1 studs got floor(span / 1.1) = 0 planks and no walking surface.
- **Fix:** Use math.max(1, math.floor(span / 1.1)) so every bridge builds at least one plank.
- **Guard:** `local planks = math.max(1, math.floor(span / 1.1))`
- **Focused test:** `test_map_pass42_round10` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
