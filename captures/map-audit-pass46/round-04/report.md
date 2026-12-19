# Map audit pass 46 round 04 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and map copy `projects/hidden-gems/Server/RusticFinish.luau`.
- **Function:** Finish.climb()
- **Fault:** Rail return corners were centred 0.3 studs inside the edge with a 0.9 length, so each one projected 0.15 studs past the deck edge over open air.
- **Fix:** Centre rail returns 0.45 studs inside the edge so the 0.9 rail ends flush at the deck edge.
- **Guard:** `x - sx * 0.45`
- **Focused test:** `test_map_pass46_round04` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
