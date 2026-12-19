# Map audit pass 58 round 13 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/server/Wildlife.luau (map-only, no BETA copy).
- **Area:** Wildlife silent outside zone
- **Fault:** Wildlife could Play a timed cue or startle when no player was in its zone.
- **Fix:** Compute inZone = distance <= state.range; when not inZone reset cueAt, Stop a playing cue, and never Play.
- **Focused test:** `scripts/test/test_map_pass58_round13.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/server/Wildlife.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
