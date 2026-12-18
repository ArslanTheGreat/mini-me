# NPC audit pass 32 round 13 - TownFolk.findSpot guards clearAt call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.findSpot called clearAt raw in the spot condition, so a clearance error could error finding a spot.
- **Fix:** TownFolk.findSpot wraps the clearAt call inside pcall and rejects the spot on failure.
- **Proof method:** `scripts/test/test_npc_pass32_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round13.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass32_round13.NpcPass32Round13.test_round13_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass32_round13.NpcPass32Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
