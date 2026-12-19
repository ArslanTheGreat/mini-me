# Map audit pass 42 round 05 (TEST ONLY)

- **Fault:** Ivy hanging ends used a fixed y of pos.Y - h * 0.42 - 0.5 and random offsets, so most ends floated clear of the strips.
- **Fix:** Give each strip its own hanging end at stripBottom - 0.55 with the same X, Z and yaw as the strip.
- **Guard:** `local stripBottom = top - len`
- **Focused test:** `test_map_pass42_round05` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
