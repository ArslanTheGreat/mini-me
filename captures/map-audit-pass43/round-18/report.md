# Map audit pass 43 round 18 (TEST ONLY)

- **Fault:** The regular cart wheels were rotated around X with Size 2.2 x 0.3 x 2.2, so they were thin rods floating 0.95 studs above the ground.
- **Fix:** Rotate the wheels a quarter turn around Y with Size 0.3 x 2.2 x 2.2 so they stand upright on their tread at y 0.
- **Guard:** `CFrame.new(1.9, 1.1, side * 1.7) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(0.3, 2.2, 2.2)`
- **Focused test:** `test_map_pass43_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
