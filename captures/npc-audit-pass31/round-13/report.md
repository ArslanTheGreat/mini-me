# NPC audit pass 31 round 13 - DeepWell.addDust guards push and saveProfile calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust called push(player) and saveProfile(player) raw after balance, so a failed call could error addDust.
- **Fix:** DeepWell.addDust wraps push and saveProfile inside pcall.
- **Proof method:** `scripts/test/test_npc_pass31_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round13.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass31_round13.NpcPass31Round13.test_round13_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass31_round13.NpcPass31Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
