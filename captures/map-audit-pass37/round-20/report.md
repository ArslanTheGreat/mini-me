# Map audit pass 37 round 20 (TEST ONLY)

- **Fault:** CloseButton.make: non-Instance parent reaches button Parent assignment.
- **Fix:** Return nil for a non-Instance parent before making the button.
- **Guard:** `if typeof(parent) ~= "Instance" then`
- **Focused test:** `test_map_pass37_round20` failed first then passed (`Ran 1 test ... OK`); commit `1140324d8`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
