# Map audit pass 47 round 07 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck()
- **Fault:** Great Tree bough deck left opening left open drops beside the 3.2 flight lane and its back edge needed a 7-wide hollow lane.
- **Fix:** Record left 3.2 and back 7 in deckOpen and guard the rest of both edges.
- **Guard:** `Route edge guard`
- **Focused test:** `test_map_pass47_round07` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
