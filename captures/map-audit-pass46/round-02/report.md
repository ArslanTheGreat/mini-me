# Map audit pass 46 round 02 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** stair()
- **Fault:** RusticLook stair() added step posts and rails only on the +X side, so both terrace flights had an open edge on the -X side.
- **Fix:** Add a transparent collidable Stair guard on the -X side of every step, matching the step line, for both flights.
- **Guard:** `Stair guard`
- **Focused test:** `test_map_pass46_round02` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
