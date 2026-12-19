# Map audit pass 44 round 15 (TEST ONLY)

- **Fault:** The pulley rope ran from y 1.0 to 2.8 through the wheel centre and ended inside the basket instead of spanning the rims.
- **Fix:** Set the rope centre to 1.81 and height to 1.22 so it spans the wheel bottom at 2.42 to the basket rim top at 1.20.
- **Guard:** `Pulley rope", cf * CFrame.new(0.6, 1.81, 0), Vector3.new(0.05, 1.22, 0.05)`
- **Focused test:** `test_map_pass44_round15` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
