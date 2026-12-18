# NPC audit pass 23 round 09 - NpcTalk.start guards each prompt property write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start wrote every ProximityPrompt property raw, so one failed property write could error startup and skip the remaining prompt settings.
- **Fix:** NpcTalk.start wraps each prompt property write inside pcall so one bad property does not skip the rest.
- **Proof method:** `scripts/test/test_npc_pass23_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round09.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
