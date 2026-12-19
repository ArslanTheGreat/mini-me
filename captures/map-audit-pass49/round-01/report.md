# Map audit pass 49 round 01 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/ServerGuard.luau` and map copy `projects/hidden-gems/Server/ServerGuard.luau`.
- **Function:** villageSpawn()
- **Fault:** villageSpawn accepted any BasePart named HG_Spawn, including a stray under-map or far part, so a fresh join could drop into the void.
- **Fix:** Accept only a SpawnLocation above the dead line and within 60 studs of the village spawn; the map own spawn also needs a live SpawnLocation above the dead line.
- **Focused test:** `test_map_pass49_round01` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `ec55ee5bc`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
