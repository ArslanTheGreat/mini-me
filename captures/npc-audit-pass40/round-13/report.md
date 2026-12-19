# NPC audit pass 40 round 13 - TownFolk.pathSamples guards the sample count floor inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathSamples floored the sample count with a raw math.max call, so a failed count cleanup could error sampling a path.
- **Fix:** TownFolk.pathSamples wraps the sample count floor inside pcall.
- **Proof method:** `scripts/test/test_npc_pass40_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass40_round13.py` (fix/tests commit `0c5bb4f5f`; origin/main `42d37a232` merged keeping both sides in `cd8d46946`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass40/focused-pass40.log`)
- **Regression:** all NPC tests passed (`Ran 812 tests in 10.402s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass40_round13.NpcPass40Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
