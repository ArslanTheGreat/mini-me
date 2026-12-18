# Map audit pass 39 round 12 (TEST ONLY)

- **Fault:** CuttingHouse.cut core: non-table core reaches core.label, core.tier and core.gradeName.
- **Fix:** Treat a non-table taken core as uncuttable and return before use.
- **Guard:** `if type(core) ~= "table" then
		toast("This core cannot be cut yet")
		return false, "no core"
	end`
- **Focused test:** `test_map_pass39_round12` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
