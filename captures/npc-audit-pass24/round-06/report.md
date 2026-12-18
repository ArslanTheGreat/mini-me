# NPC audit pass 24 round 06 - NpcTalk trigger guards the HG_TalkHold write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk trigger wrote the HG_TalkHold attribute raw before sending the lines, so a failed hold write could stop the talk box from opening.
- **Fix:** NpcTalk trigger wraps the HG_TalkHold write inside pcall so lines still send.
- **Proof method:** `scripts/test/test_npc_pass24_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round06.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
