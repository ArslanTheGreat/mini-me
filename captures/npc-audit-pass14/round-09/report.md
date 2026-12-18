# NPC audit pass 14 round 09 - NpcTalk.isPerson rejects a non-Instance model before IsA

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.isPerson called model:IsA on any truthy model, so a non-Instance value errored the person test.
- **Fix:** Call model:IsA inside pcall and return false when the call fails or the model is not a Model.
- **Proof method:** `scripts/test/test_npc_pass14_round09.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round09.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
