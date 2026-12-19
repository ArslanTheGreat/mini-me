# Map audit pass 54 round 06 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/Ride.luau (map-only).
- **Area:** mount drops old ride
- **Fault:** Ride.mount overwrote an existing ride record without dropping the old board and weld, leaving an orphan model.
- **Fix:** Guard the player and ride id, and call Ride.drop(player) before setting worn[player] when a ride is already worn.
- **Focused test:** `test_map_pass54_round06` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
