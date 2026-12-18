# NPC audit pass 33 round 06 - DeepWell buildGirl guards model Name write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildGirl wrote model.Name raw, so a name write error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the Girl model Name write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round06.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round06_guard (scripts.test.test_npc_pass33_round06.NpcPass33Round06.test_round06_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass33_round06.NpcPass33Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
