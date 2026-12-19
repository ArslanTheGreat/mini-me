# NPC audit pass 18 round 18 - NpcTalk.start guards the orphan prompt IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called item:IsA raw on every workspace descendant in the orphan pass, so a malformed entry errored start.
- **Fix:** Call item:IsA inside pcall and collect only a validated ProximityPrompt named HG_TalkPrompt.
- **Proof method:** `scripts/test/test_npc_pass18_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round18.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
