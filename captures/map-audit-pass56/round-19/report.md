# Map audit pass 56 round 19 (TEST ONLY)

- **Map file:** projects/hidden-gems/Server/DeepWell.luau and BETA pair projects/hidden-gems-beta/src/server/DeepWell.luau (byte-identical).
- **Area:** DeepWell portal lights
- **Fault:** Portal face, beam and sign lights left Shadows enabled and Enabled unset, and the beam light had no stable name.
- **Fix:** Set Shadows false and Enabled true on faceLight, beamLight and signLight, and name beamLight PortalBeamGlow.
- **Focused test:** `scripts/test/test_map_pass56_round19.py` failed first then passed (`Ran 20 tests in 0.004s OK`); fix/tests commit `b0b809612`.
- **Pairs:** projects/hidden-gems/Server/DeepWell.luau and projects/hidden-gems-beta/src/server/DeepWell.luau are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine/mouth/seams/colours/payout were not touched.
