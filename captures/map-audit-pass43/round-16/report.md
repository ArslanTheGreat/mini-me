# Map audit pass 43 round 16 (TEST ONLY)

- **Fault:** The windlass bucket was centred at y 1.0 with height 1.2, so its bottom at 0.4 floated above the ground.
- **Fix:** Lower the bucket centre to y 0.6 so its bottom rests on the ground at y 0 and its top at 1.2 still meets the rope bottom at 1.1.
- **Guard:** `part("Windlass bucket", cf * CFrame.new(0, 0.6, 0), Vector3.new(1.1, 1.2, 1.1)`
- **Focused test:** `test_map_pass43_round16` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
