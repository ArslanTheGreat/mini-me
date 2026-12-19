# Map audit pass 44 round 07 (TEST ONLY)

- **Fault:** The stair formula started one full rise above fromY, so with fromY streetY + 1 the first step bottom floated 1.8 above the street and eight steps overshot the deck top.
- **Fix:** Place step i at rise * (i - 1) + 0.25 from the street, compute stairRise = (deckY + 0.45 - streetY - 0.5) / 8, and use 9 steps from y streetY so the first step bottom touches the street and the top step top meets the deck top at +9.45.
- **Guard:** `local cf = fromCf * CFrame.new(0, rise * (i - 1) + 0.25, run * i)`
- **Focused test:** `test_map_pass44_round07` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
