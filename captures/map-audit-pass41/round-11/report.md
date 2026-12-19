# Map audit pass 41 round 11 (TEST ONLY)

- **Fault:** RusticForms rock slabs were centred around the hidden sphere centre, so the lowest slab floated far above the ground and the base was missing.
- **Fix:** Start the slab stack at the sphere bottom (Position.Y - Size.Y / 2) and stack three 0.9 high slabs upward with centres (i - 0.5) * 0.9.
- **Guard:** `local baseY = d.Position.Y - d.Size.Y / 2`
- **Focused test:** `test_map_pass41_round11` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
