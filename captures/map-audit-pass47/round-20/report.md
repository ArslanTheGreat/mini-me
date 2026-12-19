# Map audit pass 47 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** scanSpots()
- **Fault:** Claim scanSpots rays did not respect CanCollide, so after pass 46 made the plot pad collidable it could be placed on a non-collidable awning or slab with no real floor under it.
- **Fix:** Set RespectCanCollide true on the scan RaycastParams and OverlapParams.
- **Guard:** `scan respects collision`
- **Focused test:** `test_map_pass47_round20` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
