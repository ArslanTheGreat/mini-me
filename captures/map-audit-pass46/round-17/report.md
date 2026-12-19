# Map audit pass 46 round 17 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/FallSave.luau` and map copy `projects/hidden-gems/Server/FallSave.luau`.
- **Function:** step()
- **Fault:** Remembered ground used a downward ray with RespectCanCollide, and rays miss drawn collidable floors that have CanQuery false, so the fall net could keep stale ground.
- **Fix:** Remember ground from a GetPartBoundsInBox overlap column under the feet and take the highest collidable floor top within range.
- **Guard:** `local standing = workspace:GetPartBoundsInBox`
- **Focused test:** `test_map_pass46_round17` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** Both BETA and the map place copy were updated with the same fix; the copies already differ by map-place-only guards, so they are not byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
