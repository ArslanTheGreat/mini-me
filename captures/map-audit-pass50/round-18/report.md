# Map audit pass 50 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** build() Climb mark
- **Fault:** The climb mark ring copied a world CFrame with the mark tilt, so it could slide off the tilted mark.
- **Fix:** Attach the ring in the mark own CFrame with markCF.
- **Focused test:** `test_map_pass50_round18` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `78ae71b29`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
