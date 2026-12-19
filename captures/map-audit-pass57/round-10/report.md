# Map audit pass 57 round 10 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Area:** ZoneSoundscape zone beds and order
- **Fault:** ZoneSoundscape had no zone bed table and no stop of the old zone before the new zone started.
- **Fix:** Add ZONE_BEDS for cinder and abyss; refresh calls stop_zone(activeZone) before start_zone(zone) on a zone change.
- **Focused test:** `scripts/test/test_map_pass57_round10.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
