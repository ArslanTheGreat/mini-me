# NPC audit pass 30 round 14 - DeepWell start guards onReady assignment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start assigned DeepWell.onReady raw, so a failed assignment could error start.
- **Fix:** DeepWell.start wraps the onReady function assignment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round14.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round14_guard (scripts.test.test_npc_pass30_round14.NpcPass30Round14.test_round14_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass30_round14.NpcPass30Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
