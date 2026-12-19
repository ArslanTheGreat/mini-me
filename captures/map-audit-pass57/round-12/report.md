# Map audit pass 57 round 12 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Area:** ZoneSoundscape no loop stacking
- **Fault:** Repeated refresh checks must reuse the existing bed Sound and not create or Play a second loop.
- **Fix:** ensure_bed returns the existing Sound; start_zone checks not sound.IsPlaying before one Play.
- **Focused test:** `scripts/test/test_map_pass57_round12.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only module, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
