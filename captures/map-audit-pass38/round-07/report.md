# Map audit pass 38 round 07 (TEST ONLY)

- **Fault:** Chibi.animate seed: non-number, NaN or infinite seed reaches phase math.
- **Fix:** Use seed 0 unless seed is a finite number.
- **Guard:** `local seedValue = if type(seed) == "number" and seed == seed and math.abs(seed) ~= math.huge then seed else 0`
- **Focused test:** `test_map_pass38_round7` failed first then passed (`Ran 1 test ... OK`); commit `588d2f3ec`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
