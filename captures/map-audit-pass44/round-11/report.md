# Map audit pass 44 round 11 (TEST ONLY)

- **Fault:** All three leaning boards kept centre y 1.4 at angles 19, 22 and 25 degrees, so their bottoms sat at different heights and the cluster ground seat lifted the flatter boards off the ground.
- **Fix:** Set each board centre y to 1.7 * cos(a) + 0.1 * sin(a) so every board bottom sits on the ground at its own angle.
- **Guard:** `local y = 1.7 * math.cos(a) + 0.1 * math.sin(a)`
- **Focused test:** `test_map_pass44_round11` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `7f5b6634b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
