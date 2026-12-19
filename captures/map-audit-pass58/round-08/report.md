# Map audit pass 58 round 08 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape Cutting House bench detection
- **Fault:** No indoor area check used the built Cutting House bench.
- **Fix:** Add INDOOR_RADIUS 12, bench_position() reading HG_CuttingHouse Cutting bench, and inside_bench(point) with finite distance check.
- **Focused test:** `scripts/test/test_map_pass58_round08.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
