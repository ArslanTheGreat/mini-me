# NPC audit pass 29 round 18 - DeepWell start guards task.spawn load inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.start called task.spawn(load, player) raw for each existing player, so a failed spawn could error start.
- **Fix:** DeepWell.start wraps task.spawn(load, player) inside pcall for each player.
- **Proof method:** `scripts/test/test_npc_pass29_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round18.py` (fix commit `6cce3f1a6`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass29_round18.NpcPass29Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass29/focused-pass29.log`)
- **Regression:** all NPC tests passed (`Ran 592 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass29_round18.NpcPass29Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
