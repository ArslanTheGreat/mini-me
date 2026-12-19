# Map audit pass 51 round 06 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticForms.luau` and map copy `projects/hidden-gems/Server/RusticForms.luau`.
- **Function:** Forms.rocks() hidden old sphere
- **Fault:** Hidden old geology spheres kept CanCollide, CanQuery and CanTouch on inside the new rock slabs, leaving an invisible collider.
- **Fix:** Set d.CanCollide=false, d.CanQuery=false and d.CanTouch=false when the old sphere is hidden.
- **Focused test:** `test_map_pass51_round06` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
