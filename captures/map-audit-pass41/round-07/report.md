# Map audit pass 41 round 07 (TEST ONLY)

- **Fault:** RusticLook candle shrine floated 0.3 studs above the ground: back bottom at +0.3 and shelf bottom at +0.77.
- **Fix:** Lowered the shrine back to y 1.4, shelf to 0.13, candles to 0.61, flames to 1.04 and cloth to 2.5 so the shelf rests on the ground and the back starts at ground.
- **Guard:** `part("Shrine shelf", cf * CFrame.new(0, 0.13, 0.3), Vector3.new(2.6, 0.26, 1.2)`
- **Focused test:** `test_map_pass41_round7` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
