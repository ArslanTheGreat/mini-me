# NPC audit pass 17 round 17 - Guidance.attach guards the child IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.attach called child:IsA raw on every QuestPrompt child, so a malformed child errored the giver setup.
- **Fix:** Call child:IsA inside pcall and accept only a validated ProximityPrompt before reusing or destroying it.
- **Proof method:** `scripts/test/test_npc_pass17_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round17.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
