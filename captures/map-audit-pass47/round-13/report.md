# Map audit pass 47 round 13 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** safeCfAt()
- **Fault:** Pass 46 safeCfAt took the highest collidable part up to 8 studs above a named spot, so a roof over a deck won as the floor and could return the player onto the roof.
- **Fix:** Accept only a floor top at or below pos.Y + 3, rejecting overhead roofs and ceilings.
- **Guard:** `safeCfAt band`
- **Focused test:** `test_map_pass47_round13` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** FallSave map copy carries its own map-place-only guards; the same fix landed in both trees.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
