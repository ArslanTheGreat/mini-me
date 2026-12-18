# NPC audit pass 13 round 01 - People.waypointOk reads waypoint fields inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.waypointOk indexed wp.X, wp.Y and wp.Z raw, so a number or string waypoint errored instead of being refused.
- **Fix:** Read wp.X, wp.Y and wp.Z inside pcall and return false when the read fails.
- **Proof method:** `scripts/test/test_npc_pass13_round01.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `727932db`
- **Test:** `scripts/test/test_npc_pass13_round01.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
