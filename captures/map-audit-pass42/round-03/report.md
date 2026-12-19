# Map audit pass 42 round 03 (TEST ONLY)

- **Fault:** Shrub plates on the two levels were 0.05 studs apart because the levels were offset by 0.4 and the plates are 0.35 thick.
- **Fix:** Set the second level offset to 0.35 so the two plate levels touch.
- **Guard:** `pos.Y - size.Y * 0.2 + (i % 2) * 0.35`
- **Focused test:** `test_map_pass42_round03` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
