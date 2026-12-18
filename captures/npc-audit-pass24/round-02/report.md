# NPC audit pass 24 round 02 - TalkBox.say guards the talk box attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say wrote the TalkOpen, TalkLines, TalkWho, TalkSpeaker and TalkText attributes raw, so one failed attribute write could error say.
- **Fix:** TalkBox.say wraps the five talk box attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round02.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
