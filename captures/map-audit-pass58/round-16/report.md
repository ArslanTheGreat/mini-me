# Map audit pass 58 round 16 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/server/Wildlife.luau (map-only, no BETA copy).
- **Area:** Wildlife one cue at a time
- **Fault:** Timed cue could restart a playing cue and idle-zone sound was not stopped.
- **Fix:** Check not state.sound.IsPlaying before timed Play; stop the sound and refresh cueAt whenever the player leaves range.
- **Focused test:** `scripts/test/test_map_pass58_round16.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/server/Wildlife.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
