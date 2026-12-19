# Map audit pass 44 round 02 (TEST ONLY)

- **Fault:** After pass 43 the drum was 3.2 long between posts whose inner faces are at x -1.3 and +1.3, so each end pierced 0.3 studs into a post.
- **Fix:** Shorten the drum to 2.6 so it spans exactly between the post inner faces at x -1.3 and +1.3.
- **Guard:** `Windlass drum", cf * CFrame.new(0, 3.1, 0), Vector3.new(2.6, 1.1, 1.1)`
- **Focused test:** `test_map_pass44_round02` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
