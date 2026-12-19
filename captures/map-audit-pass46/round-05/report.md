# Map audit pass 46 round 05 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and map copy `projects/hidden-gems/Server/RusticFinish.luau`.
- **Function:** Finish.climb()
- **Fault:** Plank end overlaps sat proud of the bridge deck as collidable lips every second plank on the walking lane.
- **Fix:** Keep the same plank-end look but set its collision off so the bridge crossing is smooth.
- **Guard:** `Vector3.new(d.Size.X * 0.55, 0.18, 0.7), P.timberDark, M.Wood, false)`
- **Focused test:** `test_map_pass46_round05` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `ec943d64d`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
