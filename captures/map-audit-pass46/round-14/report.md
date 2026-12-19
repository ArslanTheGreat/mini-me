# Map audit pass 46 round 14 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and map copy `projects/hidden-gems/Server/CuttingHouse.luau`.
- **Function:** CuttingHouse.build()
- **Fault:** The Cutting House board SurfaceGui pointed Front only, which faced south away from the plaza and street approach north of the bench.
- **Fix:** Put the same CUTTING HOUSE SurfaceGui on both Front and Back faces so the sign reads from either side.
- **Guard:** `for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do`
- **Focused test:** `test_map_pass46_round14` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
