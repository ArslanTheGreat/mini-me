# NPC audit pass 26 round 05 - NpcTalk.isPerson guards the Humanoid lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.isPerson called model FindFirstChildOfClass for a Humanoid raw, so a failed Humanoid lookup could error the whole person scan.
- **Fix:** NpcTalk.isPerson wraps the Humanoid lookup inside pcall and fails closed on a failed read.
- **Proof method:** `scripts/test/test_npc_pass26_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round05.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
