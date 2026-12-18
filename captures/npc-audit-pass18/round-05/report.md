# NPC audit pass 18 round 05 - People.stand guards the root IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called root:IsA raw, so a malformed root errored standing setup.
- **Fix:** Call root:IsA inside pcall and keep only a validated BasePart root before anchoring it.
- **Proof method:** `scripts/test/test_npc_pass18_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round05.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
