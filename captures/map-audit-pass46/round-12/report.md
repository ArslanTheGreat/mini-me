# Map audit pass 46 round 12 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** scanSpots()
- **Fault:** Plot spots were checked only at their centre, so a 20 x 20 plot pad could be placed with a corner hanging over a drop.
- **Fix:** Check the four footprint corners within 1.5 studs of the centre ground before accepting a plot spot.
- **Guard:** `local okFoot = true`
- **Focused test:** `test_map_pass46_round12` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
