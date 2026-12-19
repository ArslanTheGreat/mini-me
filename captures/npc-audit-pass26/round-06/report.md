# NPC audit pass 26 round 06 - NpcTalk.start guards the duplicate child prompt Name read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start read child.Name raw while cleaning duplicate prompt children, so one failed Name read could error the person scan.
- **Fix:** NpcTalk.start wraps the duplicate child prompt Name read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round06.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
