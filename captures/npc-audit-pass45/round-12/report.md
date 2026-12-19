# NPC audit pass 45 round 12 - People.place stacks walkers on other NPCs

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** place excluded only the model being placed from its floor ray, so a walker could hit another walker's legs or an NPC folder and stand on top.
- **Fix:** place also ignores every other tracked model plus the TownFolk and DeepWellGirls folders in FilterDescendantsInstances.
- **Proof method:** `scripts/test/test_npc_pass45_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round12.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_fault (scripts.test.test_npc_pass45_round12.NpcPass45Round12.test_round12_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
