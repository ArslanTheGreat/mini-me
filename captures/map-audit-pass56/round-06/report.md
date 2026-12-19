# Map audit pass 56 round 06 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/CreatureLife.luau and BETA pair projects/hidden-gems-beta/src/server/CreatureLife.luau (byte-identical).
- **Area:** creature call sound parent
- **Fault:** callSound parented the Sound to anchor or model.PrimaryPart or model, so a missing part put the Sound on a Model.
- **Fix:** Resolve a BasePart parent from anchor, PrimaryPart or a BasePart descendant, return nil when none exists, and parent holder and new Sound to it.
- **Focused test:** `scripts/test/test_map_pass56_round06.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/CreatureLife.luau and projects/hidden-gems-beta/src/server/CreatureLife.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
