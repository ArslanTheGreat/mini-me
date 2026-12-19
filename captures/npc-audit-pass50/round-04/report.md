# NPC audit pass 50 round 04 - A Save profile that never answers retries on a throttle.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance retried profileOf every tick with no cooldown when Save never answered.
- **Fix:** Guidance record backs off with retryAt and RETRY_SECONDS = 1.5, with no task spawn or timer leak.
- **Proof method:** `scripts/test/test_npc_pass50_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass50_round04.py` (fix/tests commit `6a54bf462`)
- **Before fix:** exit 1 (20 pass 50 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.016s OK`; see `captures/npc-audit-pass50/focused-pass50.log`)
- **Regression:** all NPC tests passed (`Ran 1012 tests in 0.927s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 50 Ran 20 tests OK; single round test OK)
