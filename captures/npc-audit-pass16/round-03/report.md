# NPC audit pass 16 round 03 - People.rigOf guards the joint IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.rigOf called joint:IsA on any truthy joint, so a malformed joint errored the rig scan.
- **Fix:** Guard joint:IsA inside pcall and keep only a Motor6D joint.
- **Proof method:** `scripts/test/test_npc_pass16_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round03.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
