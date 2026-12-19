# Map audit pass 44 round 17 (TEST ONLY)

- **Fault:** The shrine cloth at z 0.1 floated 0.28 studs in front of the shrine back front face at z -0.25.
- **Fix:** Move the cloth to z -0.18 so its back face at -0.25 touches the shrine back.
- **Guard:** `Shrine cloth", cf * CFrame.new(0, 2.5, -0.18)`
- **Focused test:** `test_map_pass44_round17` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
