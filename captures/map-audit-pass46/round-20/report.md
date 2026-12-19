# Map audit pass 46 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Clutter.luau` and map copy `projects/hidden-gems/Server/Clutter.luau`.
- **Function:** carvedSign() and climbPlan
- **Fault:** The carved sign stood in the missing corridor between the plaza walk and climb line with a collidable post and board, and its mark faced away from the turn.
- **Fix:** Add the plaza-to-climb junction corridor, move the sign to its path side at (4090, 794) facing 112, and make the post and board non-colliding while keeping the same look.
- **Guard:** `{ carvedSign, Vector3.new(4090, 12, 794), 112, 2 }`
- **Focused test:** `test_map_pass46_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
