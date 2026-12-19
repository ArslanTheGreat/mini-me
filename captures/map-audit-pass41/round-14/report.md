# Map audit pass 41 round 14 (TEST ONLY)

- **Fault:** RusticFinish dome bands used 0.34r vertical spacing for 0.30r tall bands, leaving a 0.04r gap between bands and a misaligned finial.
- **Fix:** Changed the band step and finial offset from radius * 0.34 to radius * 0.3 so the five bands meet with no gap.
- **Guard:** `local y = pos.Y + (i - 1) * (radius * 0.3)`
- **Focused test:** `test_map_pass41_round14` failed first then passed (`Ran 1 test ... OK`); commit `9e19daca7`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
