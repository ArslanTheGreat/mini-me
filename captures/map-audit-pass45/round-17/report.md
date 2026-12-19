# Map audit pass 45 round 17 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and byte-identical map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** climbPlan pulleyBasket
- **Fault:** The pulley basket at (4141, 23.1, 791.6) stood off deck(4141) (z 783.5..788.5), so the collidable post and basket fell to the ground.
- **Fix:** Move the pulley basket onto deck(4141) at (4139.4, 23.1, 787.7), clear of the bridge and flight lane and the deck rail.
- **Guard:** `Vector3.new(4139.4, 23.1, 787.7)`
- **Focused test:** `test_map_pass45_round17` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
