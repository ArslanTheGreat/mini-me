# NPC audit pass 45 round 14 - TownFolk floorAt accepts steep edges

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk floorAt accepted any ray hit within the downward range, including a steep wall or prop side, placing a TownFolk NPC on the edge.
- **Fix:** floorAt reads hit.Normal and returns nil when normal.Y < 0.7.
- **Proof method:** `scripts/test/test_npc_pass45_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round14.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_fault (scripts.test.test_npc_pass45_round14.NpcPass45Round14.test_round14_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
