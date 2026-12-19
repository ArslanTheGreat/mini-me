# Map audit pass 47 round 09 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck()
- **Fault:** Great Tree closed deck edges had only a 3.6 handrail that a player could jump.
- **Fix:** Add a clear collidable 10-tall Route edge guard on every closed deck edge, keeping the visible handrail and post look.
- **Guard:** `Route edge guard`
- **Focused test:** `test_map_pass47_round09` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
