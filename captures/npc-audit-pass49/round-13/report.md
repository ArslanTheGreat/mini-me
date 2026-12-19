# NPC audit pass 49 round 13 - Sedge names the live Summon prompt, not pull.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk Sedge said One pull is all it takes while the Deep Well prompt is Summon.
- **Fix:** Sedge line 3 now says One Summon is all it takes to wake them.
- **Proof method:** `scripts/test/test_npc_pass49_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass49_round13.py` (fix/tests commit `6642cf495`)
- **Before fix:** exit 1 (20 pass 49 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.015s OK`; see `captures/npc-audit-pass49/focused-pass49.log`)
- **Regression:** all NPC tests passed (`Ran 992 tests in 0.977s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 49 Ran 20 tests OK; single round test OK)
