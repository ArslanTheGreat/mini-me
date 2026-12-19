# NPC audit pass 51 round 17 - Respawn or death skips the talk count when the speaker is already gone.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Respawn or death skips the talk count when the speaker is already gone.
- **Fix:** resetPlayerTalk calls finishGuidance before the alive check and clears HG_TalkReturn.
- **Proof method:** `scripts/test/test_npc_pass51_round17.py` failed on the pre-fix tree (`3d8dc0a80`) and passed after the fix. BETA and map copies stay in step; this is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass51_round17.py` (fix/tests commit `2bb3d3832`)
- **Before fix:** exit 1 (20 pass 51 tests failed first, `FAILED (failures=20)`)
- **After fix:** exit 0 (`Ran 20 tests in 0.020s OK`; see `captures/npc-audit-pass51/focused-pass51.log`)
- **Regression:** all NPC tests passed (`Ran 1032 tests in 0.900s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_fault (combined baseline 20 tests, 20 failures)

AFTER FIX:
OK (focused pass 51 Ran 20 tests OK; single round test OK)
