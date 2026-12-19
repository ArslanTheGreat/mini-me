# NPC audit pass 45 round 09 - People.place floats NPCs on steep edges

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** place accepted any floor ray hit within four studs, including a steep wall or prop side, and placed the NPC on that edge.
- **Fix:** place checks hit.Normal and requires normal.Y >= 0.7 before using the hit height.
- **Proof method:** `scripts/test/test_npc_pass45_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round09.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_fault (scripts.test.test_npc_pass45_round09.NpcPass45Round09.test_round09_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
