# Map audit pass 56 round 07 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/AreaLight.luau and BETA pair projects/hidden-gems-beta/src/server/AreaLight.luau (byte-identical).
- **Area:** AreaLight SpotLight bounds
- **Fault:** spot accepted negative or huge Brightness and Range and an Angle outside 0-180.
- **Fix:** Return nil when brightness is outside 0-20 or range is outside 0-200, and clamp angle to 0-180.
- **Focused test:** `scripts/test/test_map_pass56_round07.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/AreaLight.luau and projects/hidden-gems-beta/src/server/AreaLight.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
