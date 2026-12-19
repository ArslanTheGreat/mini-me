# Map audit pass 41 round 17 (TEST ONLY)

- **Fault:** Clutter bucket left the cylinder on its side and the handle sat 0.1 above the bucket top.
- **Fix:** Rotated the bucket upright around Z at y = 0.35, and lowered the handle to y = 0.71 on the rim.
- **Guard:** `cyl("Bucket", cf * CFrame.new(0, 0.35, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.4, 0.7`
- **Focused test:** `test_map_pass41_round17` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
