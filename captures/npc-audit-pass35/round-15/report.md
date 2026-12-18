# NPC audit pass 34 round 15 - TownFolk.start guards the walk path clearance check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called pathClear raw for a walker loop, so a failed clearance scan could error the town build instead of falling back to a stander.
- **Fix:** TownFolk.start wraps the walk path clearance check inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round15.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
