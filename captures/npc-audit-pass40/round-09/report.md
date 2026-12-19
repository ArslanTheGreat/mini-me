# NPC audit pass 40 round 09 - People.build guards the line slash cleanup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build replaced slashes in person lines with a raw string.gsub, so a failed cleanup could error building a person.
- **Fix:** People.build wraps the line slash cleanup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass40_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass40_round09.py` (fix/tests commit `0c5bb4f5f`; origin/main `42d37a232` merged keeping both sides in `cd8d46946`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass40/focused-pass40.log`)
- **Regression:** all NPC tests passed (`Ran 812 tests in 10.402s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round09_guard (scripts.test.test_npc_pass40_round09.NpcPass40Round09.test_round09_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
