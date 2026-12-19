# Map audit pass 57 round 06 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Area:** TravelDoors ride vs walk cue
- **Fault:** isRiding and playPassSound did not exist, so ride and walk passes had no cue selection.
- **Fix:** isRiding reads HG_Ride on player or character; playPassSound picks rideId/rideSpeed for ride and walkId/walkSpeed for walk, stops and rewinds the one slot and plays once.
- **Focused test:** `scripts/test/test_map_pass57_round06.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
