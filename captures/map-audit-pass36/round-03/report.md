# Map audit pass 36 round 03 (TEST ONLY)

- **Fault:** RouteScan.part accepts bad input: bad coordinates reach Vector3/Instance creation.
- **Fix:** Guard local part coordinates for type and finiteness before creating a Part.
- **Guard:** `if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number"`
- **Focused test:** `test_map_pass36_round3` failed first then passed (`Ran 1 test in ... OK`); commit `1142c0800`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
