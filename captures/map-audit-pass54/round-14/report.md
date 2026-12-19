# Map audit pass 54 round 14 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/Ride.luau (map-only).
- **Area:** PlayerRemoving cleanup
- **Fault:** PlayerRemoving cleared ride tables without Ride.drop or hold cleanup, so a leaving rider could leave the board and attributes behind.
- **Fix:** Call Ride.drop(player) first and also clear hold[player] beside worn, models, coast, lastAsk and jump.
- **Focused test:** `test_map_pass54_round14` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
