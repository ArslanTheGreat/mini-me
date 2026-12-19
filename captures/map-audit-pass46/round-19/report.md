# Map audit pass 46 round 19 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/TravelDoors.luau` and map copy `projects/hidden-gems/Server/TravelDoors.luau`.
- **Function:** buildDoor()
- **Fault:** The portal spill disc sat at local y 0.06 relative to the door ground, so on a step or slope the approach disc floated above or sank into the floor.
- **Fix:** Measure the ground at the approach point 4.5 studs in front of the door and lift the spill disc to that floor.
- **Guard:** `local approachGround = groundAt(frontAt.X, frontAt.Z, ground)`
- **Focused test:** `test_map_pass46_round19` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
