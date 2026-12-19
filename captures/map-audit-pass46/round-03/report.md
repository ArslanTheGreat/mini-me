# Map audit pass 46 round 03 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and map copy `projects/hidden-gems/Server/RusticFinish.luau`.
- **Function:** Finish.climb()
- **Fault:** Roof posts used the roof width w = deck.X + 1.4 and dp = deck.Z + 1.4, so every post stood 0.3 studs outside the deck edge over open air.
- **Fix:** Place roof posts at d.Size.X / 2 - 0.4 and d.Size.Z / 2 - 0.4 so they stand on the deck corners.
- **Guard:** `d.Size.X / 2 - 0.4`
- **Focused test:** `test_map_pass46_round03` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
