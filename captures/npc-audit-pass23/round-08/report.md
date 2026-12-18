# NPC audit pass 23 round 08 - NpcTalk.start guards the workspace talk attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start wrote the workspace HG_TalkPrompts and HG_TalkClosed attributes raw, so a failed attribute write could error startup after the people were dressed.
- **Fix:** NpcTalk.start wraps the workspace HG_TalkPrompts and HG_TalkClosed attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round08.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
