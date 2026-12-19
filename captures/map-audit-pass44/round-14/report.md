# Map audit pass 44 round 14 (TEST ONLY)

- **Fault:** The pulley wheel was rotated around Z, so its cylinder axis stood vertical and the wheel lay flat 0.06 below the arm.
- **Fix:** Rotate the wheel around Y so its axle runs along Z, and place it at y 2.67 so its top at 2.92 touches the arm underside.
- **Guard:** `Pulley wheel", cf * CFrame.new(0.6, 2.67, 0) * CFrame.Angles(0, math.rad(90), 0)`
- **Focused test:** `test_map_pass44_round14` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
