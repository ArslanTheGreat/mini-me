# Map audit pass 53 round 02 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Area:** CuttingControl rate limit
- **Fault:** CuttingControl probes had no rate limit, so repeated calls could spam saves and currency grants.
- **Fix:** Add a 0.25 s PROBE_COOLDOWN per player and answer "too fast" while it is active.
- **Focused test:** `test_map_pass53_round02` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `09f343d7e`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
