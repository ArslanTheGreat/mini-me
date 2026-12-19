# Map audit pass 46 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and map copy `projects/hidden-gems/Server/RusticLook.luau`.
- **Function:** deck()
- **Fault:** RusticLook deck() put rails only on the two X edges, so the terrace north edge z 857, the terrace south edge z 867 beside the stair and the landing edges z 941 and z 955 beside the bridge and stair were open drops with no collision.
- **Fix:** Add transparent collidable Deck edge guards on both Z edges of each deck, with a centred gap where the stair and bridge meet (terrace zPlus 8; landing zMinus 6, zPlus 7).
- **Guard:** `Deck edge guard`
- **Focused test:** `test_map_pass46_round01` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
