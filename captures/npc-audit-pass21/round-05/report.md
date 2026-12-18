# NPC audit pass 21 round 05 - TalkBox.hide clears the TalkClear layout flag

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide left TalkClear true after the box closed so the layout flag lied about an open box.
- **Fix:** TalkBox.hide sets TalkClear to false when the box closes.
- **Proof method:** `scripts/test/test_npc_pass21_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round05.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
