# NPC audit pass 18 round 17 - NpcTalk.start closed handler guards the said IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called said:IsA raw in the closed action handler, so a malformed HG_LastLine errored close handling.
- **Fix:** Call said:IsA inside pcall in the closed handler and clear the line only for a validated StringValue.
- **Proof method:** `scripts/test/test_npc_pass18_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round17.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
