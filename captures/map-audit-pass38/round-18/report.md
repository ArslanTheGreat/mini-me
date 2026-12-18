# Map audit pass 38 round 18 (TEST ONLY)

- **Fault:** AreaLight.point parent: non-Instance parent reaches PointLight Parent assignment.
- **Fix:** Treat a non-Instance parent as nil so a new host part is made.
- **Guard:** `if typeof(parent) ~= "Instance" then`
- **Focused test:** `test_map_pass38_round18` failed first then passed (`Ran 1 test ... OK`); commit `588d2f3ec`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
