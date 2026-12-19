# Map audit pass 56 round 09 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/AreaLight.luau and BETA pair projects/hidden-gems-beta/src/server/AreaLight.luau (byte-identical).
- **Area:** AreaLight AreaPool reuse
- **Fault:** point built a new PointLight on an existing Lantern host each call, stacking duplicate lights.
- **Fix:** Reuse host:FindFirstChild("AreaPool") when it is a PointLight, create and name it only when missing, and set Enabled true.
- **Focused test:** `scripts/test/test_map_pass56_round09.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/AreaLight.luau and projects/hidden-gems-beta/src/server/AreaLight.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
