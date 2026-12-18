# NPC audit pass 29 round 10 - People build guards faceOn call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called faceOn raw, so a failed face build could error the build.
- **Fix:** People.build wraps the faceOn call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round10.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass29_round10.NpcPass29Round10.test_round10_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass29_round10.NpcPass29Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
