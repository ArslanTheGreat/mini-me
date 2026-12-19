# Map audit pass 44 round 10 (TEST ONLY)

- **Fault:** The crate band ignored the crate yaw, so yawed crate corners poked outside the square band.
- **Fix:** Compute one yaw frame per crate and apply it to both the crate and its band.
- **Guard:** `bx("Clutter band", cf * off * yaw * CFrame.new(0, 0.4, 0)`
- **Focused test:** `test_map_pass44_round10` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
