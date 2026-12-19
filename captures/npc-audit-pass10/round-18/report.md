# NPC audit pass 10 round 18 - DeepWell.copyCollection rejects corrupt counts

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.copyCollection copied any numeric collection count, including NaN, infinity and negatives.
- **Fix:** require finite non-negative counts and store the floored count.
- **Proof method:** `scripts/test/test_npc_pass10_round18.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `92b7ad88`
- **Test:** `scripts/test/test_npc_pass10_round18.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
