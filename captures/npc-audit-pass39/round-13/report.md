# NPC audit pass 39 round 13 - People.build guards the line insert inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build inserted each person line into lines raw, so a failed table insert could error building a person.
- **Fix:** People.build wraps the line insert inside pcall.
- **Proof method:** `scripts/test/test_npc_pass39_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass39_round13.py` (fix/tests commit `c2e888415`; origin closed NPC pass 38 while this cycle ran, so this work was renumbered to pass 39 and merged in `f1f46ce25` with origin pass 38 kept intact)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass39/focused-pass39.log`)
- **Regression:** all NPC tests passed (`Ran 792 tests in 9.652s OK (skipped=12)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass39_round13.NpcPass38Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
