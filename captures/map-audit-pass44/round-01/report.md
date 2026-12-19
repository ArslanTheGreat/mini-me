# Map audit pass 44 round 01 (TEST ONLY)

- **Fault:** After pass 43 the hoist rope ended 0.12 studs below the arm underside at x 6.2, leaving a visible gap at the top of the rope.
- **Fix:** Lengthen the rope to 0.78 and centre y 7.64 so its bottom at 7.25 meets the hook top and its top at 8.03 enters the arm underside.
- **Guard:** `Vector3.new(0.12, 0.78, 0.12), hoistAt + Vector3.new(6.2, 7.64, 0)`
- **Focused test:** `test_map_pass44_round01` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
