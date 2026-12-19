# Map audit pass 42 round 02 (TEST ONLY)

- **Fault:** The cloud comment said two cut-corner slabs but the code built only the left edge, so every cloud had a square right side.
- **Fix:** Add the mirrored right Cloud edge at pos.X + w * 0.28, pos.Z - size.Z * 0.2 with the opposite yaw.
- **Guard:** `part("Cloud edge", CFrame.new(pos.X + w * 0.28, pos.Y + 0.5, pos.Z - size.Z * 0.2)`
- **Focused test:** `test_map_pass42_round02` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
