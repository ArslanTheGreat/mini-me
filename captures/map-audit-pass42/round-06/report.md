# Map audit pass 42 round 06 (TEST ONLY)

- **Fault:** crownSpots accepted any trunk with base - ground <= 2, so a trunk buried metres below ground still got a crown.
- **Fix:** Also require base >= ground - 1 so only a trunk that stands on the ground gets a crown.
- **Guard:** `if trunk and tip and ground and base >= ground - 1 and base - ground <= 2 then`
- **Focused test:** `test_map_pass42_round06` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
