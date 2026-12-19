# Map audit pass 46 round 10 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/Claim.luau` and map copy `projects/hidden-gems/Server/Claim.luau`.
- **Function:** buildPlot()
- **Fault:** The Claim pad and Collect pad are drawn 0.4 studs tall but had no collision, so bodies clipped through the drawn pads.
- **Fix:** Turn on CanCollide and CanQuery for both tap pads.
- **Guard:** `Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true, CanTouch = true })`
- **Focused test:** `test_map_pass46_round10` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
