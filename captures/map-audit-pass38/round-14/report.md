# Map audit pass 38 round 14 (TEST ONLY)

- **Fault:** wordFor: non-number or NaN share reaches comparisons.
- **Fix:** Return exceptional for non-number, NaN or infinite share.
- **Guard:** `if type(share) ~= "number" or share ~= share or math.abs(share) == math.huge then`
- **Focused test:** `test_map_pass38_round14` failed first then passed (`Ran 1 test ... OK`); commit `588d2f3ec`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
