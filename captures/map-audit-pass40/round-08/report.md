# Map audit pass 40 round 08 (TEST ONLY)

- **Fault:** AreaLight.spot input: bad name, position, brightness, range, colour or angle reaches Instance.new and SpotLight writes.
- **Fix:** Return nil for bad or non-finite spot input before making the part.
- **Guard:** `if type(name) ~= "string" or typeof(pos) ~= "Vector3" or type(brightness) ~= "number" or type(range) ~= "number" or typeof(colour) ~= "Color3" or (angle ~= nil and type(angle) ~= "number")
		or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
		or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge
		or brightness ~= brightness or math.abs(brightness) == math.huge
		or range ~= range or math.abs(range) == math.huge
		or (angle ~= nil and (angle ~= angle or math.abs(angle) == math.huge)) then
		return nil
	end`
- **Focused test:** `test_map_pass40_round8` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
