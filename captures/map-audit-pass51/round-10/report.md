# Map audit pass 51 round 10 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** part() helper
- **Fault:** The RusticLook part helper forced every prop to CanCollide=false with no solid option, so all big props could be walked through.
- **Fix:** Add a solid argument to part() and set p.CanCollide = solid and true or false; CanQuery and CanTouch stay false.
- **Focused test:** `test_map_pass51_round10` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `2889cc243`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
