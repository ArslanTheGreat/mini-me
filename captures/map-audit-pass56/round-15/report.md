# Map audit pass 56 round 15 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/ZoneLight.luau and BETA pair projects/hidden-gems-beta/src/server/ZoneLight.luau (byte-identical).
- **Area:** ZoneLight root position
- **Fault:** Zone reads trusted a non-finite or non-Vector3 root position.
- **Fix:** Read root position only from a BasePart root and require finite X, Y and Z before zoneOf; guard area with a BasePart root.
- **Focused test:** `scripts/test/test_map_pass56_round15.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/ZoneLight.luau and projects/hidden-gems-beta/src/server/ZoneLight.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
