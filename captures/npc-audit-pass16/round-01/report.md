# NPC audit pass 16 round 01 - People.sit guards the model IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.sit called model:IsA on any truthy model, so a non-Instance model errored sit.
- **Fix:** Guard model:IsA inside pcall and return nil when the read fails or the value is not a Model.
- **Proof method:** `scripts/test/test_npc_pass16_round01.py` failed on the pre-fix tree and passed after the fix. People BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass16_round01.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
