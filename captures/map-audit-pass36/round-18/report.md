# Map audit pass 36 round 18 (TEST ONLY)

- **Fault:** GradeLabel.letter accepts bad input: non-number, NaN or infinite number reaches math.floor and the letter table.
- **Fix:** Validate finite number before math.floor and LETTERS lookup, fallback I.
- **Guard:** `if type(number) ~= "number" or number ~= number or number == math.huge or number == -math.huge then`
- **Focused test:** `test_map_pass36_round18` failed first then passed (`Ran 1 test in ... OK`); commit `1142c0800`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
