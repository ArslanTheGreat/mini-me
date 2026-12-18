# NPC audit pass 16 round 16 - Guidance.seamSpot guards the node IsA inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.seamSpot called m:IsA raw on each BETA_Nodes child, so a malformed entry errored the target scan.
- **Fix:** Call m:IsA inside pcall and accept only a Model before reading its attributes.
- **Proof method:** `scripts/test/test_npc_pass16_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round16.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
