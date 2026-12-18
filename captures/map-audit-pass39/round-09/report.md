# Map audit pass 39 round 09 (TEST ONLY)

- **Fault:** Claim.part: bad parent, name, size, CFrame, colour, material or extra reaches Instance.new and property writes.
- **Fix:** Return nil for bad part input and non-finite vectors before making the part.
- **Guard:** `if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(cf) ~= "CFrame"
		or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem")
		or (extra ~= nil and type(extra) ~= "table")
		or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge
		or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z
		or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end`
- **Focused test:** `test_map_pass39_round9` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
