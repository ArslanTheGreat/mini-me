# NPC audit pass 30 round 13 - DeepWell periodic save guards saveProfile(player) inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell periodic save called saveProfile(player) raw per player, so a failed save could error the save loop.
- **Fix:** DeepWell periodic save wraps each saveProfile(player) call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round13.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass30_round13.NpcPass30Round13.test_round13_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass30_round13.NpcPass30Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
