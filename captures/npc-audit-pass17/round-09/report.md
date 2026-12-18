# NPC audit pass 17 round 09 - NpcTalk.start guards the existing prompt IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called prompt:IsA raw on an existing HG_TalkPrompt, so a malformed prompt errored prompt setup.
- **Fix:** Call prompt:IsA inside pcall and destroy and replace the prompt when the read fails or the class is wrong.
- **Proof method:** `scripts/test/test_npc_pass17_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round09.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
