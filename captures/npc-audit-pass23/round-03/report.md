# NPC audit pass 23 round 03 - TalkBox.say guards box and catcher Visible writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say wrote box.Visible and catcher.Visible raw, so a failing visibility write could error say before the talk attributes were set.
- **Fix:** TalkBox.say wraps showing box.Visible and catcher.Visible inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round03.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
