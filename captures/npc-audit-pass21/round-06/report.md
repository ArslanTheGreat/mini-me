# NPC audit pass 21 round 06 - NpcTalk reuses and moves nested talk prompts and destroys extras

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk left a nested HG_TalkPrompt where it was and created a second prompt on the model.
- **Fix:** NpcTalk.start scans model descendants for HG_TalkPrompt inside pcall, moves a nested one onto the model and destroys extras.
- **Proof method:** `scripts/test/test_npc_pass21_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round06.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
