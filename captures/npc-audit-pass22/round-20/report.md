# NPC audit pass 22 round 20 - DeepWell.buildGirl keeps the first dialog line a string

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildGirl copied a non-string first dialog line into the girl model lines.
- **Fix:** DeepWell.buildGirl keeps the first dialog line a string before adding the extra lines.
- **Proof method:** `scripts/test/test_npc_pass22_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round20.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
