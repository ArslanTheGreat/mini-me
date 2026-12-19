# NPC audit pass 50 round 13 - The Close button does not flash grey when pressed on phone or PC.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox used the shared CloseButton default AutoButtonColor true, so pressing Close flashed grey.
- **Fix:** TalkBox sets close.AutoButtonColor = false locally without editing shared CloseButton.
- **Proof method:** `scripts/test/test_npc_pass50_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass50_round13.py` (fix/tests commit `6a54bf462`)
- **Before fix:** exit 1 (20 pass 50 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.016s OK`; see `captures/npc-audit-pass50/focused-pass50.log`)
- **Regression:** all NPC tests passed (`Ran 1012 tests in 0.927s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 50 Ran 20 tests OK; single round test OK)
