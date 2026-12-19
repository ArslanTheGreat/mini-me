# Map audit pass 44 round 08 (TEST ONLY)

- **Fault:** The landing stair started at z 953 and ran +2.1 with +1.05 rise, so it rose away from the landing toward the street, opposite the down ramp.
- **Fix:** Start the landing stair at the street end z 971.8 with 9 steps and run -2.1 so it rises from the street to the landing edge near z 953.
- **Guard:** `stair(CFrame.new(3760, streetY, 971.8), 9, stairRise, -2.1, folder("Stairs", root))`
- **Focused test:** `test_map_pass44_round08` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
