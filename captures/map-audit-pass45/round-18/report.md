# Map audit pass 45 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and byte-identical map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** climbPlan shrine
- **Fault:** The bough shrine at (4164.6, 33.8, 781.4) put its 1.2 wide base outside deck(4160, 33.6, 786) (x max 4164.5, z min 781.5), so it fell to the ground.
- **Fix:** Move the shrine fully onto the bough deck at (4162.8, 33.8, 788.6), clear of the hollow doorway and flight lane.
- **Guard:** `Vector3.new(4162.8, 33.8, 788.6)`
- **Focused test:** `test_map_pass45_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
