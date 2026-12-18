# NPC audit pass 26 round 08 - NpcTalk.start guards the orphan prompt Name read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start read item.Name raw while scanning workspace orphans, so one failed Name read could error the orphan cleanup before counts were set.
- **Fix:** NpcTalk.start wraps the orphan prompt Name read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round08.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
