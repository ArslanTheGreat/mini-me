# Map audit pass 42 round 08 (TEST ONLY)

- **Fault:** Rope bridge ropes sat 0.4 studs below the deck at y - 0.4 and looked up at deck level, so they hung under the walkway instead of under the handrail.
- **Fix:** Place the ropes at y + 3.2, 0.4 studs under the 3.6 handrail, and aim them horizontal along the bridge.
- **Guard:** `local ropeY = Vector3.new(0, 3.2, 0)`
- **Focused test:** `test_map_pass42_round08` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
