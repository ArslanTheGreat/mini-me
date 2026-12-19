# NPC audit pass 27 round 15 - People.build guards the PrimaryPart write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build assigned model.PrimaryPart raw even after a guarded root check, so a failed PrimaryPart write could error the person build.
- **Fix:** People.build wraps the PrimaryPart write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round15.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
