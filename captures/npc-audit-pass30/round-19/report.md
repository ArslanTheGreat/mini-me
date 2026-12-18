# NPC audit pass 30 round 19 - TownFolk start guards floorY floorAt calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called floorAt(x, z, 20) raw at three floorY points, so a failed floor check could error the placement loop.
- **Fix:** TownFolk.start wraps all three floorY floorAt calls inside pcall and treats failure as no floor.
- **Proof method:** `scripts/test/test_npc_pass30_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round19.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round19_guard (scripts.test.test_npc_pass30_round19.NpcPass30Round19.test_round19_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round19_guard (scripts.test.test_npc_pass30_round19.NpcPass30Round19.test_round19_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
