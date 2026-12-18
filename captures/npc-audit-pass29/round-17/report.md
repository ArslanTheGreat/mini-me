# NPC audit pass 29 round 17 - DeepWell start guards Pull invoker assignment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start assigned pull.OnServerInvoke raw, so a missing Pull remote could error start.
- **Fix:** DeepWell.start wraps the Pull invoker assignment inside pcall and warns on failure.
- **Proof method:** `scripts/test/test_npc_pass29_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round17.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass29_round17.NpcPass29Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass29_round17.NpcPass29Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
