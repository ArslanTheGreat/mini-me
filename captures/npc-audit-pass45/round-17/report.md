# NPC audit pass 45 round 17 - TownFolk ring skips NPCs in a crowded plaza

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The fallback placement ring stopped at 15 studs, so a crowded plaza skipped people even when clear ground was nearby.
- **Fix:** The ring adds 17.5 and 20 stud offsets in the same cardinal and diagonal pattern.
- **Proof method:** `scripts/test/test_npc_pass45_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round17.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_fault (scripts.test.test_npc_pass45_round17.NpcPass45Round17.test_round17_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
