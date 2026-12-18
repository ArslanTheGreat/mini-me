# Map audit pass 40 round 11 (TEST ONLY)

- **Fault:** Chibi.build girl id: girl table without a string id reaches the model name concat.
- **Fix:** Return nil unless girl.id is a non-empty string before building the model.
- **Guard:** `if type(girl.id) ~= "string" or girl.id == "" then
		return nil
	end`
- **Focused test:** `test_map_pass40_round11` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
