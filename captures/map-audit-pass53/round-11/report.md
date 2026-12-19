# Map audit pass 53 round 11 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Area:** Collect prompt cooldown
- **Fault:** The Collect prompt called Claim.collect with no player type guard and no per-player click cooldown.
- **Fix:** Validate a real Player and add a 0.3 s per-player cooldown before Claim.collect.
- **Focused test:** `test_map_pass53_round11` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `09f343d7e`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
