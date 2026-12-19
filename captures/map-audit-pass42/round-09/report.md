# Map audit pass 42 round 09 (TEST ONLY)

- **Fault:** Bridge ropes were three fixed 4 stud ropes centred on the posts, so they overlapped on short bridges and left gaps at both ends.
- **Fix:** Split the rope into four bays, one from each end to the first post and between posts, each bay + 0.1 long under the handrail.
- **Guard:** `local midBay = from + dir * (span * (i + 0.5) / 4) + off + ropeY`
- **Focused test:** `test_map_pass42_round09` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
