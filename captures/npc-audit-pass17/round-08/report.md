# NPC audit pass 17 round 08 - NpcTalk.lastLineFor guards the said IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.lastLineFor called said:IsA raw, so a malformed HG_LastLine child errored the line store.
- **Fix:** Call said:IsA inside pcall and destroy and replace the child when the read fails or the class is wrong.
- **Proof method:** `scripts/test/test_npc_pass17_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round08.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
