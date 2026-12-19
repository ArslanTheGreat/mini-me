# Map audit pass 57 round 18 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/DayCycle.luau and projects/hidden-gems/Server/DayCycle.luau (byte-identical).
- **Area:** DayCycle no replay on rejoin or start
- **Fault:** A phase sound could replay on first apply, start or rejoin into an already changed phase.
- **Fix:** announcePhase seeds lastPhase silently and sets HG_DayPhase on first apply, returns false for the same phase, and stop clears lastPhase for a silent next start.
- **Focused test:** `scripts/test/test_map_pass57_round18.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/DayCycle.luau and projects/hidden-gems/Server/DayCycle.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
