# Map audit pass 44 round 20 (TEST ONLY)

- **Fault:** With the call passing y = streetY + 4, posts centred at y + 2.4 and 7.2 tall had bottoms 2.8 studs above the street.
- **Fix:** Centre the posts at y + 1.0 with height 10 so their bottoms sit at y - 4 = streetY and their tops at y + 6 still reach the string.
- **Guard:** `part("String post", CFrame.new(x1, y + 1.0, z), Vector3.new(0.4, 10, 0.4)`
- **Focused test:** `test_map_pass44_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
