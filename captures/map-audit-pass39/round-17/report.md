# Map audit pass 39 round 17 (TEST ONLY)

- **Fault:** TravelDoors.watchArrival: non-Player Instance reaches joinSource and CharacterAdded.
- **Fix:** Return unless player is a Player before joinSource and attribute writes.
- **Guard:** `if not player:IsA("Player") then
		return
	end`
- **Focused test:** `test_map_pass39_round17` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
