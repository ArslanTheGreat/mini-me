# Map audit pass 43 round 14 (TEST ONLY)

- **Fault:** The four bench legs were 1.8 tall centred at y 0.9, so they ran through the bench and poked 0.15 studs above the bench top at 1.65.
- **Fix:** Make each leg 1.15 tall centred at y 0.575 so it stands on the ground and stops at the bench underside at 1.15.
- **Guard:** `CFrame.new(sx * 2.0, 0.575, sz * 1.1), Vector3.new(0.4, 1.15, 0.4)`
- **Focused test:** `test_map_pass43_round14` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
