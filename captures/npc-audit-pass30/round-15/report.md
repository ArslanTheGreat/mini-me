# NPC audit pass 30 round 15 - DeepWell start guards buildPortal call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start called buildPortal() raw, so a failed portal build could error start before prompt setup.
- **Fix:** DeepWell.start wraps buildPortal() inside pcall and keeps portal nil on failure.
- **Proof method:** `scripts/test/test_npc_pass30_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round15.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass30_round15.NpcPass30Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass30_round15.NpcPass30Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
