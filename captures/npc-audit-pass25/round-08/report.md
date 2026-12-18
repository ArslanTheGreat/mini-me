# NPC audit pass 25 round 08 - NpcTalk.start guards the stale prompt Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start read prompt.Parent raw while pruning wired prompts, so one failed Parent read could error start before counts and attributes were set.
- **Fix:** NpcTalk.start wraps the stale prompt Parent read inside pcall while pruning wiredPrompts.
- **Proof method:** `scripts/test/test_npc_pass25_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round08.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
