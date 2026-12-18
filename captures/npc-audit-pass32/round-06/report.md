# NPC audit pass 32 round 06 - DeepWell.pullMany guards rollOnce loop call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pullMany called rollOnce(player) raw inside the ten-roll loop, so one failed roll could error the bulk pull.
- **Fix:** DeepWell.pullMany wraps each rollOnce call in pcall and inserts only a table result.
- **Proof method:** `scripts/test/test_npc_pass32_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round06.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round06_guard (scripts.test.test_npc_pass32_round06.NpcPass32Round06.test_round06_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round06_guard (scripts.test.test_npc_pass32_round06.NpcPass32Round06.test_round06_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
