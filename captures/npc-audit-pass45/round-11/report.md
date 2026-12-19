# NPC audit pass 45 round 11 - People walkers block players and each other

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** With leg collision restored, walkers would collide with player characters and other walkers on the path.
- **Fix:** People registers HGNPCWalker and HGPlayer PhysicsService groups: walker-world true, walker-walker false, walker-player false; walkers are tagged and player characters are tagged on spawn.
- **Proof method:** `scripts/test/test_npc_pass45_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round11.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_fault (scripts.test.test_npc_pass45_round11.NpcPass45Round11.test_round11_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
