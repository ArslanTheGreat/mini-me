# Map audit pass 42 round 17 (TEST ONLY)

- **Fault:** The broom head was centred at y 0.1 with height 0.6, so the head sank 0.2 studs under the ground and the ground seating lifted the stick off the ground.
- **Fix:** Raise the broom head to y 0.25 so the head bottom matches the slanted stick bottom at the ground.
- **Guard:** `bx("Broom head", cf * CFrame.new(0.15, 0.25, 0)`
- **Focused test:** `test_map_pass42_round17` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
