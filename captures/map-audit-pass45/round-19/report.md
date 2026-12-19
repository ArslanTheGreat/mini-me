# Map audit pass 45 round 19 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and byte-identical map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** climbPlan lookoutSeat
- **Fault:** The lookout seat at (4164.6, 40.4, 758.4) hung outside the lookout deck (x max 4163.5, z min 758.5), so its collidable planks fell below the deck.
- **Fix:** Move the seat fully onto the lookout deck at (4162.3, 40.4, 763.8), clear of the stair mouth and climb mark.
- **Guard:** `Vector3.new(4162.3, 40.4, 763.8)`
- **Focused test:** `test_map_pass45_round19` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
