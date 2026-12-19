# NPC audit pass 12 round 15 - Guidance.bodyOf rejects a non-Instance model before IsA

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.bodyOf called model:IsA on any truthy model, so a malformed model errored prompt placement.
- **Fix:** return nil when model is missing or typeof(model) is not Instance.
- **Proof method:** `scripts/test/test_npc_pass12_round15.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `b3ef3647`
- **Test:** `scripts/test/test_npc_pass12_round15.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
