# Map audit pass 41 round 16 (TEST ONLY)

- **Fault:** Clutter hand cart wheels were rotated to lie flat and floated 0.47 studs above the ground in a line down the cart centre.
- **Fix:** Rotated the wheel cylinders 90 degrees around Y for upright wheels, moved them to x = -0.55, z = ±0.9 at y = 0.55 so both wheels touch the ground at the cart sides.
- **Guard:** `cyl("Cart wheel", cf * CFrame.new(-0.55, 0.55, oz * 0.9) * CFrame.Angles(0, math.rad(90), 0)`
- **Focused test:** `test_map_pass41_round16` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
