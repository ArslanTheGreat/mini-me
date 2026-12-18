# NPC audit pass 22 round 10 - People.blinkEyes guards the eye frame Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.blinkEyes read eye.frame.Parent raw, so a malformed eye frame could error the idle or walk animation.
- **Fix:** People.blinkEyes wraps the eye.frame.Parent read inside pcall while keeping the existing line and size guard.
- **Proof method:** `scripts/test/test_npc_pass22_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round10.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
