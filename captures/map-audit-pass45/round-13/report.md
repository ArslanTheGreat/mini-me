# Map audit pass 45 round 13 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** stairZ lookout stair
- **Fault:** stairZ(4160, 33.6, 770, ...) had its first step edge at z 770.10 while the last bridge plank edge is at z 770.29, a 0.19 stud gap.
- **Fix:** Start the lookout stair at z 770.4 so the first step overlaps the last bridge plank by 0.21.
- **Guard:** `stairZ(4160, 33.6, 770.4, 40.2, 765.2, 3.2)`
- **Focused test:** `test_map_pass45_round13` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
