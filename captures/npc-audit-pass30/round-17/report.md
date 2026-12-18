# NPC audit pass 30 round 17 - TownFolk findSpot guards floorAt call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk findSpot called floorAt(cx, cz, 20) raw in the ring loop, so a failed floor check could error finding a spot.
- **Fix:** TownFolk findSpot wraps floorAt(cx, cz, 20) inside pcall and treats failure as no floor.
- **Proof method:** `scripts/test/test_npc_pass30_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round17.py` (fix commit `b38ed27ff`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass30_round17.NpcPass30Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass30/focused-pass30.log`)
- **Regression:** all NPC tests passed (`Ran 612 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass30_round17.NpcPass30Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
