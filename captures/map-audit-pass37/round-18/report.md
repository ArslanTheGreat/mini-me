# Map audit pass 37 round 18 (TEST ONLY)

- **Fault:** Doors.start nil model: bad door data makes buildDoor return nil and start reads model:GetDescendants.
- **Fix:** Skip the door with a print when buildDoor returns nil before reading prompts.
- **Guard:** `if not model then`
- **Focused test:** `test_map_pass37_round18` failed first then passed (`Ran 1 test ... OK`); commit `1140324d8`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine interior/seams/payout/mouth/light and other lanes' files were not touched.
