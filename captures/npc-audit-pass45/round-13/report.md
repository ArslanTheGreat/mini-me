# NPC audit pass 45 round 13 - People stuck teleport floats 2.6 studs up

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** After repeated nudges the stuck teleport set root Y to target.Y + 2.6, leaving the walker floating above the floor.
- **Fix:** The stuck teleport now uses target.Y so the walker returns at floor/root height.
- **Proof method:** `scripts/test/test_npc_pass45_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round13.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_fault (scripts.test.test_npc_pass45_round13.NpcPass45Round13.test_round13_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
