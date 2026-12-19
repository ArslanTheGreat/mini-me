# Map audit pass 45 round 04 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** deck(4160, 33.6, 786)
- **Fault:** The bough deck's -Z handrail and centre rail post sat across the hollow floor and the lookout bridge start z 782.
- **Fix:** Open the -Z (back) edge of the bough deck in deckOpen so the walk from hollow floor to bridge is clear.
- **Guard:** `local open = gap and ((idx == 1 and gap.back) or (idx == 2 and gap.front) or (idx == 3 and gap.left) or (idx == 4 and gap.right))`
- **Focused test:** `test_map_pass45_round04` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
