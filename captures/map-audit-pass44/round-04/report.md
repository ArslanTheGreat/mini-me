# Map audit pass 44 round 04 (TEST ONLY)

- **Fault:** The pass 42 crank at x 1.72 sat inside the right post (x 1.3 to 1.9) and was buried in it.
- **Fix:** Move the crank to x 2.0 outside the post outer face at 1.9 so the crank bar touches the post and stays visible.
- **Guard:** `Windlass crank", cf * CFrame.new(2.0, 3.1, 0), Vector3.new(0.22, 0.22, 1.4)`
- **Focused test:** `test_map_pass44_round04` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
