# Map audit pass 43 round 06 (TEST ONLY)

- **Fault:** Every fence brace used Size.X * 0.9 and a Z tilt only, so a fence panel running along Z got a short stub across its thin side instead of a diagonal along its length.
- **Fix:** Choose the long axis, use Size.Z * 0.9 on Z-long panels, and add a 90 degree yaw before the 28 degree tilt.
- **Guard:** `local braceLength = (if alongZ then d.Size.Z else d.Size.X) * 0.9`
- **Focused test:** `test_map_pass43_round06` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
