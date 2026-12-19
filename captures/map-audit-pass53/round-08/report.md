# Map audit pass 53 round 08 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Area:** ClaimControl allowlist
- **Fault:** ClaimControl hooks always acted for Players:GetPlayers()[1], so a normal first player could be claimed or simulated for.
- **Fix:** Add controlPlayer() that returns only a Config.devAllow player; all four action hooks use it; hook rate limits stay for round 9.
- **Focused test:** `test_map_pass53_round08` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `09f343d7e`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
