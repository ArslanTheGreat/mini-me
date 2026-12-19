# Map audit pass 54 round 03 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/Hoverboard.luau and projects/hidden-gems/Server/Hoverboard.luau (byte-identical pair).
- **Area:** stale character
- **Fault:** Hoverboard.equip returned already riding on a stale record after a character swap instead of dropping the old board.
- **Fix:** Store character = c on the ride record; if the existing record has another character, dropBoard(player) before mounting again.
- **Focused test:** `test_map_pass54_round03` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** BETA and map Hoverboard.luau are byte-identical (`cmp` OK). Ride.luau and RideClient.luau are map-only files with no BETA copy.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
