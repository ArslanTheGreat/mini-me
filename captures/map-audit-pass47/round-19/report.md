# Map audit pass 47 round 19 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/TravelDoors.luau` and map copy `projects/hidden-gems/Server/TravelDoors.luau`.
- **Function:** groundAt()/floorAt()/placeOnArrival()
- **Fault:** TravelDoors groundAt and arrival used a ray that can pass through CanQuery=false floors and fell back to the guess height, which could stand a door or arrival over open air.
- **Fix:** Add floorAt with a 2.5 x 16 x 2.5 overlap column fallback under the ray; groundAt uses it; placeOnArrival uses floorAt and refuses to move a player when no floor is found.
- **Guard:** `floorAt overlap probe`
- **Focused test:** `test_map_pass47_round19` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
