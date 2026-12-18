# Map audit pass 36 round 12 (TEST ONLY)

- **Fault:** GemkinPools.areaOf accepts bad input: truthy non-Instance node reaches GetAttribute.
- **Fix:** Require an Instance node before GetAttribute and floorOf.
- **Guard:** `if typeof(node) ~= "Instance" then`
- **Focused test:** `test_map_pass36_round12` failed first then passed (`Ran 1 test in ... OK`); commit `1142c0800`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
