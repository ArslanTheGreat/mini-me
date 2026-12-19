# NPC audit pass 51 round 01 - Taking a core early is ignored until take_core.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Taking a core early is ignored until take_core.
- **Fix:** Guidance.coreTaken now counts and saves every take before the step guard; take_core still accepts and advances.
- **Proof method:** `scripts/test/test_npc_pass51_round01.py` failed on the pre-fix tree (`3d8dc0a80`) and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass51_round01.py` (fix/tests commit `2bb3d3832`)
- **Before fix:** exit 1 (20 pass 51 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.020s OK`; see `captures/npc-audit-pass51/focused-pass51.log`)
- **Regression:** all NPC tests passed (`Ran 1032 tests in 0.900s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 51 Ran 20 tests OK; single round test OK)
