# NPC audit pass 14 round 08 - TownFolk.start reads cfg.look only when it is a table

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start indexed cfg.look.X and cfg.look.Z raw, so a truthy non-table look value errored start.
- **Fix:** Use a safeLook that is set only when cfg.look is a table before reading X and Z.
- **Proof method:** `scripts/test/test_npc_pass14_round08.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round08.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
