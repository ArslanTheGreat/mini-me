# NPC audit pass 25 round 02 - TalkBox.bindRemote guards the old connection Disconnect check and call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.bindRemote read boundConnection Disconnect raw to decide whether to close the old connection, so a failed type check could error rebinding.
- **Fix:** TalkBox.bindRemote wraps the old boundConnection Disconnect check and call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round02.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
