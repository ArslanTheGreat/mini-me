# Map audit pass 47 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and map copy `projects/hidden-gems/Server/RusticFinish.luau`.
- **Function:** climb()
- **Fault:** RusticFinish deck roofs sat 4.8 to 5.0 studs above the three main decks, at or below the player head, and the collidable roof slab bumped a walking player.
- **Fix:** Set the Deck roof slab CanCollide false, keeping the same roof look and posts.
- **Guard:** `Deck roof non-collide`
- **Focused test:** `test_map_pass47_round01` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** BETA/map copies are byte-identical (cmp OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
