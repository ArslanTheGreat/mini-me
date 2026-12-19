# Map audit pass 52 round 16 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Function:** control probe zero players
- **Fault:** CuttingHouse control probes read Players:GetPlayers()[1] and indexed who.Character with zero players, so a fresh server probe could throw on nil.
- **Fix:** Add probeWho(player) with a Player type check and return false, "no player" in all eight probe actions.
- **Focused test:** `test_map_pass52_round16` failed first then passed (`Ran 20 tests ... OK`); fix/tests commit `145476651`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
