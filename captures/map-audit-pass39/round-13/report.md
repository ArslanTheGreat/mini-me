# Map audit pass 39 round 13 (TEST ONLY)

- **Fault:** CuttingHouse.rateFor glimmer: bad seam glimmer from Config reaches Wallet.add and string.format %d.
- **Fix:** Normalise non-number, non-finite or negative glimmer to 0 and floor valid values.
- **Guard:** `if type(glimmer) ~= "number" or glimmer ~= glimmer or glimmer == math.huge or glimmer == -math.huge or glimmer < 0 then
			glimmer = 0
		else
			glimmer = math.floor(glimmer)
		end`
- **Focused test:** `test_map_pass39_round13` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
