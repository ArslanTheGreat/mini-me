# NPC audit pass 41 round 13 - TownFolk.nearestDoorway guards the door distance store inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.nearestDoorway stored the best door distance raw, so a failed distance write could error doorway lookup.
- **Fix:** TownFolk.nearestDoorway wraps the door distance store inside pcall.
- **Proof method:** `scripts/test/test_npc_pass41_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass41_round13.py` (fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass41/focused-pass41.log`)
- **Regression:** all NPC tests passed (`Ran 832 tests in 9.625s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass41_round13.NpcPass41Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
