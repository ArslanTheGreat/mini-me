# Map audit pass 56 round 05 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/CreatureLife.luau and BETA pair projects/hidden-gems-beta/src/server/CreatureLife.luau (byte-identical).
- **Area:** creature call sound settings
- **Fault:** Existing HGCall Sound kept its old Looped, Volume and RollOff settings, and a wrong-class HGCall was not retired.
- **Fix:** Set SoundId, Looped false, Volume 0.45, RollOffMinDistance 10 and RollOffMaxDistance 70 on existing and new Sound; rename a wrong-class holder HGCall_legacy.
- **Focused test:** `scripts/test/test_map_pass56_round05.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/CreatureLife.luau and projects/hidden-gems-beta/src/server/CreatureLife.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
