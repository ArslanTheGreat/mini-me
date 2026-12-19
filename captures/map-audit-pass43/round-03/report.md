# Map audit pass 43 round 03 (TEST ONLY)

- **Fault:** The trunk hollow stop sat at z 776 on the back trunk wall and 0.2 studs above the hollow floor top at 33.6, not inside the hollow.
- **Fix:** Move the dora stop to the hollow centre z 779 and floor top y 33.6.
- **Guard:** `pos = Vector3.new(4160, 33.6, 779)`
- **Focused test:** `test_map_pass43_round03` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
