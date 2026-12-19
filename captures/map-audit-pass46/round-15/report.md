# Map audit pass 46 round 15 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/ServerGuard.luau` and map copy `projects/hidden-gems/Server/ServerGuard.luau`.
- **Function:** watch() onCharacter
- **Fault:** The below-DEAD_LINE fall-out watcher stopped after 40 half-second checks (20 seconds), so a late fall into the void was never returned to the village.
- **Fix:** Keep the watch running while the character exists and is alive.
- **Guard:** `while char.Parent do`
- **Focused test:** `test_map_pass46_round15` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** Both BETA and the map place copy were updated with the same fix; the copies already differ by map-place-only guards, so they are not byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
