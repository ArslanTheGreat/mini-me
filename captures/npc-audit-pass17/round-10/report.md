# NPC audit pass 17 round 10 - NpcTalk.start guards the child prompt IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called child:IsA raw on every HG_TalkPrompt child, so a malformed child errored prompt setup.
- **Fix:** Call child:IsA inside pcall and keep only a validated ProximityPrompt, destroying the rest.
- **Proof method:** `scripts/test/test_npc_pass17_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round10.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
