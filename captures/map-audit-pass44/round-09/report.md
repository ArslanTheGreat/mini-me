# Map audit pass 44 round 09 (TEST ONLY)

- **Fault:** Crates i=1 and i=3 shared the same x -0.7 and z -0.4, so the third crate completely overlapped the first; the 1.4 row spacing also left a 0.10 gap above 1.3 tall crates.
- **Fix:** Lay crates on a 2 column grid with column ((i - 1) % 2), row 1.3, and z alternating by column, so no two crates share a cell and stacked rows touch.
- **Guard:** `local off = CFrame.new(((i - 1) % 2) * 1.5 - 0.7, math.floor((i - 1) / 2) * 1.3, ((i - 1) % 2) * 0.3 - 0.15)`
- **Focused test:** `test_map_pass44_round09` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
