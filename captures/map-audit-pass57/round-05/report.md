# Map audit pass 57 round 05 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Area:** TravelDoors PassSound slot
- **Fault:** No reusable PassSound slot existed on the door rift.
- **Fix:** Create or adopt one PassSound Sound on the rift with Looped false, PlayOnRemove false, volume and rollOff; retire legacy slots.
- **Focused test:** `scripts/test/test_map_pass57_round05.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
