# Map audit pass 42 round 04 (TEST ONLY)

- **Fault:** Flower stems were centred at pos.Y + 0.4 with height 1.1, so the stem started 0.15 studs under the ground.
- **Fix:** Raise the stem centre to pos.Y + 0.55 so the stem bottom sits at ground and its top meets the petals.
- **Guard:** `part("Stem", CFrame.new(pos.X, pos.Y + 0.55, pos.Z), Vector3.new(0.12, 1.1, 0.12)`
- **Focused test:** `test_map_pass42_round04` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
