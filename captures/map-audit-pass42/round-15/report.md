# Map audit pass 42 round 15 (TEST ONLY)

- **Fault:** The look rope coil was centred at y 0.35 with height 0.6, so the bottom of the coil floated 0.05 studs above the ground.
- **Fix:** Lower the coil centre to y 0.3 so it rests on the ground.
- **Guard:** `part("Rope coil", cf * CFrame.new(0, 0.3, 0), Vector3.new(1.6, 0.6, 1.6)`
- **Focused test:** `test_map_pass42_round15` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
