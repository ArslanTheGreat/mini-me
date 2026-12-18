# Map audit pass 40 round 09 (TEST ONLY)

- **Fault:** AreaLight.point input: bad position, brightness, range or colour reaches CFrame.new and PointLight writes.
- **Fix:** Return nil for bad or non-finite point input before parent handling and PointLight writes.
- **Guard:** `if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return nil
	end
	if type(brightness) ~= "number" or brightness ~= brightness or math.abs(brightness) == math.huge or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or typeof(colour) ~= "Color3" then
		return nil
	end`
- **Focused test:** `test_map_pass40_round9` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
