# NPC audit pass 22 round 19 - DeepWell.pulse guards the portal child scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse called portal:GetChildren raw, so a failed portal child scan could error the portal pulse.
- **Fix:** DeepWell.pulse wraps portal:GetChildren inside pcall and uses an empty list on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round19.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
