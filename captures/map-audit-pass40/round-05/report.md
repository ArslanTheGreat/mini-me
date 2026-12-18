# Map audit pass 40 round 05 (TEST ONLY)

- **Fault:** Claim.onPlayerAdded: non-Player input reaches the byPlayer table and UserId reads.
- **Fix:** Return unless player is a Player at the top of onPlayerAdded.
- **Guard:** `if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end`
- **Focused test:** `test_map_pass40_round5` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
