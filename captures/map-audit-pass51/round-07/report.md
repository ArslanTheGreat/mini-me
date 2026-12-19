# Map audit pass 51 round 07 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticShapes.luau` and map copy `projects/hidden-gems/Server/RusticShapes.luau`.
- **Function:** Shapes.start() hidden shape balls
- **Fault:** Hidden old crown, shrub, flower, ivy and cloud balls kept CanCollide=true, leaving invisible colliders after the look was replaced.
- **Fix:** Set d.CanCollide=false on every hidden old ball.
- **Focused test:** `test_map_pass51_round07` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
