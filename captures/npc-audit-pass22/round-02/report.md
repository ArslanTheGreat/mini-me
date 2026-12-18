# NPC audit pass 22 round 02 - TalkBox.hide guards clearing the speaker and row labels inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide wrote who.Text and every row Text raw, so a malformed label could error hide.
- **Fix:** TalkBox.hide wraps clearing who.Text and rows[index].Text inside pcall.
- **Proof method:** `scripts/test/test_npc_pass22_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round02.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
