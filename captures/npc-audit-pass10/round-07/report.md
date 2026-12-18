# NPC audit pass 10 round 07 - TownFolk.pathSamples drops malformed waypoints

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** pathSamples read b.X and a.X on every point, so a malformed or non-finite waypoint wrote NaN samples.
- **Fix:** add pathPointOk and return the empty sample list when either endpoint is malformed or non-finite.
- **Proof method:** `scripts/test/test_npc_pass10_round07.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `1ed745e1`
- **Test:** `scripts/test/test_npc_pass10_round07.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
