# Map audit pass 40 round 13 (TEST ONLY)

- **Fault:** GirlGear.dropFromSeam tier: non-string tier reaches the seam rank table lookup and defaults to rank 1.
- **Fix:** Return nil unless tier is a string before the rank lookup.
- **Guard:** `if type(tier) ~= "string" then
		return nil
	end`
- **Focused test:** `test_map_pass40_round13` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
