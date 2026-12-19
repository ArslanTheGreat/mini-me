# Map audit pass 47 round 02 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** start()
- **Fault:** The Hollow trunk lintel left 6.0 studs over the hollow floor, under the 7.3 walk-route head clearance.
- **Fix:** Keep the same trunk lintel look and set its collision off so a walking or jumping player never bumps it.
- **Guard:** `Hollow lintel non-collide`
- **Focused test:** `test_map_pass47_round02` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
