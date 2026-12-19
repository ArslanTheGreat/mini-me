# Map audit pass 47 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** SPOTS
- **Fault:** Fall recovery had no named safe spot for the bough deck, hollow or lookout.
- **Fix:** Add the bough deck at (4160, 34, 786), the hollow at (4160, 34, 779) and the lookout at (4160, 41, 762).
- **Guard:** `bough/hollow/lookout spots`
- **Focused test:** `test_map_pass47_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `1a75f7633`.
- **Pairs:** FallSave map copy carries its own map-place-only guards; the same fix landed in both trees.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
