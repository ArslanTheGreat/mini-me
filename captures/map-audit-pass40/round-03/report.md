# Map audit pass 40 round 03 (TEST ONLY)

- **Fault:** Pools.areaOf pivot: Instance without GetPivot, such as a Folder, reaches node:GetPivot in areaOf.
- **Fix:** Call GetPivot in pcall and return road when it fails or gives no CFrame.
- **Guard:** `local okPivot, pivot = pcall(function()
		return node:GetPivot()
	end)
	if not okPivot or typeof(pivot) ~= "CFrame" then
		return "road"
	end`
- **Focused test:** `test_map_pass40_round3` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
