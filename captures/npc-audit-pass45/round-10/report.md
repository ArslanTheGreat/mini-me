# NPC audit pass 45 round 10 - People walkers fall through the floor

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** walkLoop set CanCollide false on every part including both legs, so a Humanoid walker had no collider under it and fell through the map.
- **Fix:** walkLoop keeps the old non-colliding parts but restores CanCollide = true on Left Leg and Right Leg after the loop.
- **Proof method:** `scripts/test/test_npc_pass45_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round10.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round10_fault (scripts.test.test_npc_pass45_round10.NpcPass45Round10.test_round10_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
