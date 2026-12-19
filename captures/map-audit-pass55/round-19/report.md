# Map audit pass 55 round 19 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/Hoverboard.luau and projects/hidden-gems/Server/Hoverboard.luau (byte-identical pair).
- **Area:** unequip finite restore
- **Fault:** Hoverboard.unequip restored raw saved walk and jump values before dropBoard, so a corrupt record wrote non-finite values first.
- **Fix:** Use finitePositive for r.base, Config.walkSpeed and r.jumpPower in unequip. BETA and map copies stay byte-identical.
- **Focused test:** `test_map_pass55_round19` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `9d8caa054`.
- **Pairs:** BETA and map Hoverboard.luau are byte-identical (`cmp` OK). Ride.luau and RideClient.luau are map-only files with no BETA copy.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
