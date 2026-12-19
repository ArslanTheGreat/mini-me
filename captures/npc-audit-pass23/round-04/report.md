# NPC audit pass 23 round 04 - TalkBox.stopWalk guards the TalkWalk attribute write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.stopWalk wrote box TalkWalk raw, so a failed attribute write could error TalkBox.say before the box opened.
- **Fix:** TalkBox.stopWalk wraps the TalkWalk attribute write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round04.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
