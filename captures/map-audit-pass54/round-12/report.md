# Map audit pass 54 round 12 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/Ride.luau (map-only).
- **Area:** toggle ownership order
- **Fault:** Ride.toggle dropped the current ride before checking ownership, so an unowned id left the rider dismounted.
- **Fix:** Check profile inventory ownership before Ride.drop(player) and Ride.mount(player, id).
- **Focused test:** `test_map_pass54_round12` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
