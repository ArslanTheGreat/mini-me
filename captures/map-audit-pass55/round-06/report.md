# Map audit pass 55 round 06 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/Ride.luau (map-only).
- **Area:** drop restore path
- **Fault:** Ride.drop restored only when worn was set, so a leftover jump record, model or BETA_RideHipBase could keep a modified humanoid.
- **Fix:** Restore when worn, jump[player], a model or BETA_RideHipBase is present.
- **Focused test:** `test_map_pass55_round06` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `9d8caa054`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
