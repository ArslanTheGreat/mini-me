# NPC audit pass 19 round 03 - People.blinkEyes guards the eye size write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.blinkEyes wrote eye.frame.Size raw, so a malformed eye frame errored the blink loop.
- **Fix:** Wrap the eye.frame.Size write inside pcall so a bad eye frame is skipped.
- **Proof method:** `scripts/test/test_npc_pass19_round03.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round03.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
