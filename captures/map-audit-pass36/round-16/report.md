# Map audit pass 36 round 16 (TEST ONLY)

- **Fault:** GemkinGuidebook.priceOf accepts bad input: NaN or non-number floor reaches the floors table index.
- **Fix:** Validate finite number floor before indexing Guidebook.floors.
- **Guard:** `if type(floor) ~= "number" or floor ~= floor or floor == math.huge or floor == -math.huge then`
- **Focused test:** `test_map_pass36_round16` failed first then passed (`Ran 1 test in ... OK`); commit `1142c0800`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
