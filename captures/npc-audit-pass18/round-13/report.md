# NPC audit pass 18 round 13 - Guidance.coreSpot guards the core IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.coreSpot called core:IsA raw, so a malformed core errored the target spot scan.
- **Fix:** Call core:IsA inside pcall and read the core position only when it is a validated BasePart.
- **Proof method:** `scripts/test/test_npc_pass18_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round13.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
