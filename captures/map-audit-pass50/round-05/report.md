# Map audit pass 50 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** buildPlot() Sign post
- **Fault:** The claim sign post was queryable inside the claim prompt radius and could block a prompt line-of-sight ray.
- **Fix:** Make the claim sign post non-queryable.
- **Focused test:** `test_map_pass50_round05` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `78ae71b29`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
