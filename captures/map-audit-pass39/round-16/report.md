# Map audit pass 39 round 16 (TEST ONLY)

- **Fault:** TravelDoors arrived: non-Instance character reaches FindFirstChild and WaitForChild.
- **Fix:** Return from arrived when char is not an Instance before reading HumanoidRootPart.
- **Guard:** `if typeof(char) ~= "Instance" then
			return
		end`
- **Focused test:** `test_map_pass39_round16` failed first then passed (`Ran 1 test ... OK`); commit `8ef1c5cd5`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
