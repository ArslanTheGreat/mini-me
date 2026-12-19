# Map audit pass 40 round 18 (TEST ONLY)

- **Fault:** GemkinGuidebook rows: non-table GemkinPools.rows reaches ipairs at load.
- **Fix:** Use an empty list when GemkinPools.rows is not a table before the row loop.
- **Guard:** `local rows = if type(GemkinPools.rows) == "table" then GemkinPools.rows else {}
for _, row in ipairs(rows) do`
- **Focused test:** `test_map_pass40_round18` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
