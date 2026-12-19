# NPC audit pass 10 round 06 - TownFolk.nearestDoorway skips dead and non-finite doors

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** nearestDoorway subtracted d.Position for every cached door, so a destroyed or non-finite door produced bad distances.
- **Fix:** require a parented door with finite position and valid query position before measuring.
- **Proof method:** `scripts/test/test_npc_pass10_round06.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `1ed745e1`
- **Test:** `scripts/test/test_npc_pass10_round06.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
