# Map audit pass 48 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** setPendingText()/collect()
- **Fault:** Pending between 0.5 and 0.99 Shards enabled "Collect 0" and paid 0.
- **Fix:** Require a whole Shard (floor(pending) >= 1) to enable, show and pay a collect.
- **Focused test:** `test_map_pass48_round05` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `6676e5a9d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
