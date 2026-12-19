# Map audit pass 48 round 13 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Function:** cut()
- **Fault:** Two overlapping cut flows could start for one player while the first was saving.
- **Fix:** Add a per-player cutting busy guard and clear it from one done helper on every return path.
- **Focused test:** `test_map_pass48_round13` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `6676e5a9d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
