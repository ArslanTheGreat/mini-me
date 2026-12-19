# Map audit pass 44 round 18 (TEST ONLY)

- **Fault:** The carved sign mark had yaw only while the board had yaw -12 and roll 3, so the mark was not parallel to the board face and sat about 0.013 inside it.
- **Fix:** Place the mark from the board centre with the same yaw and 3 degree roll, offset 0.09 along the board normal onto the front face.
- **Guard:** `CFrame.new(0, 2.6, 0.1) * CFrame.Angles(0, math.rad(-12), math.rad(3)) * CFrame.new(0, 0, 0.09)`
- **Focused test:** `test_map_pass44_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
