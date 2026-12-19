# Map audit pass 58 round 10 (TEST ONLY)

- **Map file:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Area:** ZoneSoundscape street fade out inside
- **Fault:** Entering the Cutting House would hard-stop the street bed instead of fading it out.
- **Fix:** Skip hard stop on street to indoor, call fade_street_out() with tween to 0 and stop on Completed only when activeZone is no longer street; no delayed task stop.
- **Focused test:** `scripts/test/test_map_pass58_round10.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `4ec71e699`.
- **Pairs:** projects/hidden-gems/src/client/ZoneSoundscape.luau (map-only, no BETA copy).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only HUD files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
