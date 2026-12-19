# Map audit pass 49 round 20 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** rescue()/spotUsable()
- **Fault:** rescue checked only ground and could move a player into a spot whose headroom was blocked.
- **Fix:** Revalidate the rescue spot with spotUsable, ground plus headroom.
- **Focused test:** `test_map_pass49_round20` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `ec55ee5bc`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
