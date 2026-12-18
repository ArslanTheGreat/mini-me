# NPC audit pass 30 round 16 - DeepWell control State guards DeepWell.state read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell control State action read DeepWell.state(who).dust raw, so a failed state read could error the control invoke.
- **Fix:** DeepWell control State action wraps the DeepWell.state read inside pcall and falls back to "0".
- **Proof method:** `scripts/test/test_npc_pass30_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round16.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round16_guard (scripts.test.test_npc_pass30_round16.NpcPass30Round16.test_round16_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_guard (scripts.test.test_npc_pass30_round16.NpcPass30Round16.test_round16_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
