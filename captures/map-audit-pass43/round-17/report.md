# Map audit pass 43 round 17 (TEST ONLY)

- **Fault:** The ladder rungs were rotated around X with Size 0.14 x 1 x 0.14, so each rung was a 1 stud coin face instead of a bar spanning the rails at z 0 and z 1.
- **Fix:** Rotate each rung a quarter turn around Y with Size 1 x 0.14 x 0.14 so it runs along Z from rail to rail.
- **Guard:** `CFrame.new(-2.9, i, 0.5) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(1, 0.14, 0.14)`
- **Focused test:** `test_map_pass43_round17` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
