# Map audit pass 58 round 19 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape no duplicate bed on respawn
- **Fault:** A respawn refresh could create a second bed or stop and restart the active one.
- **Fix:** Same-zone refresh skips stop/start; refresh creates no Sound, destroys nothing and calls Play nowhere; start_zone reuses one Sound and checks IsPlaying; a 0.2 s Heartbeat refresh tracks position.
- **Focused test:** `scripts/test/test_map_pass58_round19.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
