# Map audit pass 40 round 01 (TEST ONLY)

- **Fault:** DeepGates.start max distance: non-number MaxActivationDistance from a stale prompt reaches the < 12 compare.
- **Fix:** Check that MaxActivationDistance is a finite number before the compare.
- **Guard:** `if type(prompt.MaxActivationDistance) == "number" and prompt.MaxActivationDistance == prompt.MaxActivationDistance and math.abs(prompt.MaxActivationDistance) ~= math.huge and prompt.MaxActivationDistance < 12 then`
- **Focused test:** `test_map_pass40_round1` failed first then passed (`Ran 1 test ... OK`); commit `2afb5a3d0`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
