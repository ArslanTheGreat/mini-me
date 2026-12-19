# Map audit pass 45 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck(4124)
- **Fault:** The deck's west handrail and centre rail post closed the whole edge where flight(4104->4121) arrives, so the player was blocked at the top of the first flight.
- **Fix:** Leave an open doorway in the west edge of deck(4124) in the deckOpen table, so the rail loop skips that edge.
- **Guard:** `["4124:22.8:786"] = { left = true, right = true },`
- **Focused test:** `test_map_pass45_round01` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
