# Map audit pass 41 round 18 (TEST ONLY)

- **Fault:** Clutter climb rope coils stood on edge because the cylinder was not rotated, and the 0.16 spacing left 0.02 gaps between 0.14 thick coils.
- **Fix:** Rotated each coil flat around Z and stacked centres at 0.07 + (i - 1) * 0.14 so the first coil sits on the ground and each next coil touches.
- **Guard:** `CFrame.new(0, 0.07 + (i - 1) * 0.14, 0) * CFrame.Angles(0, 0, math.rad(90))`
- **Focused test:** `test_map_pass41_round18` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
