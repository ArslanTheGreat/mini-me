# NPC audit pass 32 round 15 - TownFolk.pathClear guards clearAt call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathClear called clearAt raw per sample, so a clearance error could error path validation.
- **Fix:** TownFolk.pathClear wraps the clearAt call inside pcall and rejects the path on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round15.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass32_round15.NpcPass32Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass32_round15.NpcPass32Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
