# Map audit pass 51 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** part() walk surfaces
- **Fault:** GreatTreeRoute set CanQuery=false on every solid deck, step, landing and bridge, so camera and interaction rays ignored the walk surfaces.
- **Fix:** Set p.CanQuery = collide and true or false; invisible edge guards still reset CanQuery=false right after they are made.
- **Focused test:** `test_map_pass51_round20` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
