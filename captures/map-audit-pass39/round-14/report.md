# Map audit pass 39 round 14 (TEST ONLY)

- **Fault:** Pools.keyFor: non-string map, kind or zone reaches string.format %s.
- **Fix:** Normalise non-string map and zone to * and kind to empty before formatting the key.
- **Guard:** `if type(map) ~= "string" then
		map = "*"
	end
	if type(kind) ~= "string" then
		kind = ""
	end
	if type(zone) ~= "string" then
		zone = "*"
	end`
- **Focused test:** `test_map_pass39_round14` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
