# Map audit pass 56 round 20 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/GreatTreeRoute.luau and BETA pair projects/hidden-gems-beta/src/server/GreatTreeRoute.luau (byte-identical).
- **Area:** GreatTreeRoute lookout
- **Fault:** LookoutGlow left Shadows enabled and Enabled unset, and start could rebuild the route more than once.
- **Fix:** Add a started flag guard in start with started true, name the light LookoutGlow, and set Shadows false and Enabled true.
- **Focused test:** `scripts/test/test_map_pass56_round20.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/GreatTreeRoute.luau and projects/hidden-gems-beta/src/server/GreatTreeRoute.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
