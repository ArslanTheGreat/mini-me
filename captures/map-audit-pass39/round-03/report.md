# Map audit pass 39 round 03 (TEST ONLY)

- **Fault:** GemkinGuidebook rules: non-table guidebook rules or freeFloors reaches ipairs and rules.price lookup.
- **Fix:** Normalise non-table rules and freeFloors to the safe defaults before the floor loop.
- **Guard:** `if type(rules) ~= "table" then
	rules = { freeFloors = { 0, 1 }, price = { [0] = 0, [1] = 0, [2] = 75 } }
end
if type(rules.freeFloors) ~= "table" then
	rules.freeFloors = { 0, 1 }
end`
- **Focused test:** `test_map_pass39_round3` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
