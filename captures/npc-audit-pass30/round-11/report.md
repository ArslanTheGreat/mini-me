# NPC audit pass 30 round 11 - DeepWell load guards push(player) call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell load called push(player) raw, so a failed push could error the player load.
- **Fix:** DeepWell load wraps push(player) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round11.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass30_round11.NpcPass30Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass30_round11.NpcPass30Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
