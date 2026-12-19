# Card audit pass 62 round 05 (TEST ONLY)

- Test: `scripts/test/test_card_pass62_round05.py`
- Fault: ALL 43 and rank counts 2/4/7/12/18 fit the 69 px rank cell and ignore active filters.
- Fix: Verified counts 2/4/7/12/18 plus ALL 43 fit 69 px rank cell at 280/320.
- Fail-first: `captures/card-audit-pass62/fail-first.log` on clean base `b798906e9`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass62/focused.log`: `Ran 20 tests OK`.
- Commit: `5162ef7dd`; origin/main `b798906e9` fetched fresh and unchanged (0 ahead / 0 behind). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
