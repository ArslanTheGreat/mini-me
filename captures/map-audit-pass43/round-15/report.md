# Map audit pass 43 round 15 (TEST ONLY)

- **Fault:** The windlass drum was rotated 90 degrees around Z with Size 1.1 x 3.2 x 1.1, so its cylinder axis stood vertical instead of running along X between the posts.
- **Fix:** Leave the drum unrotated with Size 3.2 x 1.1 x 1.1 so it spans between the posts at x -1.6 and +1.6 on a horizontal X axle.
- **Guard:** `part("Windlass drum", cf * CFrame.new(0, 3.1, 0), Vector3.new(3.2, 1.1, 1.1)`
- **Focused test:** `test_map_pass43_round15` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
