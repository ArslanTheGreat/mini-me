# NPC audit pass 45 round 15 - TownFolk leaves refused loop walker at origin

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** When People.walkLoop refused a loop, the loop branch did nothing and the walker model stayed unplaced at the origin.
- **Fix:** After the walkLoop pcall, TownFolk checks People.tracked for the model with waypoints and calls People.stand(model, look) when it is not walking.
- **Proof method:** `scripts/test/test_npc_pass45_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round15.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_fault (scripts.test.test_npc_pass45_round15.NpcPass45Round15.test_round15_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
