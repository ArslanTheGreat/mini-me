# Map audit pass 40 round 07 (TEST ONLY)

- **Fault:** TravelDoors.piece vectors: NaN or infinite size and CFrame pass the type guard and reach part property writes.
- **Fix:** Return nil for non-finite size or CFrame before FindFirstChild.
- **Guard:** `if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return nil
	end`
- **Focused test:** `test_map_pass40_round7` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
