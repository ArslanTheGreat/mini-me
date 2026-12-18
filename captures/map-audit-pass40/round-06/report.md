# Map audit pass 40 round 06 (TEST ONLY)

- **Fault:** CuttingHouse.start repeat: second start call rebuilds the bench and rays with no started guard.
- **Fix:** Add a started guard before the start raycast and build.
- **Guard:** `if started then
		return
	end
	started = true`
- **Focused test:** `test_map_pass40_round6` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
