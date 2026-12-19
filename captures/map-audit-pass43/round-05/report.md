# Map audit pass 43 round 05 (TEST ONLY)

- **Fault:** The finial cap bottom sat at 1.35 radius above the dome base while the finial post top was at 1.30 radius, leaving a 0.05 stud gap.
- **Fix:** Lower the finial cap from +1.5 to +1.45 so its bottom meets the finial post top at +1.30.
- **Guard:** `pos.Y + bands * radius * 0.3 + 1.45`
- **Focused test:** `test_map_pass43_round05` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
