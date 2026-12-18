# Map audit pass 40 round 12 (TEST ONLY)

- **Fault:** Chibi.build colours: table girl without Color3 skin or cloth reaches part colour writes.
- **Fix:** Default bad skin and cloth colours to safe Color3 values before building parts.
- **Guard:** `if typeof(skin) ~= "Color3" then
		skin = Color3.fromRGB(232, 196, 168)
	end
	local cloth = girl.clothColour or girl.cloth
	if typeof(cloth) ~= "Color3" then
		cloth = Color3.fromRGB(186, 146, 84)
	end`
- **Focused test:** `test_map_pass40_round12` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
