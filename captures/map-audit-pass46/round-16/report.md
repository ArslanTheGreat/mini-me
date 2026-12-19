# Map audit pass 46 round 16 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/ServerGuard.luau` and map copy `projects/hidden-gems/Server/ServerGuard.luau`.
- **Function:** moveToVillage()
- **Fault:** moveToVillage used spot.Position + 4 on a SpawnLocation whose centre sits half a height below its top, so the body was placed above the floor and dropped.
- **Fix:** Stand the root 3 studs above the measured HG_SpawnFloor top (or the spawn pad top), not the spawn centre.
- **Guard:** `Vector3.new(sx, top + 3.0, sz)`
- **Focused test:** `test_map_pass46_round16` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** Both BETA and the map place copy were updated with the same fix; the copies already differ by map-place-only guards, so they are not byte-identical.
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
