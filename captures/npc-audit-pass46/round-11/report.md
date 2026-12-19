# NPC audit pass 46 round 11 - People walker stuck on stairs or a slope teleports to the far waypoint height

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Stuck recovery wrote root Y from the far waypoint target.Y instead of the floor at the nearby step.
- **Fix:** Stuck recovery raycasts down at the nearby step and snaps root Y to hit floor plus 3.0 when the hit normal is flat.
- **Proof method:** `scripts/test/test_npc_pass46_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass46_round11.py` (fix/tests commit `35565fdc0`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass46/focused-pass46.log`)
- **Regression:** all NPC tests passed (`Ran 932 tests in 1.271s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 46 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
