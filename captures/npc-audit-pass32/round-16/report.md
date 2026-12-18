# NPC audit pass 32 round 16 - TownFolk.pathClear guards clearOfDoors call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathClear called clearOfDoors raw per sample, so a doorway error could error path validation.
- **Fix:** TownFolk.pathClear wraps the clearOfDoors call inside pcall and rejects the path on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round16.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round16_guard (scripts.test.test_npc_pass32_round16.NpcPass32Round16.test_round16_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_guard (scripts.test.test_npc_pass32_round16.NpcPass32Round16.test_round16_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
