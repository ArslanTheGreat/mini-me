# NPC audit pass 33 round 01 - DeepWell buildPortal guards portal model creation and name writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal created and named the portal model raw, so a model or name error could error the portal build.
- **Fix:** DeepWell buildPortal wraps model creation and the model Name write inside pcall and returns nil when the model fails.
- **Proof method:** `scripts/test/test_npc_pass33_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round01.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round01_guard (scripts.test.test_npc_pass33_round01.NpcPass33Round01.test_round01_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round01_guard (scripts.test.test_npc_pass33_round01.NpcPass33Round01.test_round01_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
