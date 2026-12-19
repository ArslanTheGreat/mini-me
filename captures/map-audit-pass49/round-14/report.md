# Map audit pass 49 round 14 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** safeCfAt()
- **Fault:** A named safe spot under a roof passed the floor check and trapped the player.
- **Fix:** Require headroom above the floor in safeCfAt with hasHeadroom.
- **Focused test:** `test_map_pass49_round14` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `ec55ee5bc`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
