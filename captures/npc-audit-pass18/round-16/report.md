# NPC audit pass 18 round 16 - NpcTalk.start PlayerRemoving guards the said IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called said:IsA raw in the PlayerRemoving handler, so a malformed HG_LastLine errored player cleanup.
- **Fix:** Call said:IsA inside pcall in the PlayerRemoving handler and clear the line only for a validated StringValue.
- **Proof method:** `scripts/test/test_npc_pass18_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round16.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
