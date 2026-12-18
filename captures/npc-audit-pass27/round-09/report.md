# NPC audit pass 27 round 09 - NpcTalk.start guards the duplicate and invalid child prompt destroys inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start destroyed duplicate and wrong-class child prompts raw, so one failed destroy could error the prompt cleanup.
- **Fix:** NpcTalk.start wraps the duplicate and invalid child prompt destroys inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round09.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
