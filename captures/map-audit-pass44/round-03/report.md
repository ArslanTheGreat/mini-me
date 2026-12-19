# Map audit pass 44 round 03 (TEST ONLY)

- **Fault:** After pass 43 the rope ran from y 1.1 to 3.3 through the drum centre instead of hanging from the drum underside at 2.55.
- **Fix:** Set the rope centre to 1.875 and height to 1.35 so it spans bucket top 1.2 to drum underside 2.55.
- **Guard:** `Windlass rope", cf * CFrame.new(0, 1.875, 0), Vector3.new(0.2, 1.35, 0.2)`
- **Focused test:** `test_map_pass44_round03` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
