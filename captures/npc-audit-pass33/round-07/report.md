# NPC audit pass 33 round 07 - DeepWell buildGirl guards girl attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildGirl wrote four girl SetAttribute calls raw, so a write error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the four girl attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round07.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round07_guard (scripts.test.test_npc_pass33_round07.NpcPass33Round07.test_round07_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round07_guard (scripts.test.test_npc_pass33_round07.NpcPass33Round07.test_round07_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
