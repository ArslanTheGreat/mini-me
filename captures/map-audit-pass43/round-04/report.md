# Map audit pass 43 round 04 (TEST ONLY)

- **Fault:** The four roof posts on each deck rose to y 6.3 while the tilted roof sheet passed through them lower down, so every post poked through the roof.
- **Fix:** Compute the roof underside height at each post X from the ridge, roof offset and 16 degree slope, and stop each post at that underside.
- **Guard:** `local postHeight = math.max(0.4, roofY - postBottom)`
- **Focused test:** `test_map_pass43_round04` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
