# Map audit pass 44 round 16 (TEST ONLY)

- **Fault:** The shrine candle cylinder was not rotated, so it lay along X and floated 0.04 above the base top at 0.4.
- **Fix:** Rotate the candle upright around Z and centre it at y 0.525 so its bottom rests on the base top at 0.4.
- **Guard:** `Shrine candle", cf * CFrame.new(0.4, 0.525, 0.1) * CFrame.Angles(0, 0, math.rad(90))`
- **Focused test:** `test_map_pass44_round16` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
