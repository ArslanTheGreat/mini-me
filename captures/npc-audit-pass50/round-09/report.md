# NPC audit pass 50 round 09 - A corrupt MAX_TOTAL above 24 clamps back to the paging cap.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.MAX_TOTAL was only clamped when below MAX_LINES, so a huge value kept paging far past 24 lines.
- **Fix:** NpcTalk.start resets MAX_TOTAL above 24 to 24.
- **Proof method:** `scripts/test/test_npc_pass50_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass50_round09.py` (fix/tests commit `6a54bf462`)
- **Before fix:** exit 1 (20 pass 50 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.016s OK`; see `captures/npc-audit-pass50/focused-pass50.log`)
- **Regression:** all NPC tests passed (`Ran 1012 tests in 0.927s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 50 Ran 20 tests OK; single round test OK)
