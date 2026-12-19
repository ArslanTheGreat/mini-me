# Map audit pass 45 round 10 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** Hollow trunk
- **Fault:** The hollow trunk back wall at z 776 (8.5 wide, 12 tall) was solid and blocked the lookout bridge where it leaves the hollow.
- **Fix:** Split the back wall into two jambs and a lintel, leaving a 2.6 wide, 6.0 tall doorway over the bridge lane x 4158.7..4161.3.
- **Guard:** `part("Hollow trunk", CFrame.new(4157.225, 36, 776), Vector3.new(2.95, 12, 1.2), P.trunk, M.Wood, true)`
- **Focused test:** `test_map_pass45_round10` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
