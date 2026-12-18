# NPC audit pass 31 round 10 - TownFolk.floorAt guards raycast params create and field writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.floorAt created RaycastParams and wrote its fields raw, so a failed params setup could error the floor lookup.
- **Fix:** TownFolk.floorAt wraps params creation inside pcall, returns nil on failure and wraps the field writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass31_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round10.py` (fix commit `a7890987f`)
- **Before fix:** exit 1 (`FAIL: test_round10_guard (scripts.test.test_npc_pass31_round10.NpcPass31Round10.test_round10_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass31/focused-pass31.log`)
- **Regression:** all NPC tests passed (`Ran 632 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_guard (scripts.test.test_npc_pass31_round10.NpcPass31Round10.test_round10_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
