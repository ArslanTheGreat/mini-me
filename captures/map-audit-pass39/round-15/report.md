# Map audit pass 39 round 15 (TEST ONLY)

- **Fault:** Pools.find: non-finite floor or tier passes type checks and finds a row as floor 0.
- **Fix:** Return nil for NaN or infinite floor and tier before key lookup.
- **Guard:** `if floor ~= floor or math.abs(floor) == math.huge or tier ~= tier or math.abs(tier) == math.huge then
		return nil
	end`
- **Focused test:** `test_map_pass39_round15` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
