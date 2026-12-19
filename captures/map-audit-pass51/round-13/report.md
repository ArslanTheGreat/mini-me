# Map audit pass 51 round 13 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** bellPost()
- **Fault:** The town bell post was non-colliding, so the 8.4 tall post could be walked through.
- **Fix:** Pass solid=true for the bell post; arm, bell, strap and rope stay decoration.
- **Focused test:** `test_map_pass51_round13` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
