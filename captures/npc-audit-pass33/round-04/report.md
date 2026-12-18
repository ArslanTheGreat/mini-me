# NPC audit pass 33 round 04 - DeepWell buildPortal guards pulse task.spawn call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal called task.spawn for the pulse loop raw, so a spawn error could error the portal build.
- **Fix:** DeepWell buildPortal wraps the pulse task.spawn call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round04.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round04_guard (scripts.test.test_npc_pass33_round04.NpcPass33Round04.test_round04_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass33_round04.NpcPass33Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
