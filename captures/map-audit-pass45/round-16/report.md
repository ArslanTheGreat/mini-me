# Map audit pass 45 round 16 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and byte-identical map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** climbPlan ropeCoil
- **Fault:** The climb rope coil at (4124, 23.1, 791.6) stood off deck(4124) (z 783..789), so clusterGround dropped it to the ground far below the deck.
- **Fix:** Move the rope coil inside deck(4124) at (4125.8, 23.1, 788.2), clear of the flight and bridge lane and the rail.
- **Guard:** `Vector3.new(4125.8, 23.1, 788.2)`
- **Focused test:** `test_map_pass45_round16` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
