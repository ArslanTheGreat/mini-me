# Map audit pass 42 round 11 (TEST ONLY)

- **Fault:** Route.start built two overlapping bridges from z 781 to 774 and z 782 to 770, giving double planks and z-fighting around the hollow.
- **Fix:** Remove the 781 to 774 bridge and keep the 782 to 770 bridge out to the lookout.
- **Guard:** `bridge(4160, 33.6, 782, 4160, 33.6, 770, 2.4)`
- **Focused test:** `test_map_pass42_round11` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
