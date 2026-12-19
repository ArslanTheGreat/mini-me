# Map audit pass 48 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/TravelDoors.luau` and map copy `projects/hidden-gems/Server/TravelDoors.luau`.
- **Function:** placeOnArrival()
- **Fault:** Arrival zeroed linear velocity but left angular velocity alive.
- **Fix:** Zero AssemblyAngularVelocity on arrival.
- **Focused test:** `test_map_pass48_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `6676e5a9d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
