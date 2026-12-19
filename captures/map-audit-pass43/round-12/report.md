# Map audit pass 43 round 12 (TEST ONLY)

- **Fault:** The slot base sat at y 1.05 while the shelf tier top was 1.025, so every gem, body and head slot floated 0.025 studs above its shelf.
- **Fix:** Lower the slot base from 1.05 to 1.025 so the gem bottom rests on the shelf top.
- **Guard:** `1.025 + (tier - 1) * 1.5`
- **Focused test:** `test_map_pass43_round12` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `fb1469564`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
