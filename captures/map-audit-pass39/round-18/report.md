# Map audit pass 39 round 18 (TEST ONLY)

- **Fault:** Wallet.start watch: non-Player input reaches seen table and CharacterAdded connect.
- **Fix:** Return unless player is a Player before the seen table and CharacterAdded connect.
- **Guard:** `if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end`
- **Focused test:** `test_map_pass39_round18` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
