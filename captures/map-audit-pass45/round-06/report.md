# Map audit pass 45 round 06 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck
- **Fault:** The deck rail loop built a handrail and 3.6 tall rail post on every one of the four edges with no opening support, so every climb connection was walled off.
- **Fix:** Gate each edge rail and post on a deckOpen lookup keyed by the deck position, so only edges with no connection get rails.
- **Guard:** `local gap = deckOpen[string.format("%g:%g:%g", cx, cy, cz)]`
- **Focused test:** `test_map_pass45_round06` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
