# Map audit pass 45 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck(4160, 40.2, 762)
- **Fault:** The lookout deck's +Z handrail and rail post blocked the top stair where stairZ arrives at the deck edge z 765.5.
- **Fix:** Open the +Z (front) edge of the lookout deck in deckOpen so the stair mouth has 6 studs of clear deck.
- **Guard:** `["4160:40.2:762"] = { front = true },`
- **Focused test:** `test_map_pass45_round05` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
