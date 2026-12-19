# Map audit pass 46 round 18 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** nearestSafeGround()
- **Fault:** Named safe spots had guessed heights and a narrow hasGround band, so a spot 2 studs above its real floor failed and could leave no safe rescue ground.
- **Fix:** Measure the floor in a 16-tall overlap column at each named spot and stand the root 3.2 above that measured top.
- **Guard:** `local function safeCfAt`
- **Focused test:** `test_map_pass46_round18` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** Both BETA and the map place copy were updated with the same fix; the copies already differ by map-place-only guards, so they are not byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
