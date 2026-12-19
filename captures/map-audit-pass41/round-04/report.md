# Map audit pass 41 round 04 (TEST ONLY)

- **Fault:** RusticLook deck knee braces floated below the deck underside and stopped short of the posts.
- **Fix:** Derived braceHalf and braceRun from the 3.2 long brace at 0.6 rad; centre x at px - sx * braceRun and y at deck underside minus braceHalf so the top meets the deck and the foot meets the post.
- **Guard:** `local braceHalf = 1.6 * math.cos(0.6)`
- **Focused test:** `test_map_pass41_round4` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
