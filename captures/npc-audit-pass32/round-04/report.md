# NPC audit pass 32 round 04 - DeepWell.pullMany guards push call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pullMany called push(player) raw after the rolls, so a failed push could error a bulk pull.
- **Fix:** DeepWell.pullMany wraps push(player) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass32_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round04.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round04_guard (scripts.test.test_npc_pass32_round04.NpcPass32Round04.test_round04_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass32_round04.NpcPass32Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
