# NPC audit pass 21 round 13 - NpcTalk.nameFor guards the Humanoid lookup

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor let a failed Humanoid lookup error the talk trigger instead of falling back to the model label.
- **Fix:** NpcTalk.nameFor guards the Humanoid FindFirstChildOfClass lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass21_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round13.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
