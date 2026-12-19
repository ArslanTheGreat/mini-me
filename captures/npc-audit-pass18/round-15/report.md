# NPC audit pass 18 round 15 - NpcTalk.start guards the existing remote IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called remote:IsA raw on an existing HG_Talk, so a malformed remote errored the remote setup.
- **Fix:** Call remote:IsA inside pcall and destroy and replace the remote when the read fails or the class is wrong.
- **Proof method:** `scripts/test/test_npc_pass18_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round15.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
