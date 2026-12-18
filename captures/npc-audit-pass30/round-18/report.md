# NPC audit pass 30 round 18 - TownFolk pathClear guards floorAt call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk pathClear called floorAt(sx, sz, 20) raw per sample, so a failed floor check could error path validation.
- **Fix:** TownFolk pathClear wraps floorAt(sx, sz, 20) inside pcall and rejects the path on failure.
- **Proof method:** `scripts/test/test_npc_pass30_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round18.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass30_round18.NpcPass30Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass30_round18.NpcPass30Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
