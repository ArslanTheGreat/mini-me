# NPC audit pass 12 round 06 - TownFolk.clearOfDoors rejects non-finite input coordinates

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** clearOfDoors skipped every doorway comparison for a NaN or infinite input and returned true, so a bad query counted as clear.
- **Fix:** return false at the top for non-number or non-finite x or z.
- **Proof method:** `scripts/test/test_npc_pass12_round06.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `aabd262c`
- **Test:** `scripts/test/test_npc_pass12_round06.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
