# Map audit pass 42 round 01 (TEST ONLY)

- **Fault:** Old crown, shrub, flower, ivy and cloud balls past the group cap broke out of the loop and stayed visible as default balls.
- **Fix:** Hide every old ball; build the replacement only for the first cap items and still set Transparency, CastShadow and HG_HidBy on the rest.
- **Guard:** `if i <= g.cap then`
- **Focused test:** `test_map_pass42_round01` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
