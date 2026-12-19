# NPC audit pass 12 round 07 - TownFolk.clearOfDoors reads door Position and Size inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** clearOfDoors indexed d.Position and d.Size before checking them, so a malformed door position or size errored the clearance loop.
- **Fix:** read d.Position and d.Size and their fields inside pcall and skip a door that fails.
- **Proof method:** `scripts/test/test_npc_pass12_round07.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `aabd262c`
- **Test:** `scripts/test/test_npc_pass12_round07.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
