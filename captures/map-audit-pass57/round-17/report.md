# Map audit pass 57 round 17 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/DayCycle.luau and projects/hidden-gems/Server/DayCycle.luau (byte-identical).
- **Area:** DayCycle play once per phase change
- **Fault:** Phase change sound did not exist.
- **Fix:** playPhaseSound sets cue and speed, stops if playing, rewinds TimePosition 0, calls Play once, increments phasePlays and publishes HG_DayPhasePlays; apply calls announcePhase(p.hour, true).
- **Focused test:** `scripts/test/test_map_pass57_round17.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/DayCycle.luau and projects/hidden-gems/Server/DayCycle.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
