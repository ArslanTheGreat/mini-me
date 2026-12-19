# Map audit pass 44 round 19 (TEST ONLY)

- **Fault:** The bridge deck top was at +0.25, 0.20 below the terrace top at +0.45, and the slat top was at +0.39.
- **Fix:** Raise the bridge deck by 0.2 so its top meets the terrace top, and raise the slats to local y 0.52 so their bottoms sit on the deck top.
- **Guard:** `part("Bridge deck", cf * CFrame.new(0, 0.2, 0), deckSize`
- **Focused test:** `test_map_pass44_round19` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
