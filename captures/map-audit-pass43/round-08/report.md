# Map audit pass 43 round 08 (TEST ONLY)

- **Fault:** The lowest crown plate was centred at tip + 1.3 with thickness 0.9 and the notch at tip + 0.8, so the crown started 0.45 to 0.85 studs above the trunk tip.
- **Fix:** Lower the whole crown stack by 0.85 studs so the lowest plate and notch close over the trunk tip.
- **Guard:** `local y = pos.Y + math.min(i * 1.3, 6.0) - 0.85`
- **Focused test:** `test_map_pass43_round08` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
