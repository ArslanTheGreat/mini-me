# Map audit pass 57 round 07 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Area:** TravelDoors sound only on accepted pass
- **Fault:** Travel needed to play the pass sound only after all guards and save succeed, not on blocked or refused passes.
- **Fix:** Play playPassSound(door.rift, isRiding(player)) after the save failure return and before attempt; busy guard stays earlier.
- **Focused test:** `scripts/test/test_map_pass57_round07.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
