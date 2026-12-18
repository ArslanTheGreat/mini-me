# Map audit pass 37 round 16 (TEST ONLY)

- **Fault:** Save.load: non-Player or non-Instance player reaches Parent, session table and UserId.
- **Fix:** Return blank profile for bad player before session lookup and key build.
- **Guard:** `if typeof(player) ~= "Instance" or not player:IsA("Player") then`
- **Focused test:** `test_map_pass37_round16` failed first then passed (`Ran 1 test ... OK`); commit `1140324d8`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
