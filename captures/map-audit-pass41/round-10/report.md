# Map audit pass 41 round 10 (TEST ONLY)

- **Fault:** RusticForms roof ridge skipped roofs longer than 6 studs in Z because it required Size.X > 6.
- **Fix:** Accept a roof when Size.X > 6 or Size.Z > 6; the existing long-axis choice then makes a Z-long ridge.
- **Guard:** `if string.find(n, "roof") and d.Size.Y < 2 and (d.Size.X > 6 or d.Size.Z > 6) then`
- **Focused test:** `test_map_pass41_round10` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
