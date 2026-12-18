# NPC audit pass 27 round 14 - People.build guards the person attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote all Person attributes raw after the rig was built, so one failed attribute write could error the build instead of returning the model.
- **Fix:** People.build wraps the person attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round14.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
