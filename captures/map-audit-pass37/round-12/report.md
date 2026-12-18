# Map audit pass 37 round 12 (TEST ONLY)

- **Fault:** Chibi.measure: non-number, NaN, infinite or non-positive scale reaches size math.
- **Fix:** Use scale 1 unless scale is a finite positive number.
- **Guard:** `local s = if type(scale) == "number" and scale == scale and math.abs(scale) ~= math.huge and scale > 0 then scale else 1`
- **Focused test:** `test_map_pass37_round12` failed first then passed (`Ran 1 test ... OK`); commit `1140324d8`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
