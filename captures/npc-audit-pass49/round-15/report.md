# NPC audit pass 49 round 15 - tapping outside does not flash the full-screen talk catcher grey.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox catcher was a TextButton with default AutoButtonColor, flashing on a phone tap outside.
- **Fix:** TalkBox sets catcher.AutoButtonColor = false.
- **Proof method:** `scripts/test/test_npc_pass49_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass49_round15.py` (fix/tests commit `6642cf495`)
- **Before fix:** exit 1 (20 pass 49 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.015s OK`; see `captures/npc-audit-pass49/focused-pass49.log`)
- **Regression:** all NPC tests passed (`Ran 992 tests in 0.977s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 49 Ran 20 tests OK; single round test OK)
