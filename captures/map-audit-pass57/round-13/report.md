# Map audit pass 57 round 13 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Area:** ZoneSoundscape stop old zone loop
- **Fault:** Old zone beds could keep playing and delayed stops could silence a newly started zone.
- **Fix:** stop_sound sets Volume 0 and calls Stop synchronously; no delayed 0.65 s stop; stop() stops the active zone and clears activeZone.
- **Focused test:** `scripts/test/test_map_pass57_round13.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
