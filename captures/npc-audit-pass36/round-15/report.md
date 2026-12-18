# NPC audit pass 36 round 15 - People.walkLoop guards path point creation inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop built each Vector3 path point raw, so a bad waypoint value could error the walker setup.
- **Fix:** People.walkLoop wraps each path point creation inside pcall and inserts only a valid point.
- **Proof method:** `scripts/test/test_npc_pass36_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round15.py` (fix commit `80abd4384`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass36_round15.NpcPass36Round15.test_round15_guard)`; baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass36/focused-pass36.log`)
- **Regression:** all NPC tests passed (`Ran 732 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass36_round15.NpcPass36Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
