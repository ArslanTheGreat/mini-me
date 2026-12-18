# NPC audit pass 27 round 12 - People.build guards the person model Name write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote model.Name raw before looking up rig parts, so a failed Name write could error the person build.
- **Fix:** People.build wraps the person model Name write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round12.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
