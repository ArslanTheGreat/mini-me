# NPC audit pass 49 round 02 - take_core names the live Take core prompt, not TAKE.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance take_core said Tap TAKE while the core prompt is Take core.
- **Fix:** Guidance take_core line now says Tap Take core on the floating core.
- **Proof method:** `scripts/test/test_npc_pass49_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass49_round02.py` (fix/tests commit `6642cf495`)
- **Before fix:** exit 1 (20 pass 49 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.015s OK`; see `captures/npc-audit-pass49/focused-pass49.log`)
- **Regression:** all NPC tests passed (`Ran 992 tests in 0.977s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 49 Ran 20 tests OK; single round test OK)
