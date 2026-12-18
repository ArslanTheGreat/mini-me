# NPC audit pass 23 round 06 - TalkBox.watch guards the TalkClear attribute write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch wrote box TalkClear raw, so a failed attribute write could error the watch loop and leave the box in a bad state.
- **Fix:** TalkBox.watch wraps the TalkClear attribute write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round06.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
