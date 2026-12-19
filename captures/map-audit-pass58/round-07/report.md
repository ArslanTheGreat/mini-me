# Map audit pass 58 round 07 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape indoor quieter than street
- **Fault:** No street/indoor mix levels existed.
- **Fix:** Add STREET_VOLUME 0.2 and INDOOR_VOLUME 0.06 and surface_volume(zone) so indoor is strictly quieter than street.
- **Focused test:** `scripts/test/test_map_pass58_round07.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
