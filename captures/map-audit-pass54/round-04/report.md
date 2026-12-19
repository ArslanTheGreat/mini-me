# Map audit pass 54 round 04 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/Hoverboard.luau and projects/hidden-gems/Server/Hoverboard.luau (byte-identical pair).
- **Area:** Died cleanup
- **Fault:** Hoverboard.equip did not connect Humanoid.Died, so a rider who died stayed on the board until respawn.
- **Fix:** Connect hum.Died to dropBoard(player) only when the record still matches that character, and save diedConn.
- **Focused test:** `test_map_pass54_round04` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** BETA and map Hoverboard.luau are byte-identical (`cmp` OK). Ride.luau and RideClient.luau are map-only files with no BETA copy.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
