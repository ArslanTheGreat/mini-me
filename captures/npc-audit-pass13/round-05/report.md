# NPC audit pass 13 round 05 - TownFolk.start validates loop waypoints with pathPointOk

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start read wp.X and wp.Z for each loop waypoint without pathPointOk, so a malformed loop entry errored before being skipped.
- **Fix:** Check pathPointOk(wp) at the top of the loop waypoint loop and clear loopPath before reading X or Z.
- **Proof method:** `scripts/test/test_npc_pass13_round05.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round05.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
