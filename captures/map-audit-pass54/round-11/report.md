# Map audit pass 54 round 11 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/Ride.luau (map-only).
- **Area:** CharacterAdded cleanup
- **Fault:** CharacterAdded cleared the ride tables without calling Ride.drop, missing the board destroy, restore and attributes, and existing players were not watched.
- **Fix:** Add watchPlayer(player), connect it for all current and new players, and call Ride.drop(player) plus clear lastAsk on CharacterAdded.
- **Focused test:** `test_map_pass54_round11` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `623be67c2`.
- **Pairs:** Map-only module; no BETA copy exists. Hoverboard.luau pair stays byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
