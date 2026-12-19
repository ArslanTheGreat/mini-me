# Map audit pass 42 round 12 (TEST ONLY)

- **Fault:** The eight Route support posts under the decks were non-colliding, so players walked through the posts that hold the decks up.
- **Fix:** Make Route support posts collide like the deck posts.
- **Guard:** `part("Route support", CFrame.new(x, h / 2, z), Vector3.new(0.7, h, 0.7), P.beam, M.Wood, true)`
- **Focused test:** `test_map_pass42_round12` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
