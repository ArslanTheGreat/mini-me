# Map audit pass 41 round 13 (TEST ONLY)

- **Fault:** RusticFinish climb deck roofs were inverted: the slabs sloped up toward the eaves so the centre read as a valley instead of a ridge.
- **Fix:** Flipped the slab angle sign from sx * 16 to -sx * 16 so the ridge is high at the centre and the eaves hang lower.
- **Guard:** `* CFrame.Angles(0, 0, math.rad(-sx * 16))`
- **Focused test:** `test_map_pass41_round13` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
