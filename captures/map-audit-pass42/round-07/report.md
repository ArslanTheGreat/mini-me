# Map audit pass 42 round 07 (TEST ONLY)

- **Fault:** Deck handrails on the two Z-side edges used X length, so the left and right rails ran across the deck instead of along its edges.
- **Fix:** Tag each edge with its axis and build X rails with X length and Z rails with Z length.
- **Guard:** `local railSize = if e[5] == "x" then Vector3.new(len, 0.22, 0.22) else Vector3.new(0.22, 0.22, len)`
- **Focused test:** `test_map_pass42_round07` failed first then passed (`Ran 1 test ... OK`); commit `67696f25b`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
