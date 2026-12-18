# NPC audit pass 23 round 02 - TalkBox.hide guards the talk box attribute clears inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide wrote the TalkOpen, TalkLines, TalkWho, TalkSpeaker, TalkText and TalkClear attributes raw, so a failed attribute write could error hide.
- **Fix:** TalkBox.hide wraps clearing TalkOpen, TalkLines, TalkWho, TalkSpeaker, TalkText and TalkClear inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round02.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
