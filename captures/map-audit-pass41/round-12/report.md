# Map audit pass 41 round 12 (TEST ONLY)

- **Fault:** RusticForms tree root flares were buried 0.6 studs below the ground because the tree root sits at floorY - 0.6 and the flare local y was 0.25.
- **Fix:** Raised the root flare local y to 0.55 so the flare spans the ground surface instead of sitting fully under it.
- **Guard:** `r * CFrame.new(1.2 * scale, 0.55, 0) * CFrame.Angles(0, 0, math.rad(24))`
- **Focused test:** `test_map_pass41_round12` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
