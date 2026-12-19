# NPC audit pass 10 round 08 - TownFolk.pathClear refuses malformed waypoints

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** pathClear did the same unchecked point arithmetic before floorAt, so a malformed waypoint errored or read a NaN floor.
- **Fix:** use pathPointOk on both endpoints and return false for a bad path.
- **Proof method:** `scripts/test/test_npc_pass10_round08.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `1ed745e1`
- **Test:** `scripts/test/test_npc_pass10_round08.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
