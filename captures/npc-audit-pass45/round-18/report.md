# NPC audit pass 45 round 18 - DeepWell girls spawn floating over missing floor

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** spawnGirls placed each girl at a fixed offset without checking for floor, so a missing tile left the girl floating.
- **Fix:** spawnGirls raycasts for floor under each spot with a flat-normal guard, skips and destroys the model if none, and snaps the spot to the floor height.
- **Proof method:** `scripts/test/test_npc_pass45_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round18.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_fault (scripts.test.test_npc_pass45_round18.NpcPass45Round18.test_round18_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
