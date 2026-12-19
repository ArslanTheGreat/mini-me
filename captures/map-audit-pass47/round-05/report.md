# Map audit pass 47 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck()
- **Fault:** Great Tree deck 4124 left and right openings removed the whole edge rail, leaving open drops beside the 3.2 flight lane and the 2.6 bridge lane.
- **Fix:** Record the lane widths in deckOpen and add clear 10-tall edge guards on the sides of each lane, leaving the mouths clear.
- **Guard:** `Route edge guard`
- **Focused test:** `test_map_pass47_round05` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
