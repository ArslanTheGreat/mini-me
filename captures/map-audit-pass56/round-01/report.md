# Map audit pass 56 round 01 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/TravelDoors.luau and BETA pair projects/hidden-gems-beta/src/server/TravelDoors.luau (byte-identical).
- **Area:** portal config numbers
- **Fault:** Cfg.portal numbers were used raw, so a bad near, rim, floor, range, turn or hum value could reach a PointLight Range/Brightness or a Sound Volume/RollOff.
- **Fix:** Add clampNumber and PORTAL_LIMITS; clamp each Cfg.portal number to its safe range at load.
- **Focused test:** `scripts/test/test_map_pass56_round01.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/TravelDoors.luau and projects/hidden-gems-beta/src/server/TravelDoors.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
