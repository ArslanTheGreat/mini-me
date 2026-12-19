# Map audit pass 57 round 09 (TEST ONLY)

- **Map file:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Area:** TravelDoors no sound on unopened door
- **Fault:** The sound must not fire from build/start or on a door with no enabled prompt or missing sound slot.
- **Fix:** No playPassSound in buildDoor or Doors.start; playPassSound returns false for a bad rift or missing Sound; prompt.Enabled gates the door.
- **Focused test:** `scripts/test/test_map_pass57_round09.py` failed first then passed (`Ran 20 tests in 0.002s OK`); fix/tests commit `78ae80b5c`.
- **Pairs:** projects/hidden-gems-beta/src/server/TravelDoors.luau and projects/hidden-gems/Server/TravelDoors.luau (byte-identical).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
