# Map audit pass 53 round 15 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Area:** sign read cooldown
- **Fault:** The carved sign read prompt had no per-player cooldown, so repeated presses spammed toast and sign state.
- **Fix:** Add a 0.5 s per-player signReadAt cooldown in the SignPrompt handler.
- **Focused test:** `test_map_pass53_round15` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `09f343d7e`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
