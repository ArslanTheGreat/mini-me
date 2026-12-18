# NPC audit pass 17 round 14 - Guidance.starterSpot guards the rock IsA checks inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.starterSpot called rock:IsA raw for the Model and BasePart branches, so a malformed rock errored the spot scan.
- **Fix:** Call both rock:IsA checks inside pcall and take only a validated Model or BasePart branch.
- **Proof method:** `scripts/test/test_npc_pass17_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round14.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
